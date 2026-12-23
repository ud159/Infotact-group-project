import threading
import time

from runtime_instrumentation.event import EventType, ProfilerEvent
from runtime_instrumentation.profiler import Profiler


class ThreadInstrumentor:
    """Instruments thread execution and records lifecycle events."""

    def __init__(self, profiler: Profiler):

        if not isinstance(profiler, Profiler):
            raise TypeError("profiler must be a Profiler instance")

        self._profiler = profiler

    def create_thread(
        self,
        target,
        args=(),
        kwargs=None,
        name=None,
        daemon=None
    ) -> threading.Thread:

        if not callable(target):
            raise TypeError("target must be callable")

        if not isinstance(args, tuple):
            raise TypeError("args must be a tuple")

        if kwargs is None:
            kwargs = {}

        if not isinstance(kwargs, dict):
            raise TypeError("kwargs must be a dictionary")

        if name is None:
            name = getattr(target, "__name__", target.__class__.__name__)

        def wrapper():

            # Execute normally if profiler is stopped.
            if not self._profiler.is_running:
                target(*args, **kwargs)
                return

            start_time = time.perf_counter_ns()

            start_event = ProfilerEvent(
                event_type=EventType.THREAD_STARTED,
                name=name
            )

            execution_id = start_event.execution_id

            self._profiler.record_event(start_event)

            try:

                target(*args, **kwargs)

            except Exception:

                duration = time.perf_counter_ns() - start_time

                failed_event = ProfilerEvent(
                    event_type=EventType.THREAD_FAILED,
                    name=name,
                    execution_id=execution_id,
                    duration_ns=duration
                )

                self._profiler.record_event(failed_event)

                raise

            else:

                duration = time.perf_counter_ns() - start_time

                completed_event = ProfilerEvent(
                    event_type=EventType.THREAD_COMPLETED,
                    name=name,
                    execution_id=execution_id,
                    duration_ns=duration
                )

                self._profiler.record_event(completed_event)

        return threading.Thread(
            target=wrapper,
            name=name,
            daemon=daemon
        )