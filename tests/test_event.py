
import unittest

from dataclasses import FrozenInstanceError

from runtime_instrumentation.event import (
    EventType,
    ProfilerEvent
)


class TestProfilerEvent(unittest.TestCase):

    def test_create_task_event(self):
        event = ProfilerEvent(
            event_type=EventType.TASK_STARTED,
            name="background_task"
        )

        self.assertEqual(
            event.event_type,
            EventType.TASK_STARTED
        )

        self.assertEqual(
            event.name,
            "background_task"
        )

    def test_create_thread_event(self):
        event = ProfilerEvent(
            event_type=EventType.THREAD_STARTED,
            name="worker"
        )

        self.assertEqual(
            event.event_type,
            EventType.THREAD_STARTED
        )

    def test_event_to_dict(self):
        event = ProfilerEvent(
            event_type=EventType.TASK_COMPLETED,
            name="database_task"
        )

        result = event.to_dict()

        self.assertEqual(
            result,
            {
                "event_type": "TASK_COMPLETED",
                "name": "database_task"
            }
        )

    def test_empty_name_raises_error(self):
        with self.assertRaises(ValueError):
            ProfilerEvent(
                event_type=EventType.TASK_STARTED,
                name=""
            )

    def test_whitespace_name_raises_error(self):
        with self.assertRaises(ValueError):
            ProfilerEvent(
                event_type=EventType.TASK_STARTED,
                name="   "
            )

    def test_invalid_event_type_raises_error(self):
        with self.assertRaises(TypeError):
            ProfilerEvent(
                event_type="TASK_STARTED",
                name="worker"
            )

    def test_event_is_immutable(self):
        event = ProfilerEvent(
            event_type=EventType.TASK_STARTED,
            name="worker"
        )

        with self.assertRaises(FrozenInstanceError):
            event.name = "modified_worker"


if __name__ == "__main__":
    unittest.main()
