"""日志转发管道端点：跨模块调度 entry→filter→claim→receipt，
失败经 retry→quarantine，消费位点跟踪，吞吐量汇总。"""
from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query

from app.schemas import ActionResult
from app.services import service_for

router = APIRouter(prefix="/api/pipeline", tags=["转发管道"])


@router.post("/forward-entry")
def forward_entry(
    entry_id: int = Query(..., ge=1, description="日志条目ID"),
    source_ref: str = Query(..., description="来源标识"),
    simulate_failure: bool = Query(default=False, description="模拟发送失败以测试重试流程"),
) -> ActionResult:
    """
    执行完整转发管道：
    entry(日志条目) → filter(过滤器链匹配) → claim(转发租约) → receipt(转发回执)
    失败自动进入 retry→quarantine 流程。
    """
    import time

    entry_svc = service_for("entry")
    filter_svc = service_for("filter")
    route_svc = service_for("route")
    claim_svc = service_for("claim")
    receipt_svc = service_for("receipt")
    retry_svc = service_for("retry")
    cursor_svc = service_for("cursor")

    entry = entry_svc.get_entry(entry_id)
    if entry is None:
        return ActionResult(ok=False, message=f"日志条目 {entry_id} 不存在")

    entry_ref = str(entry_id)
    ts = time.strftime("%Y-%m-%d %H:%M:%S")

    # 1. filter：过滤器链匹配
    match_result = filter_svc.match_entry(entry)
    if not match_result.get("matched"):
        return ActionResult(ok=False, message="日志条目未通过过滤器链匹配")

    # 2. route：解析转发目标
    destinations = route_svc.resolve_destinations(source_ref)
    if not destinations:
        return ActionResult(ok=False, message=f"来源 {source_ref} 无路由目标")

    results = []
    pipeline_status = "success"

    for dest in destinations:
        dest_name = dest.get("destination", {}).get("目标名称", "unknown")

        # 3. claim：分配转发租约
        lease = claim_svc.acquire_forward_lease(entry_ref, dest_name)
        if not lease.get("ok"):
            continue

        # 4. receipt：记录转发回执
        send_status = "success" if not simulate_failure else "failed"
        receipt = receipt_svc.record_receipt(entry_ref, dest_name, send_status)

        if send_status == "failed":
            # 进入重试流程
            retry_result = retry_svc.schedule_retry(entry_ref, "转发失败", max_retries=3)
            if retry_result.get("exceeded"):
                # 移入隔离
                quarantine_svc = service_for("quarantine")
                quarantine_svc.isolate_entry(entry_ref, "重试超限：转发失败")
            pipeline_status = "failed"

        results.append({
            "destination": dest_name,
            "lease": lease.get("lease"),
            "receipt": receipt.get("receipt"),
            "status": send_status,
        })

    # 5. cursor：推进消费位点
    cursor_svc.advance_cursor(source_ref, entry_ref)

    return ActionResult(
        ok=True,
        message=f"转发完成: {len(results)} 条目标, 状态 {pipeline_status}",
        entry={
            "entry_id": entry_id,
            "filter_match": match_result,
            "destinations": results,
            "pipeline_status": pipeline_status,
        },
    )


@router.get("/entry-status")
def entry_status(entry_id: int = Query(..., ge=1, description="日志条目ID")) -> ActionResult:
    """查询日志条目的完整转发管道状态。"""
    entry_svc = service_for("entry")
    snapshot = entry_svc.pipeline_snapshot(entry_id)
    if not snapshot.get("found"):
        return ActionResult(ok=False, message=f"日志条目 {entry_id} 不存在")
    return ActionResult(ok=True, message="查询成功", entry=snapshot)


@router.post("/retry-entry")
def retry_entry(
    entry_id: int = Query(..., ge=1, description="日志条目ID"),
    max_retries: int = Query(default=3, ge=1, le=10),
) -> ActionResult:
    """对失败的转发条目执行重试；超限则自动隔离。"""
    retry_svc = service_for("retry")
    quarantine_svc = service_for("quarantine")

    entry_ref = str(entry_id)
    result = retry_svc.schedule_retry(entry_ref, "手动重试", max_retries)

    if result.get("exceeded"):
        iso = quarantine_svc.isolate_entry(entry_ref, "手动重试超限")
        return ActionResult(ok=True, message="重试超限，已隔离", entry={"quarantine": iso, "retry_info": result})

    return ActionResult(ok=True, message=f"重试已预定，第 {result.get('retry_count')} 次", entry=result)


