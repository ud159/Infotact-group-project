import unittest

from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.event import EventType, ProfilerEvent


class TestProfiler(unittest.TestCase):

    def setUp(self):
        """Create a fresh profiler before every test."""
        self.profiler = Profiler()

    def test_initial_state(self):
        """Profiler should initially be stopped."""

        self.assertFalse(self.profiler.is_running)

    def test_start(self):
        """Starting profiler should change its state."""

        result = self.profiler.start()

        self.assertIs(result, True)
        self.assertTrue(self.profiler.is_running)

    def test_stop(self):
        """Stopping profiler should change its state."""

        self.profiler.start()

        result = self.profiler.stop()

        self.assertIs(result, True)
        self.assertFalse(self.profiler.is_running)

    def test_repeated_start(self):
        """Starting an already running profiler should return False."""

        first_result = self.profiler.start()
        second_result = self.profiler.start()

        self.assertIs(first_result, True)
        self.assertIs(second_result, False)
        self.assertTrue(self.profiler.is_running)

    def test_repeated_stop(self):
        """Stopping an already stopped profiler should return False."""

        first_result = self.profiler.stop()
        second_result = self.profiler.stop()

        self.assertIs(first_result, False)
        self.assertIs(second_result, False)
        self.assertFalse(self.profiler.is_running)

    def test_restart_after_stop(self):
        """Profiler should be restartable."""

        self.profiler.start()
        self.profiler.stop()

        result = self.profiler.start()

        self.assertIs(result, True)
        self.assertTrue(self.profiler.is_running)

    def test_multiple_start_stop_cycles(self):
        """Profiler should support multiple lifecycle cycles."""

        for _ in range(5):

            self.assertTrue(self.profiler.start())
            self.assertTrue(self.profiler.is_running)

            self.assertTrue(self.profiler.stop())
            self.assertFalse(self.profiler.is_running)

    def test_independent_profiler_instances(self):
        """Different profiler objects should maintain separate states."""

        profiler1 = Profiler()
        profiler2 = Profiler()

        profiler1.start()

        self.assertTrue(profiler1.is_running)
        self.assertFalse(profiler2.is_running)

    def test_is_running_is_read_only(self):
        """The public state property should not be directly assignable."""

        with self.assertRaises(AttributeError):
            self.profiler.is_running = True

    # ----------------------------------
    # Event Recording Tests
    # ----------------------------------

    def test_record_event_while_running(self):
        """Profiler should record events while running."""

        self.profiler.start()

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "download_task"
        )

        result = self.profiler.record_event(event)

        self.assertTrue(result)
        self.assertEqual(len(self.profiler.get_events()), 1)

    def test_record_event_while_stopped(self):
        """Profiler should not record events while stopped."""

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "download_task"
        )

        result = self.profiler.record_event(event)

        self.assertFalse(result)
        self.assertEqual(len(self.profiler.get_events()), 0)

    def test_events_are_preserved_after_stop(self):
        """Previously recorded events should remain after stopping."""

        self.profiler.start()

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "download_task"
        )

        self.profiler.record_event(event)
        self.profiler.stop()

        self.assertEqual(len(self.profiler.get_events()), 1)

    def test_clear_events(self):
        """Profiler should allow clearing recorded events."""

        self.profiler.start()

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "download_task"
        )

        self.profiler.record_event(event)
        self.profiler.clear_events()

        self.assertEqual(len(self.profiler.get_events()), 0)


if __name__ == "__main__":
    unittest.main()