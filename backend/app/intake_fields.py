from pydantic import BaseModel, ConfigDict, Field


class Intake(BaseModel):
    model_config = ConfigDict(extra='forbid', str_strip_whitespace=True)


class SourceInput(Intake):
    '管道管理员在日志来源中核对来源标识和采集端口，由负责人执行确认接入。'
    field_1: str = Field(
        alias='来源标识',
        min_length=1,
    )
    field_2: str = Field(
        alias='采集端口',
        min_length=1,
    )
    field_3: str = Field(
        alias='协议类型',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='接入时间',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class FilterInput(Intake):
    '管道管理员在过滤器链中核对过滤器名称和匹配条件，由负责人执行发布过滤。'
    field_1: str = Field(
        alias='过滤器名称',
        min_length=1,
    )
    field_2: str = Field(
        alias='匹配条件',
        min_length=1,
    )
    field_3: str = Field(
        alias='处理动作',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='执行顺序',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class EntryInput(Intake):
    '管道管理员在日志条目中核对时间戳和日志级别，由负责人执行登记条目。'
    field_1: str = Field(
        alias='时间戳',
        min_length=1,
    )
    field_2: str = Field(
        alias='日志级别',
        min_length=1,
    )
    field_3: str = Field(
        alias='消息摘要',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='来源标识',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class DestinationInput(Intake):
    '管道管理员在转发目标中核对目标名称和接收地址，由负责人执行确认目标。'
    field_1: str = Field(
        alias='目标名称',
        min_length=1,
    )
    field_2: str = Field(
        alias='接收地址',
        min_length=1,
    )
    field_3: str = Field(
        alias='传输协议',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='认证凭证',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class RouteInput(Intake):
    '管道管理员在路由规则中核对规则名称和来源标识，由负责人执行发布规则。'
    field_1: str = Field(
        alias='规则名称',
        min_length=1,
    )
    field_2: str = Field(
        alias='来源标识',
        min_length=1,
    )
    field_3: str = Field(
        alias='目标名称',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='优先级',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class ClaimInput(Intake):
    '管道管理员在转发租约中核对条目编号和目标名称，由负责人执行确认租约。'
    field_1: str = Field(
        alias='条目编号',
        min_length=1,
    )
    field_2: str = Field(
        alias='目标名称',
        min_length=1,
    )
    field_3: str = Field(
        alias='领取时刻',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='到期时刻',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class ReceiptInput(Intake):
    '管道管理员在转发回执中核对条目编号和目标名称，由负责人执行签收回执。'
    field_1: str = Field(
        alias='条目编号',
        min_length=1,
    )
    field_2: str = Field(
        alias='目标名称',
        min_length=1,
    )
    field_3: str = Field(
        alias='发送状态',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='回执时刻',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class RetryInput(Intake):
    '管道管理员在重试计划中核对条目编号和失败原因，由负责人执行确认重试。'
    field_1: str = Field(
        alias='条目编号',
        min_length=1,
    )
    field_2: str = Field(
        alias='失败原因',
        min_length=1,
    )
    field_3: str = Field(
        alias='计划时间',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='剩余次数',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class QuarantineInput(Intake):
    '管道管理员在异常隔离中核对条目编号和隔离原因，由负责人执行确认隔离。'
    field_1: str = Field(
        alias='条目编号',
        min_length=1,
    )
    field_2: str = Field(
        alias='隔离原因',
        min_length=1,
    )
    field_3: str = Field(
        alias='隔离时间',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='恢复条件',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class ReplayInput(Intake):
    '管道管理员在重放请求中核对起始时间和结束时间，由负责人执行核准重放。'
    field_1: str = Field(
        alias='起始时间',
        min_length=1,
    )
    field_2: str = Field(
        alias='结束时间',
        min_length=1,
    )
    field_3: str = Field(
        alias='来源标识',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='目标名称',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class CursorInput(Intake):
    '管道管理员在消费进度中核对来源标识和最后条目，由负责人执行登记进度。'
    field_1: str = Field(
        alias='来源标识',
        min_length=1,
    )
    field_2: str = Field(
        alias='最后条目',
        min_length=1,
    )
    field_3: str = Field(
        alias='消费时刻',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='位点偏移',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class WindowInput(Intake):
    '管道管理员在转发窗口中核对窗口名称和开始时间，由负责人执行确认窗口。'
    field_1: str = Field(
        alias='窗口名称',
        min_length=1,
    )
    field_2: str = Field(
        alias='开始时间',
        min_length=1,
    )
    field_3: str = Field(
        alias='结束时间',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='吞吐上限',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class BatchInput(Intake):
    '管道管理员在批量转发中核对批次编号和来源标识，由负责人执行确认批次。'
    field_1: str = Field(
        alias='批次编号',
        min_length=1,
    )
    field_2: str = Field(
        alias='来源标识',
        min_length=1,
    )
    field_3: str = Field(
        alias='条目数量',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='目标名称',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class RetentionInput(Intake):
    '管道管理员在留存规则中核对保留天数和清理范围，由负责人执行发布规则。'
    field_1: str = Field(
        alias='保留天数',
        min_length=1,
    )
    field_2: str = Field(
        alias='清理范围',
        min_length=1,
    )
    field_3: str = Field(
        alias='归档位置',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='执行频率',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class MetricsInput(Intake):
    '管道管理员在管道统计中核对统计周期和入站条数，由负责人执行确认统计。'
    field_1: str = Field(
        alias='统计周期',
        min_length=1,
    )
    field_2: str = Field(
        alias='入站条数',
        min_length=1,
    )
    field_3: str = Field(
        alias='出站条数',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='失败率',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class AuditInput(Intake):
    '管道管理员在操作审计中核对操作时间和操作类型，由负责人执行确认审计。'
    field_1: str = Field(
        alias='操作时间',
        min_length=1,
    )
    field_2: str = Field(
        alias='操作类型',
        min_length=1,
    )
    field_3: str = Field(
        alias='操作人员',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='影响条目',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class AlertInput(Intake):
    '管道管理员在告警规则中核对告警名称和触发条件，由负责人执行确认告警。'
    field_1: str = Field(
        alias='告警名称',
        min_length=1,
    )
    field_2: str = Field(
        alias='触发条件',
        min_length=1,
    )
    field_3: str = Field(
        alias='通知方式',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='接收人员',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class HandoverInput(Intake):
    '管道管理员在节点交接中核对交出节点和接手节点，由负责人执行完成交接。'
    field_1: str = Field(
        alias='交出节点',
        min_length=1,
    )
    field_2: str = Field(
        alias='接手节点',
        min_length=1,
    )
    field_3: str = Field(
        alias='未完成数',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='接班时刻',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class FormatInput(Intake):
    '管道管理员在报文格式中核对格式名称和编码方式，由负责人执行确认格式。'
    field_1: str = Field(
        alias='格式名称',
        min_length=1,
    )
    field_2: str = Field(
        alias='编码方式',
        min_length=1,
    )
    field_3: str = Field(
        alias='分隔符',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='时间格式',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


class TemplateInput(Intake):
    '管道管理员在通知模板中核对模板名称和模板类型，由负责人执行确认模板。'
    field_1: str = Field(
        alias='模板名称',
        min_length=1,
    )
    field_2: str = Field(
        alias='模板类型',
        min_length=1,
    )
    field_3: str = Field(
        alias='标题格式',
        min_length=1,
    )
    field_4: str | None = Field(
        alias='正文格式',
        default=None,
    )
    field_5: str | None = Field(
        alias='登记编号',
        default=None,
    )
    field_6: str | None = Field(
        alias='负责人',
        default=None,
    )
    field_7: str | None = Field(
        alias='生效版本',
        default=None,
    )
    field_8: str | None = Field(
        alias='附注',
        default=None,
    )


PAYLOADS = {
    'source': SourceInput,
    'filter': FilterInput,
    'entry': EntryInput,
    'destination': DestinationInput,
    'route': RouteInput,
    'claim': ClaimInput,
    'receipt': ReceiptInput,
    'retry': RetryInput,
    'quarantine': QuarantineInput,
    'replay': ReplayInput,
    'cursor': CursorInput,
    'window': WindowInput,
    'batch': BatchInput,
    'retention': RetentionInput,
    'metrics': MetricsInput,
    'audit': AuditInput,
    'alert': AlertInput,
    'handover': HandoverInput,
    'format': FormatInput,
    'template': TemplateInput,
}
