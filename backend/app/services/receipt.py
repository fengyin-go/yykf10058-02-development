"""转发回执领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：receipt(转发回执) ← 转发完成后记录发送状态。"""
from __future__ import annotations

import time
from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class ReceiptService(BaseModuleService):
    MODULE = "receipt"
    ENTITY = "转发回执"
    OPERATION_TERM = "签收回执"
    ACTION_HOLD = None
    LIST_FIELDS = ["条目编号", "目标名称", "发送状态", "回执时刻", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["条目编号", "目标名称", "发送状态"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"签收回执": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def record_receipt(self, entry_ref: str, destination: str, status: str) -> dict[str, Any]:
        """记录转发回执。"""
        now = int(time.time())
        with store.edit(self.MODULE):
            rows = store.rows(self.MODULE)
            entry = {
                "id": max((int(r.get("id", 0)) for r in rows), default=0) + 1,
                "条目编号": entry_ref,
                "目标名称": destination,
                "发送状态": status,
                "回执时刻": str(now),
                "登记编号": f"RCPT-{entry_ref}-{destination}",
                "负责人": "pipeline",
                "生效版本": "1.0",
                "附注": "",
                "status": "已确认",
                "pending": False,
                "abnormal": status == "failed",
            }
            rows.append(entry)
            return {"ok": True, "receipt": entry}
