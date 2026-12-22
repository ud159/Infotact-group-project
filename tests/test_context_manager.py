import unittest

from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.event import EventType
from runtime_instrumentation.context_manager import InstrumentationContext


class TestInstrumentationContext(unittest.TestCase):

    def setUp(self):
        self.profiler = Profiler()
        self.profiler.start()

    def test_successful_context(self):
        """Successful context should record start and completion."""

        with self.profiler.track("database_operation"):
            result = 10 + 20

        events = self.profiler.get_events()

        self.assertEqual(result, 30)
        self.assertEqual(len(events), 2)

        self.assertEqual(
            events[0].event_type,
            EventType.TASK_STARTED
        )

        self.assertEqual(
            events[1].event_type,
            EventType.TASK_COMPLETED
        )

    def test_failed_context(self):
        """Failed context should record a failure event."""

        with self.assertRaises(ValueError):
            with self.profiler.track("database_operation"):
                raise ValueError("Database error")

        events = self.profiler.get_events()

        self.assertEqual(len(events), 2)

        self.assertEqual(
            events[1].event_type,
            EventType.TASK_FAILED
        )

    def test_execution_duration(self):
        """Context manager should capture execution duration."""

        with self.profiler.track("sleep_operation"):
            pass

        events = self.profiler.get_events()

        completion_event = events[1]

        self.assertIsNotNone(completion_event.duration_ns)
        self.assertGreaterEqual(completion_event.duration_ns, 0)

    def test_execution_id_shared(self):
        """Start and completion events should share execution ID."""

        with self.profiler.track("sample_operation"):
            pass

        events = self.profiler.get_events()

        self.assertEqual(
            events[0].execution_id,
            events[1].execution_id
        )

    def test_context_when_profiler_stopped(self):
        """Context should execute normally without recording events."""

        self.profiler.stop()

        with self.profiler.track("sample_operation"):
            result = 100

        self.assertEqual(result, 100)
        self.assertEqual(len(self.profiler.get_events()), 0)

    def test_invalid_profiler(self):
        """Invalid profiler should raise TypeError."""

        with self.assertRaises(TypeError):
            InstrumentationContext("invalid", "sample")

    def test_invalid_name(self):
        """Empty context name should raise ValueError."""

        with self.assertRaises(ValueError):
            InstrumentationContext(self.profiler, "")


if __name__ == "__main__":
    unittest.main()