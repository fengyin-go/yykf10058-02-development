"""转发租约领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：claim(转发租约) → 获取转发执行权。"""
from __future__ import annotations

import time
from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class ClaimService(BaseModuleService):
    MODULE = "claim"
    ENTITY = "转发租约"
    OPERATION_TERM = "确认租约"
    ACTION_HOLD = None
    LIST_FIELDS = ["条目编号", "目标名称", "领取时刻", "到期时刻", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["条目编号", "目标名称", "领取时刻"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"确认租约": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def acquire_forward_lease(self, entry_ref: str, destination: str, ttl_seconds: int = 300) -> dict[str, Any]:
        """为日志条目分配转发租约。"""
        now = int(time.time())
        with store.edit(self.MODULE):
            rows = store.rows(self.MODULE)
            lease = {
                "id": max((int(r.get("id", 0)) for r in rows), default=0) + 1,
                "条目编号": entry_ref,
                "目标名称": destination,
                "领取时刻": str(now),
                "到期时刻": str(now + ttl_seconds),
                "登记编号": f"FWD-{entry_ref}-{destination}",
                "负责人": destination,
                "生效版本": "1.0",
                "附注": "管道自动转发",
                "status": "已确认",
                "pending": False,
                "abnormal": False,
            }
            rows.append(lease)
            return {"ok": True, "lease": lease}

    def release_lease(self, claim_id: int) -> dict[str, Any]:
        """释放转发租约。"""
        with store.edit(self.MODULE):
            entry = store.find(self.MODULE, claim_id)
            if entry is None:
                return {"ok": False, "message": f"租约 {claim_id} 不存在"}
            entry["status"] = "已撤回"
            return {"ok": True, "message": "租约已释放"}
