"""日志来源领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用；
管道路由：source → route(路由规则) → destination(转发目标)。"""
from __future__ import annotations

from typing import Any

from app.services.base import BaseModuleService
from app.store import store


class SourceService(BaseModuleService):
    MODULE = "source"
    ENTITY = "日志来源"
    OPERATION_TERM = "确认接入"
    ACTION_HOLD = None
    LIST_FIELDS = ["来源标识", "采集端口", "协议类型", "接入时间", "登记编号", "负责人", "生效版本", "附注"]
    REQUIRED_FIELDS = ["来源标识", "采集端口", "协议类型"]
    STATUS_ORDER = ["草稿", "待确认", "已确认", "已撤回"]
    ACTION_RULES = {"确认接入": "已确认", "提交确认": "待确认", "撤回记录": "已撤回"}
    NEGATIVE_ACTIONS = ["撤回记录"]

    def get_routes_for_source(self, source_ref: str) -> list[dict[str, Any]]:
        """获取该来源的所有路由规则。"""
        return [
            r for r in store.rows("route")
            if str(r.get("来源标识", "")) == source_ref
        ]
