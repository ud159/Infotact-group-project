import time

from runtime_instrumentation.event import EventType, ProfilerEvent
from runtime_instrumentation.profiler import Profiler


class InstrumentationContext:
    """Context manager for tracking code block execution."""

    def __init__(self, profiler: Profiler, name: str):

        if not isinstance(profiler, Profiler):
            raise TypeError("profiler must be a Profiler instance")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string")

        self._profiler = profiler
        self._name = name
        self._start_time = None
        self._execution_id = None

    def __enter__(self):
        """Start tracking when entering the context."""

        if self._profiler.is_running:

            self._start_time = time.perf_counter_ns()

            start_event = ProfilerEvent(
                EventType.TASK_STARTED,
                self._name
            )

            self._execution_id = start_event.execution_id

            self._profiler.record_event(start_event)

        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Record completion or failure when leaving the context."""

        if self._start_time is None:
            return False

        duration = time.perf_counter_ns() - self._start_time

        event_type = (
            EventType.TASK_FAILED
            if exc_type is not None
            else EventType.TASK_COMPLETED
        )

        event = ProfilerEvent(
            event_type=event_type,
            name=self._name,
            execution_id=self._execution_id,
            duration_ns=duration
        )

        self._profiler.record_event(event)

        return False