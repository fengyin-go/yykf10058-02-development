"""领域服务注册表：通用资源路由按模块 key 分派到独立业务服务。"""
from __future__ import annotations

from app.services.base import BaseModuleService
from app.services.source import SourceService
from app.services.filter import FilterService
from app.services.entry import EntryService
from app.services.destination import DestinationService
from app.services.route import RouteService
from app.services.claim import ClaimService
from app.services.receipt import ReceiptService
from app.services.retry import RetryService
from app.services.quarantine import QuarantineService
from app.services.replay import ReplayService
from app.services.cursor import CursorService
from app.services.window import WindowService
from app.services.batch import BatchService
from app.services.retention import RetentionService
from app.services.metrics import MetricsService
from app.services.audit import AuditService
from app.services.alert import AlertService
from app.services.handover import HandoverService
from app.services.format import FormatService
from app.services.template import TemplateService

SERVICES: dict[str, BaseModuleService] = {
    "source": SourceService(),
    "filter": FilterService(),
    "entry": EntryService(),
    "destination": DestinationService(),
    "route": RouteService(),
    "claim": ClaimService(),
    "receipt": ReceiptService(),
    "retry": RetryService(),
    "quarantine": QuarantineService(),
    "replay": ReplayService(),
    "cursor": CursorService(),
    "window": WindowService(),
    "batch": BatchService(),
    "retention": RetentionService(),
    "metrics": MetricsService(),
    "audit": AuditService(),
    "alert": AlertService(),
    "handover": HandoverService(),
    "format": FormatService(),
    "template": TemplateService(),
}


def service_for(module: str) -> BaseModuleService | None:
    return SERVICES.get(module)
