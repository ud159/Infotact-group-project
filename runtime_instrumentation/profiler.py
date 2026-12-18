from runtime_instrumentation.collector import EventCollector
from runtime_instrumentation.event import ProfilerEvent


class Profiler:
    """Controls runtime instrumentation and event collection."""

    def __init__(self):
        self._is_running = False
        self._collector = EventCollector()

    @property
    def is_running(self) -> bool:
        return self._is_running

    def start(self) -> bool:
        if self._is_running:
            return False

        self._is_running = True
        return True

    def stop(self) -> bool:
        if not self._is_running:
            return False

        self._is_running = False
        return True

    def record_event(self, event: ProfilerEvent) -> bool:
        """Record an event only when profiling is active."""

        if not self._is_running:
            return False

        self._collector.record_event(event)
        return True

    def get_events(self) -> list[ProfilerEvent]:
        """Return collected events."""

        return self._collector.get_events()

    def clear_events(self) -> None:
        """Remove all collected events."""

        self._collector.clear_events()