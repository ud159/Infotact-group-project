import unittest
import threading

from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.thread_instrumentation import ThreadInstrumentor
from runtime_instrumentation.event import EventType


class TestThreadInstrumentor(unittest.TestCase):

    def setUp(self):
        self.profiler = Profiler()
        self.profiler.start()

        self.instrumentor = ThreadInstrumentor(self.profiler)

    def test_thread_completion(self):
        """Thread should record start and completion events."""

        result = []

        def task():
            result.append("completed")

        thread = self.instrumentor.create_thread(
            target=task,
            name="test_thread"
        )

        thread.start()
        thread.join()

        events = self.profiler.get_events()

        self.assertEqual(result, ["completed"])
        self.assertEqual(len(events), 2)

        self.assertEqual(
            events[0].event_type,
            EventType.THREAD_STARTED
        )

        self.assertEqual(
            events[1].event_type,
            EventType.THREAD_COMPLETED
        )

    def test_execution_id_shared(self):
        """Thread events should share the same execution ID."""

        def task():
            pass

        thread = self.instrumentor.create_thread(task)

        thread.start()
        thread.join()

        events = self.profiler.get_events()

        self.assertEqual(
            events[0].execution_id,
            events[1].execution_id
        )

    def test_thread_duration(self):
        """Completion event should contain execution duration."""

        def task():
            pass

        thread = self.instrumentor.create_thread(task)

        thread.start()
        thread.join()

        events = self.profiler.get_events()

        print("Number of events:", len(events))
        print("Events:", events)

        completion_event = events[1]

        self.assertIsNotNone(completion_event.duration_ns)

        self.assertGreaterEqual(
            completion_event.duration_ns,
            0
        )

    def test_thread_id(self):
        """Thread event should contain the worker thread ID."""

        worker_ids = []

        def task():
            worker_ids.append(threading.get_ident())

        thread = self.instrumentor.create_thread(task)

        thread.start()
        thread.join()

        events = self.profiler.get_events()

        self.assertEqual(
            events[0].thread_id,
            worker_ids[0]
        )

    def test_profiler_stopped(self):
        """Thread should execute without recording when profiler is stopped."""

        self.profiler.stop()

        result = []

        def task():
            result.append("executed")

        thread = self.instrumentor.create_thread(task)

        thread.start()
        thread.join()

        self.assertEqual(result, ["executed"])
        self.assertEqual(len(self.profiler.get_events()), 0)

    def test_invalid_target(self):
        """Invalid target should raise TypeError."""

        with self.assertRaises(TypeError):
            self.instrumentor.create_thread("invalid")


if __name__ == "__main__":
    unittest.main()