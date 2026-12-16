import threading

from runtime_instrumentation.event import ProfilerEvent


class EventCollector:
    """
    Thread-safe collector for profiler events.
    """

    def __init__(self):
        self._events = []
        self._lock = threading.Lock()

    def record_event(self, event: ProfilerEvent) -> None:
        """
        Store a profiler event safely.
        """

        if not isinstance(event, ProfilerEvent):
            raise TypeError("event must be a ProfilerEvent")

        with self._lock:
            self._events.append(event)

    def get_events(self) -> list[ProfilerEvent]:
        """
        Return a snapshot of collected events.
        """

        with self._lock:
            return list(self._events)

    def clear_events(self) -> None:
        """
        Remove all collected events safely.
        """

        with self._lock:
            self._events.clear()

    @property
    def event_count(self) -> int:
        """
        Return the number of collected events.
        """

        with self._lock:
            return len(self._events)