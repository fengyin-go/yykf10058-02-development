"""重试计划领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：retry(重试计划) → quarantine(异常隔离)。"""
from __future__ import annotations

from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class RetryService(BaseModuleService):
    MODULE = "retry"
    ENTITY = "重试计划"
    OPERATION_TERM = "确认重试"
    ACTION_HOLD = None
    LIST_FIELDS = ["条目编号", "失败原因", "计划时间", "剩余次数", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["条目编号", "失败原因", "计划时间"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"确认重试": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def schedule_retry(self, entry_ref: str, reason: str, max_retries: int = 3) -> dict[str, Any]:
        """为失败的日志转发预定重试计划。"""
        import time
        now = int(time.time())
        existing = [
            r for r in store.rows(self.MODULE)
            if str(r.get("条目编号")) == entry_ref
        ]
        retry_count = len(existing)
        if retry_count >= max_retries:
            return {"ok": False, "exceeded": True, "retry_count": retry_count, "max_retries": max_retries}

        with store.edit(self.MODULE):
            rows = store.rows(self.MODULE)
            entry = {
                "id": max((int(r.get("id", 0)) for r in rows), default=0) + 1,
                "条目编号": entry_ref,
                "失败原因": reason,
                "计划时间": str(now + 60 * (retry_count + 1)),
                "剩余次数": str(max_retries - retry_count - 1),
                "登记编号": f"RETRY-{entry_ref}-{retry_count + 1}",
                "负责人": "system",
                "生效版本": "1.0",
                "附注": f"第 {retry_count + 1}/{max_retries} 次重试",
                "status": "已确认",
                "pending": True,
                "abnormal": True,
            }
            rows.append(entry)
            return {"ok": True, "retry_count": retry_count + 1, "max_retries": max_retries}
