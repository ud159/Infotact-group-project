import unittest
import threading

from runtime_instrumentation.collector import EventCollector
from runtime_instrumentation.event import (
    EventType,
    ProfilerEvent
)


class TestEventCollector(unittest.TestCase):

    def setUp(self):
        self.collector = EventCollector()

    def create_event(self, name):
        return ProfilerEvent(
            event_type=EventType.TASK_STARTED,
            name=name
        )

    def test_record_event(self):
        event = self.create_event("task1")

        self.collector.record_event(event)

        self.assertEqual(self.collector.event_count, 1)

    def test_get_events(self):
        event = self.create_event("task1")

        self.collector.record_event(event)

        events = self.collector.get_events()

        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].name, "task1")

    def test_clear_events(self):
        self.collector.record_event(
            self.create_event("task1")
        )

        self.collector.clear_events()

        self.assertEqual(self.collector.event_count, 0)

    def test_invalid_event(self):
        with self.assertRaises(TypeError):
            self.collector.record_event("invalid")

    def test_returned_events_are_copy(self):
        self.collector.record_event(
            self.create_event("task1")
        )

        events = self.collector.get_events()

        events.clear()

        self.assertEqual(self.collector.event_count, 1)

    def test_concurrent_event_collection(self):

        number_of_threads = 10
        events_per_thread = 100

        def worker(thread_number):

            for i in range(events_per_thread):

                event = self.create_event(
                    f"thread_{thread_number}_event_{i}"
                )

                self.collector.record_event(event)

        threads = []

        for i in range(number_of_threads):

            thread = threading.Thread(
                target=worker,
                args=(i,)
            )

            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        self.assertEqual(
            self.collector.event_count,
            number_of_threads * events_per_thread
        )


if __name__ == "__main__":
    unittest.main()