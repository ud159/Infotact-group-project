import threading

from runtime_instrumentation.event import EventType, ProfilerEvent


class EventCollector:
    """Thread-safe storage and retrieval of profiler events."""

    def __init__(self):
        self._events: list[ProfilerEvent] = []
        self._lock = threading.Lock()

    def record_event(self, event: ProfilerEvent) -> None:
        """Store a profiler event."""

        if not isinstance(event, ProfilerEvent):
            raise TypeError("event must be a ProfilerEvent instance")

        with self._lock:
            self._events.append(event)

    def get_events(
        self,
        event_type: EventType | None = None,
        execution_id: str | None = None,
        name: str | None = None
    ) -> list[ProfilerEvent]:
        """Retrieve events using optional filters."""

        with self._lock:
            events = list(self._events)

        if event_type is not None:
            events = [
                event for event in events
                if event.event_type == event_type
            ]

        if execution_id is not None:
            events = [
                event for event in events
                if event.execution_id == execution_id
            ]

        if name is not None:
            events = [
                event for event in events
                if event.name == name
            ]

        return events

    def get_latest_events(self, limit: int) -> list[ProfilerEvent]:
        """Return the latest N events."""

        if not isinstance(limit, int) or isinstance(limit, bool):
            raise TypeError("limit must be an integer")

        if limit < 0:
            raise ValueError("limit cannot be negative")

        with self._lock:
            if limit == 0:
                return []

            return list(self._events[-limit:])

    def clear_events(self) -> None:
        """Remove all stored events."""

        with self._lock:
            self._events.clear()

    @property
    def event_count(self) -> int:
        """Return the total number of stored events."""

        with self._lock:
            return len(self._events)