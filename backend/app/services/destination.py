"""转发目标领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：route → destination(转发目标) ← 日志转发终点。"""
from __future__ import annotations

from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class DestinationService(BaseModuleService):
    MODULE = "destination"
    ENTITY = "转发目标"
    OPERATION_TERM = "确认目标"
    ACTION_HOLD = None
    LIST_FIELDS = ["目标名称", "接收地址", "传输协议", "认证凭证", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["目标名称", "接收地址", "传输协议"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"确认目标": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def get_destination_info(self, dest_name: str) -> dict[str, Any] | None:
        """获取目标详细信息。"""
        return next(
            (d for d in store.rows(self.MODULE) if d.get("目标名称") == dest_name), None
        )
