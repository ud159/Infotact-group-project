from runtime_instrumentation.collector import EventCollector
from runtime_instrumentation.event import ProfilerEvent
from runtime_instrumentation.metrics import PerformanceMetrics

class Profiler:

    def __init__(self):
        self._is_running = False
        self._collector = EventCollector()
        self._metrics = PerformanceMetrics()

    def get_performance_metrics(self) -> dict:
        """Calculate performance metrics from recorded events."""

        events = self.get_events()

        return self._metrics.calculate(events)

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
        if not isinstance(event, ProfilerEvent):
            raise TypeError("event must be a ProfilerEvent instance")

        if not self._is_running:
            return False

        self._collector.record_event(event)
        return True

    def get_events(self) -> list[ProfilerEvent]:
        return self._collector.get_events()

    def clear_events(self) -> None:
        self._collector.clear_events()

    def track(self, name: str):
        """Create a context manager for tracking code execution."""

        from runtime_instrumentation.context_manager import InstrumentationContext

        return InstrumentationContext(self, name)