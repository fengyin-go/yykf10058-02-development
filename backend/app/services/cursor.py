"""消费进度领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：cursor(消费进度) 跟踪位点。"""
from __future__ import annotations

from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class CursorService(BaseModuleService):
    MODULE = "cursor"
    ENTITY = "消费进度"
    OPERATION_TERM = "登记进度"
    ACTION_HOLD = None
    LIST_FIELDS = ["来源标识", "最后条目", "消费时刻", "位点偏移", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["来源标识", "最后条目", "消费时刻"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"登记进度": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def advance_cursor(self, source_ref: str, last_entry: str, offset: int = 0) -> dict[str, Any]:
        """推进消费位点。"""
        import time
        now = int(time.time())
        existing = next(
            (c for c in store.rows(self.MODULE) if str(c.get("来源标识")) == source_ref), None
        )
        if existing:
            with store.edit(self.MODULE):
                for row in store.rows(self.MODULE):
                    if row.get("id") == existing.get("id"):
                        row["最后条目"] = last_entry
                        row["消费时刻"] = str(now)
                        row["位点偏移"] = str(offset)
                        return {"ok": True, "cursor": row}
        with store.edit(self.MODULE):
            rows = store.rows(self.MODULE)
            entry = {
                "id": max((int(r.get("id", 0)) for r in rows), default=0) + 1,
                "来源标识": source_ref,
                "最后条目": last_entry,
                "消费时刻": str(now),
                "位点偏移": str(offset),
                "登记编号": f"CURSOR-{source_ref}",
                "负责人": "pipeline",
                "生效版本": "1.0",
                "附注": "",
                "status": "已确认",
                "pending": False,
                "abnormal": False,
            }
            rows.append(entry)
            return {"ok": True, "cursor": entry}

    def get_cursor(self, source_ref: str) -> dict[str, Any]:
        """获取当前消费位点。"""
        entry = next(
            (c for c in store.rows(self.MODULE) if str(c.get("来源标识")) == source_ref), None
        )
        if entry is None:
            return {"source": source_ref, "found": False}
        return {"source": source_ref, "last_entry": entry.get("最后条目"), "offset": entry.get("位点偏移"), "found": True}
