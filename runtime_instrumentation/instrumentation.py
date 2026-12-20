import time
from functools import wraps
from typing import Callable, Any

from runtime_instrumentation.event import EventType, ProfilerEvent
from runtime_instrumentation.profiler import Profiler


class FunctionInstrumentor:
    """Automatically instruments function execution."""

    def __init__(self, profiler: Profiler):
        self._profiler = profiler


        #def multiply(a, b):
         #return a * b
        # #instrumented_multiply = instrumentor.instrument(multiply)
        #Now instrumented_multiply contains the wrapper.

#Whenever we call it, the instrumentation logic executes.
    def instrument(self, func: Callable) -> Callable:
        """Wrap a function and capture its execution events."""

        if not callable(func):
            raise TypeError("func must be callable")

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:

            if not self._profiler.is_running:
                return func(*args, **kwargs)

            start_time = time.perf_counter_ns()

            start_event = ProfilerEvent(
                EventType.TASK_STARTED,
                func.__name__
            )

            self._profiler.record_event(start_event)

            try:
                result = func(*args, **kwargs)

            except Exception:
                failed_event = ProfilerEvent(
                    EventType.TASK_FAILED,
                    func.__name__
                )

                self._profiler.record_event(failed_event)

                raise

            else:
                completed_event = ProfilerEvent(
                    EventType.TASK_COMPLETED,
                    func.__name__
                )

                self._profiler.record_event(completed_event)

                return result

        return wrapper