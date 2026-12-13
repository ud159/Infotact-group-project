
import unittest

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

        self.assertEqual(event.name, "background_task")

    def test_event_to_dict(self):
        event = ProfilerEvent(
            event_type=EventType.THREAD_STARTED,
            name="worker"
        )

        result = event.to_dict()

        self.assertEqual(
            result,
            {
                "event_type": "THREAD_STARTED",
                "name": "worker"
            }
        )

    def test_empty_name_raises_error(self):
        with self.assertRaises(ValueError):
            ProfilerEvent(
                event_type=EventType.TASK_STARTED,
                name=""
            )

    def test_invalid_event_type_raises_error(self):
        with self.assertRaises(TypeError):
            ProfilerEvent(
                event_type="TASK_STARTED",
                name="worker"
            )

    
def test_whitespace_name_raises_error(self):
    with self.assertRaises(ValueError):
        ProfilerEvent(
            event_type=EventType.TASK_STARTED,
            name="   "
        )

if __name__ == "__main__":
    unittest.main()
