import unittest

from runtime_instrumentation.collector import EventCollector
from runtime_instrumentation.event import EventType, ProfilerEvent


class TestEventCollector(unittest.TestCase):

    def setUp(self):
        self.collector = EventCollector()

    def test_initial_event_count(self):
        self.assertEqual(self.collector.event_count, 0)

    def test_record_event(self):
        event = ProfilerEvent(EventType.TASK_STARTED, "task1")

        self.collector.record_event(event)

        self.assertEqual(self.collector.event_count, 1)

    def test_record_multiple_events(self):
        events = [
            ProfilerEvent(EventType.TASK_STARTED, "task1"),
            ProfilerEvent(EventType.TASK_COMPLETED, "task2"),
            ProfilerEvent(EventType.TASK_FAILED, "task3")
        ]

        for event in events:
            self.collector.record_event(event)

        self.assertEqual(self.collector.event_count, 3)

    def test_get_events(self):
        event = ProfilerEvent(EventType.TASK_STARTED, "task1")

        self.collector.record_event(event)

        self.assertEqual(self.collector.get_events(), [event])

    def test_filter_by_event_type(self):
        event1 = ProfilerEvent(EventType.TASK_STARTED, "task1")
        event2 = ProfilerEvent(EventType.TASK_FAILED, "task2")

        self.collector.record_event(event1)
        self.collector.record_event(event2)

        result = self.collector.get_events(
            event_type=EventType.TASK_FAILED
        )

        self.assertEqual(result, [event2])

    def test_filter_by_name(self):
        event1 = ProfilerEvent(EventType.TASK_STARTED, "download")
        event2 = ProfilerEvent(EventType.TASK_COMPLETED, "upload")

        self.collector.record_event(event1)
        self.collector.record_event(event2)

        result = self.collector.get_events(name="download")

        self.assertEqual(result, [event1])

    def test_filter_by_execution_id(self):
        event1 = ProfilerEvent(EventType.TASK_STARTED, "task1")
        event2 = ProfilerEvent(
            EventType.TASK_COMPLETED,
            "task2",
            execution_id=event1.execution_id
        )

        event3 = ProfilerEvent(EventType.TASK_STARTED, "task3")

        self.collector.record_event(event1)
        self.collector.record_event(event2)
        self.collector.record_event(event3)

        result = self.collector.get_events(
            execution_id=event1.execution_id
        )

        self.assertEqual(result, [event1, event2])

    def test_multiple_filters(self):
        event1 = ProfilerEvent(EventType.TASK_STARTED, "download")
        event2 = ProfilerEvent(EventType.TASK_FAILED, "download")
        event3 = ProfilerEvent(EventType.TASK_STARTED, "upload")

        self.collector.record_event(event1)
        self.collector.record_event(event2)
        self.collector.record_event(event3)

        result = self.collector.get_events(
            event_type=EventType.TASK_STARTED,
            name="download"
        )

        self.assertEqual(result, [event1])

    def test_get_latest_events(self):
        events = [
            ProfilerEvent(EventType.TASK_STARTED, "task1"),
            ProfilerEvent(EventType.TASK_STARTED, "task2"),
            ProfilerEvent(EventType.TASK_STARTED, "task3")
        ]

        for event in events:
            self.collector.record_event(event)

        result = self.collector.get_latest_events(2)

        self.assertEqual(result, events[-2:])

    def test_get_latest_events_zero(self):
        self.collector.record_event(
            ProfilerEvent(EventType.TASK_STARTED, "task1")
        )

        self.assertEqual(self.collector.get_latest_events(0), [])

    def test_get_latest_events_negative(self):
        with self.assertRaises(ValueError):
            self.collector.get_latest_events(-1)

    def test_invalid_event(self):
        with self.assertRaises(TypeError):
            self.collector.record_event("invalid")

    def test_clear_events(self):
        self.collector.record_event(
            ProfilerEvent(EventType.TASK_STARTED, "task1")
        )

        self.collector.clear_events()

        self.assertEqual(self.collector.event_count, 0)
        self.assertEqual(self.collector.get_events(), [])

    def test_get_events_returns_copy(self):
        event = ProfilerEvent(EventType.TASK_STARTED, "task1")

        self.collector.record_event(event)

        events = self.collector.get_events()
        events.clear()

        self.assertEqual(self.collector.event_count, 1)


if __name__ == "__main__":
    unittest.main()