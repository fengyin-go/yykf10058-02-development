"""管道统计领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：metrics(管道统计) 汇总吞吐量。"""
from __future__ import annotations

from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class MetricsService(BaseModuleService):
    MODULE = "metrics"
    ENTITY = "管道统计"
    OPERATION_TERM = "确认统计"
    ACTION_HOLD = None
    LIST_FIELDS = ["统计周期", "入站条数", "出站条数", "失败率", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["统计周期", "入站条数", "出站条数"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"确认统计": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def aggregate_pipeline_metrics(self) -> dict[str, Any]:
        """汇总管道吞吐量统计。"""
        allocations = store.rows("entry")
        receipts = store.rows("receipt")
        retries = store.rows("retry")
        quarantines = [r for r in store.rows("quarantine") if r.get("status") == "已确认"]

        in_count = len(allocations)
        succeeded = sum(1 for r in receipts if r.get("发送状态") == "success")
        failed = sum(1 for r in receipts if r.get("发送状态") == "failed")
        out_count = succeeded + failed
        failure_rate = round(failed / in_count * 100, 2) if in_count > 0 else 0
        throughput_rate = round(out_count / max(in_count, 1) * 100, 2)

        return {
            "entries_total": in_count,
            "forwarded_total": out_count,
            "succeeded": succeeded,
            "failed": failed,
            "failure_rate_percent": failure_rate,
            "throughput_percent": throughput_rate,
            "retry_count": len(retries),
            "quarantine_count": len(quarantines),
        }

    def compute_destination_metrics(self, dest_name: str) -> dict[str, Any]:
        """计算某个转发目标的统计。"""
        receipts = [
            r for r in store.rows("receipt")
            if r.get("目标名称") == dest_name
        ]
        succeeded = sum(1 for r in receipts if r.get("发送状态") == "success")
        failed = sum(1 for r in receipts if r.get("发送状态") == "failed")
        total = succeeded + failed
        return {
            "destination": dest_name,
            "total": total,
            "succeeded": succeeded,
            "failed": failed,
            "success_rate": round(succeeded / total * 100, 2) if total > 0 else 0,
        }
