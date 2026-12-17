import unittest
import uuid
import time

from dataclasses import FrozenInstanceError

from runtime_instrumentation.event import (
    EventType,
    ProfilerEvent
)


class TestProfilerEvent(unittest.TestCase):

    def test_event_creation(self):

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "download_task"
        )

        self.assertEqual(
            event.event_type,
            EventType.TASK_STARTED
        )

        self.assertEqual(
            event.name,
            "download_task"
        )

    def test_unique_event_ids(self):

        event1 = ProfilerEvent(
            EventType.TASK_STARTED,
            "task1"
        )

        event2 = ProfilerEvent(
            EventType.TASK_STARTED,
            "task2"
        )

        self.assertNotEqual(
            event1.event_id,
            event2.event_id
        )

    def test_execution_id_can_be_shared(self):

        execution_id = uuid.uuid4().hex

        event1 = ProfilerEvent(
            EventType.TASK_CREATED,
            "task1",
            execution_id=execution_id
        )

        event2 = ProfilerEvent(
            EventType.TASK_STARTED,
            "task1",
            execution_id=execution_id
        )

        self.assertEqual(
            event1.execution_id,
            event2.execution_id
        )

    def test_timestamp_generation(self):

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "task1"
        )

        self.assertGreater(event.timestamp_ns, 0)
        self.assertGreater(event.wall_time_ns, 0)

    def test_thread_id_generation(self):

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "task1"
        )

        self.assertEqual(
            event.thread_id,
            __import__("threading").get_ident()
        )

    def test_to_dict(self):

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "task1"
        )

        result = event.to_dict()

        self.assertEqual(
            result["event_type"],
            "TASK_STARTED"
        )

        self.assertEqual(
            result["name"],
            "task1"
        )

        self.assertEqual(
            result["event_id"],
            event.event_id
        )

        self.assertEqual(
            result["execution_id"],
            event.execution_id
        )

        self.assertEqual(
            result["timestamp_ns"],
            event.timestamp_ns
        )

    def test_empty_name(self):

        with self.assertRaises(ValueError):
            ProfilerEvent(
                EventType.TASK_STARTED,
                ""
            )

    def test_invalid_event_type(self):

        with self.assertRaises(TypeError):
            ProfilerEvent(
                "TASK_STARTED",
                "task1"
            )

    def test_event_immutability(self):

        event = ProfilerEvent(
            EventType.TASK_STARTED,
            "task1"
        )

        with self.assertRaises(FrozenInstanceError):
            event.name = "changed"

    def test_timestamps_are_monotonic_for_sequential_events(self):

        event1 = ProfilerEvent(
            EventType.TASK_STARTED,
            "task1"
        )

        time.sleep(0.001)

        event2 = ProfilerEvent(
            EventType.TASK_COMPLETED,
            "task1"
        )

        self.assertGreaterEqual(
            event2.timestamp_ns,
            event1.timestamp_ns
        )


if __name__ == "__main__":
    unittest.main()