@router.get("/pipeline-metrics")
def pipeline_metrics(
    dest_name: str | None = Query(default=None, description="可选，指定目标名称查看单目标统计"),
) -> ActionResult:
    """管道吞吐量统计：入站/出站/成功率/失败率/重试/隔离。"""
    metrics_svc = service_for("metrics")
    if dest_name:
        result = metrics_svc.compute_destination_metrics(dest_name)
        return ActionResult(ok=True, message=f"目标 {dest_name} 统计", entry=result)

    stats = metrics_svc.aggregate_pipeline_metrics()
    return ActionResult(ok=True, message="全局管道统计", entry=stats)


@router.get("/pipeline-overview")
def pipeline_overview() -> ActionResult:
    """管道全貌：所有模块概览汇总。"""
    entries = service_for("entry").list_entries(size=200)[0]
    receipts = service_for("receipt").list_entries(size=200)[0]
    retries = service_for("retry").list_entries(size=200)[0]
    quarantines = service_for("quarantine").list_isolated()
    sources = service_for("source").list_entries(size=200)[0]
    destinations = service_for("destination").list_entries(size=200)[0]
    routes = service_for("route").list_entries(size=200)[0]
    cursors = service_for("cursor").list_entries(size=200)[0]

    overview = {
        "pipeline_stages": [
            {"stage": "entry", "entity": "日志条目", "count": len(entries)},
            {"stage": "filter", "entity": "过滤器链", "count": len(service_for("filter").list_entries(size=200)[0])},
            {"stage": "claim", "entity": "转发租约", "count": len(service_for("claim").list_entries(size=200)[0])},
            {"stage": "receipt", "entity": "转发回执", "count": len(receipts)},
            {"stage": "retry", "entity": "重试计划", "count": len(retries)},
            {"stage": "quarantine", "entity": "异常隔离", "count": len(quarantines)},
            {"stage": "cursor", "entity": "消费进度", "count": len(cursors)},
            {"stage": "metrics", "entity": "管道统计", "count": len(service_for("metrics").list_entries(size=200)[0])},
        ],
        "source_count": len(sources),
        "destination_count": len(destinations),
        "route_count": len(routes),
        "entry_count": len(entries),
        "receipt_count": len(receipts),
        "retry_count": len(retries),
        "quarantine_count": len(quarantines),
    }
    return ActionResult(ok=True, message="管道全貌", entry=overview)


@router.get("/cursor-position")
def cursor_position(source_ref: str = Query(..., description="来源标识")) -> ActionResult:
    """查询指定来源的消费位点。"""
    cursor_svc = service_for("cursor")
    result = cursor_svc.get_cursor(source_ref)
    if not result.get("found"):
        return ActionResult(ok=False, message=f"来源 {source_ref} 暂无消费进度")
    return ActionResult(ok=True, message=f"来源 {source_ref} 消费位点", entry=result)


@router.post("/quarantine-review")
def quarantine_review(
    entry_id: int = Query(..., ge=1, description="隔离条目ID"),
    action: str = Query(..., description="release 或 reject"),
) -> ActionResult:
    """复查隔离条目：释放回管道，或永久拒绝。"""
    quarantine_svc = service_for("quarantine")
    entries = [
        q for q in quarantine_svc.list_isolated()
        if str(q.get("条目编号")) == str(entry_id)
    ]
    if not entries:
        return ActionResult(ok=False, message=f"条目 {entry_id} 不在隔离中")

    entry = entries[0]
    if action == "release":
        quarantine_svc.run_action(entry.get("id"), "撤回记录")
        return ActionResult(ok=True, message=f"条目 {entry_id} 已从隔离释放")
    elif action == "reject":
        quarantine_svc.run_action(entry.get("id"), "确认隔离")
        return ActionResult(ok=True, message=f"条目 {entry_id} 已永久隔离")
    return ActionResult(ok=False, message=f"未知动作: {action}，可选 release/reject")