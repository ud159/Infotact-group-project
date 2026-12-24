import unittest

from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.event import EventType
from runtime_instrumentation.metrics import PerformanceMetrics


class TestPerformanceMetrics(unittest.TestCase):

    def setUp(self):
        self.profiler = Profiler()
        self.profiler.start()

        self.metrics = PerformanceMetrics()

    def test_successful_execution(self):

        with self.profiler.track("task1"):
            sum(range(1000))

        report = self.metrics.calculate(
            self.profiler.get_events()
        )

        self.assertEqual(report["total_executions"], 1)

        self.assertEqual(
            report["successful_executions"], 1
        )

        self.assertEqual(report["failed_executions"], 0)

    def test_failed_execution(self):

        try:
            with self.profiler.track("task2"):
                raise ValueError("Test error")

        except ValueError:
            pass

        report = self.metrics.calculate(
            self.profiler.get_events()
        )

        self.assertEqual(report["failed_executions"], 1)

    def test_execution_duration(self):

        with self.profiler.track("task3"):
            sum(range(10000))

        report = self.metrics.calculate(
            self.profiler.get_events()
        )

        self.assertGreaterEqual(
            report["average_duration_ns"], 0
        )

    def test_empty_events(self):

        report = self.metrics.calculate([])

        self.assertEqual(report["total_executions"], 0)

        self.assertEqual(
            report["average_duration_ns"], 0
        )

    def test_multiple_executions(self):

        with self.profiler.track("task1"):
            pass

        with self.profiler.track("task2"):
            pass

        report = self.metrics.calculate(
            self.profiler.get_events()
        )

        self.assertEqual(report["total_executions"], 2)


if __name__ == "__main__":
    unittest.main()