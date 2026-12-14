
from dataclasses import dataclass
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


@dataclass(frozen=True, slots=True)#slots->>Reduces per-instance memory overhead
class ProfilerEvent:
    """Immutable representation of a runtime event."""

    event_type: EventType
    name: str

    def __post_init__(self) -> None:#itis intiaiates as soon as generator finishes
        """Validate event data after object creation."""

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

    def to_dict(self) -> dict[str, str]:
        """Convert the event into a dictionary."""

        return {
            "event_type": self.event_type.value,
            "name": self.name
        }
