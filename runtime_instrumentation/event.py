import threading
import time
import uuid

from dataclasses import dataclass, field
from enum import Enum


class EventType(Enum):
    """Supported runtime instrumentation event types."""

    TASK_CREATED = "TASK_CREATED"
    TASK_STARTED = "TASK_STARTED"
    TASK_COMPLETED = "TASK_COMPLETED"
    TASK_FAILED = "TASK_FAILED"

    THREAD_STARTED = "THREAD_STARTED"
    THREAD_COMPLETED = "THREAD_COMPLETED"
    THREAD_FAILED = "THREAD_FAILED"


@dataclass(frozen=True, slots=True)
class ProfilerEvent:
    """Immutable representation of a runtime event."""

    event_type: EventType
    name: str

    event_id: str = field(
        default_factory=lambda: uuid.uuid4().hex
    )

    execution_id: str = field(
        default_factory=lambda: uuid.uuid4().hex
    )

    timestamp_ns: int = field(
        default_factory=time.perf_counter_ns
    )

    wall_time_ns: int = field(
        default_factory=time.time_ns
    )

    thread_id: int = field(
        default_factory=threading.get_ident
    )

    def __post_init__(self) -> None:

        if not isinstance(self.event_type, EventType):
            raise TypeError(
                "event_type must be an EventType instance"
            )

        if not isinstance(self.name, str):
            raise TypeError("name must be a string")

        if not self.name.strip():
            raise ValueError(
                "name cannot be empty or contain only whitespace"
            )

        if not isinstance(self.event_id, str) or not self.event_id:
            raise ValueError("event_id must be a non-empty string")

        if not isinstance(self.execution_id, str) or not self.execution_id:
            raise ValueError("execution_id must be a non-empty string")

        if not isinstance(self.timestamp_ns, int) or self.timestamp_ns < 0:
            raise ValueError("timestamp_ns must be a non-negative integer")

        if not isinstance(self.wall_time_ns, int) or self.wall_time_ns < 0:
            raise ValueError("wall_time_ns must be a non-negative integer")

        if not isinstance(self.thread_id, int):
            raise TypeError("thread_id must be an integer")

    def to_dict(self) -> dict[str, str | int]:
        """Convert the event into a dictionary."""

        return {
            "event_id": self.event_id,
            "execution_id": self.execution_id,
            "event_type": self.event_type.value,
            "name": self.name,
            "timestamp_ns": self.timestamp_ns,
            "wall_time_ns": self.wall_time_ns,
            "thread_id": self.thread_id,
        }