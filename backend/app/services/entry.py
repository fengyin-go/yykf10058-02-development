"""日志条目领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：entry(日志条目) → filter(过滤器链匹配) → claim(转发租约) → receipt(转发回执)。"""
from __future__ import annotations

from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class EntryService(BaseModuleService):
    MODULE = "entry"
    ENTITY = "日志条目"
    OPERATION_TERM = "登记条目"
    ACTION_HOLD = None
    LIST_FIELDS = ["时间戳", "日志级别", "消息摘要", "来源标识", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["时间戳", "日志级别", "消息摘要"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"登记条目": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def pipeline_snapshot(self, entry_id: int) -> dict[str, Any]:
        """返回一个日志条目的全管道快照。"""
        entry = store.find(self.MODULE, entry_id)
        if entry is None:
            return {"entry_id": entry_id, "found": False}
        entry_ref = str(entry_id)
        claims = [r for r in store.rows("claim") if str(r.get("条目编号")) == entry_ref]
        receipts = [r for r in store.rows("receipt") if str(r.get("条目编号")) == entry_ref]
        retries = [r for r in store.rows("retry") if str(r.get("条目编号")) == entry_ref]
        quarantines = [r for r in store.rows("quarantine") if str(r.get("条目编号")) == entry_ref]
        return {
            "entry": entry,
            "filter_matched": bool(claims),
            "claim_count": len(claims),
            "receipt_count": len(receipts),
            "retry_count": len(retries),
            "quarantine_count": len(quarantines),
            "claims": claims,
            "receipts": receipts,
            "quarantines": quarantines,
            "found": True,
        }
