from __future__ import annotations

import random
from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod


def _encode_varint(n: int) -> bytes:
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def _pb_varint(field: int, value: int) -> bytes:
    return _encode_varint(field << 3) + _encode_varint(value & 0xFFFFFFFFFFFFFFFF)


def _pb_bytes(field: int, data: bytes) -> bytes:
    return _encode_varint((field << 3) | 2) + _encode_varint(len(data)) + data


def _pb_str(field: int, text: str) -> bytes:
    return _pb_bytes(field, text.encode("utf-8"))


def encode_schedule_text_task(
    *,
    peer_type: int,
    peer_id: int,
    text: str,
    scheduled_at_seconds: int,
    access_hash: int = 0,
    random_id: Optional[int] = None,
) -> bytes:
    """
    Encodes a `bale.schedule.v1.Scheduler/ScheduleTask` protobuf payload for a text message.

    Matches Bale's live wire format (verified against `next-ws.bale.ai`):
      - `ExPeer` (1): `{1: type, 2: id, 3: access_hash}`
      - `Timestamp` (2): `{1: epoch_seconds}`
      - `TaskPayload` (3): `{1: TaskSendMessage {1: RequestSendMessage}}`
      - `TextMessage` inside `RequestSendMessage.content` (3) is field **15**.
    """
    rid = random_id if random_id is not None else random.randint(10**14, 10**15)
    ex_peer = _pb_varint(1, peer_type) + _pb_varint(2, peer_id) + _pb_varint(3, access_hash)
    req_send = (
        _pb_bytes(1, ex_peer)
        + _pb_varint(2, rid)
        + _pb_bytes(3, _pb_bytes(15, _pb_str(1, text)))
        + _pb_bytes(6, ex_peer)
    )
    return (
        _pb_bytes(1, ex_peer)
        + _pb_bytes(2, _pb_varint(1, int(scheduled_at_seconds)))
        + _pb_bytes(3, _pb_bytes(1, _pb_bytes(1, req_send)))
    )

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
    "encode_schedule_text_task",
)
