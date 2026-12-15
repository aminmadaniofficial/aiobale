from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class ExecuteTaskNow(BaleMethod):
    """RPC method `ExecuteTaskNow` on service `Services.SCHEDULER`."""

    __service__ = Services.SCHEDULER.value
    __method__ = "ExecuteTaskNow"
    __returning__ = BaleObject

    task_id: Optional[int] = Field(None, alias="1")

class ListTasks(BaleMethod):
    """RPC method `ListTasks` on service `Services.SCHEDULER`."""

    __service__ = Services.SCHEDULER.value
    __method__ = "ListTasks"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    type: Optional[int] = Field(None, alias="2")
    status: Optional[int] = Field(None, alias="3")

class PeersWithScheduleTask(BaleMethod):
    """RPC method `PeersWithScheduleTask` on service `Services.SCHEDULER`."""

    __service__ = Services.SCHEDULER.value
    __method__ = "PeersWithScheduleTask"
    __returning__ = BaleObject

class ReScheduleTask(BaleMethod):
    """RPC method `ReScheduleTask` on service `Services.SCHEDULER`."""

    __service__ = Services.SCHEDULER.value
    __method__ = "ReScheduleTask"
    __returning__ = BaleObject

    task_id: Optional[int] = Field(None, alias="1")
    scheduled_at: Optional[Any] = Field(None, alias="2")
    payload: Optional[Any] = Field(None, alias="3")

class ScheduleTask(BaleMethod):
    """RPC method `ScheduleTask` on service `Services.SCHEDULER`."""

    __service__ = Services.SCHEDULER.value
    __method__ = "ScheduleTask"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    scheduled_at: Optional[Any] = Field(None, alias="2")
    payload: Optional[Any] = Field(None, alias="3")

class UnScheduleTask(BaleMethod):
    """RPC method `UnScheduleTask` on service `Services.SCHEDULER`."""

    __service__ = Services.SCHEDULER.value
    __method__ = "UnScheduleTask"
    __returning__ = BaleObject

    task_i_ds: Optional[List[int]] = Field(None, alias="1")

__all__ = (
    "ExecuteTaskNow",
    "ListTasks",
    "PeersWithScheduleTask",
    "ReScheduleTask",
    "ScheduleTask",
    "UnScheduleTask",
)
