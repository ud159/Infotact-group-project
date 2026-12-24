from runtime_instrumentation.event import EventType, ProfilerEvent


class PerformanceMetrics:
    """Calculates performance statistics from profiler events."""

    def __init__(self):
        self._total_executions = 0
        self._successful_executions = 0
        self._failed_executions = 0
        self._durations = []

    def calculate(self, events: list[ProfilerEvent]) -> dict:

        if not isinstance(events, list):
            raise TypeError("events must be a list")

        executions = {}

        for event in events:

            if not isinstance(event, ProfilerEvent):
                raise TypeError("All items must be ProfilerEvent instances")

            if event.event_type in (
                EventType.TASK_STARTED,
                EventType.THREAD_STARTED
            ):
                executions[event.execution_id] = {
                    "status": "started",
                    "duration": None
                }

            elif event.event_type in (
                EventType.TASK_COMPLETED,
                EventType.THREAD_COMPLETED
            ):
                executions[event.execution_id] = {
                    "status": "completed",
                    "duration": event.duration_ns
                }

            elif event.event_type in (
                EventType.TASK_FAILED,
                EventType.THREAD_FAILED
            ):
                executions[event.execution_id] = {
                    "status": "failed",
                    "duration": event.duration_ns
                }

        completed = [
            execution for execution in executions.values()
            if execution["status"] == "completed"
        ]

        failed = [
            execution for execution in executions.values()
            if execution["status"] == "failed"
        ]

        durations = [
            execution["duration"]
            for execution in executions.values()
            if execution["duration"] is not None
        ]

        self._total_executions = len(completed) + len(failed)
        self._successful_executions = len(completed)
        self._failed_executions = len(failed)
        self._durations = durations

        return self.get_report()

    def get_report(self) -> dict:

        total_duration = sum(self._durations)

        return {
            "total_executions": self._total_executions,
            "successful_executions": self._successful_executions,
            "failed_executions": self._failed_executions,
            "average_duration_ns": (
                total_duration / len(self._durations)
                if self._durations else 0
            ),
            "minimum_duration_ns": (
                min(self._durations)
                if self._durations else 0
            ),
            "maximum_duration_ns": (
                max(self._durations)
                if self._durations else 0
            ),
            "total_duration_ns": total_duration
        }