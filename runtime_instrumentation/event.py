
from dataclasses import dataclass
from enum import Enum


class EventType(Enum):#It defines a fixed collection of allowed event type
    TASK_CREATED = "TASK_CREATED"
    TASK_STARTED = "TASK_STARTED"
    TASK_COMPLETED = "TASK_COMPLETED"
    TASK_FAILED = "TASK_FAILED"

    THREAD_STARTED = "THREAD_STARTED"
    THREAD_COMPLETED = "THREAD_COMPLETED"
    THREAD_FAILED = "THREAD_FAILED"


@dataclass(frozen=True)
class ProfilerEvent:
    event_type: EventType
    name: str

    def __post_init__(self):#We use it to validate:
        if not isinstance(self.event_type, EventType):
            raise TypeError("event_type must be an EventType")

        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("name must be a non-empty string")

    def to_dict(self):
        return {
            "event_type": self.event_type.value,
            "name": self.name
        }
