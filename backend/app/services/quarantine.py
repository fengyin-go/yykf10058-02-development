"""异常隔离领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：quarantine(异常隔离) ← 重试超限条目自动隔离。"""
from __future__ import annotations

import time
from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class QuarantineService(BaseModuleService):
    MODULE = "quarantine"
    ENTITY = "异常隔离"
    OPERATION_TERM = "确认隔离"
    ACTION_HOLD = None
    LIST_FIELDS = ["条目编号", "隔离原因", "隔离时间", "恢复条件", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["条目编号", "隔离原因", "隔离时间"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"确认隔离": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def isolate_entry(self, entry_ref: str, reason: str, release_condition: str = "") -> dict[str, Any]:
        """将重试超限的日志条目移入隔离。"""
        now = int(time.time())
        existing = [
            q for q in store.rows(self.MODULE)
            if str(q.get("条目编号")) == entry_ref and q.get("status") == "已确认"
        ]
        if existing:
            return {"ok": False, "message": f"条目 {entry_ref} 已在隔离中", "entry": existing[0]}
        with store.edit(self.MODULE):
            rows = store.rows(self.MODULE)
            entry = {
                "id": max((int(r.get("id", 0)) for r in rows), default=0) + 1,
                "条目编号": entry_ref,
                "隔离原因": reason,
                "隔离时间": str(now),
                "恢复条件": release_condition or "人工复查",
                "登记编号": f"QWAR-{entry_ref}",
                "负责人": "system",
                "生效版本": "1.0",
                "附注": "重试超限自动隔离",
                "status": "已确认",
                "pending": False,
                "abnormal": True,
            }
            rows.append(entry)
            return {"ok": True, "entry": entry}

    def list_isolated(self) -> list[dict[str, Any]]:
        """列出所有隔离中的条目。"""
        return [r for r in store.rows(self.MODULE) if r.get("status") == "已确认"]
