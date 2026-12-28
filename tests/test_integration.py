import unittest
import tempfile
import os

from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.instrumentation import FunctionInstrumentor
from runtime_instrumentation.thread_instrumentation import ThreadInstrumentor
from runtime_instrumentation.metrics import PerformanceMetrics
from runtime_instrumentation.exporter import EventExporter
from runtime_instrumentation.event import EventType


# Sample function used in integration testing
def calculate_total(number):
    return sum(range(number))


class TestTachyonPulseIntegration(unittest.TestCase):

    def setUp(self):
        """Initialize all components before every test."""

        self.profiler = Profiler()
        self.profiler.start()

        self.function_instrumentor = FunctionInstrumentor(
            self.profiler
        )

        self.thread_instrumentor = ThreadInstrumentor(
            self.profiler
        )

        self.metrics = PerformanceMetrics()
        self.exporter = EventExporter()

        self.temp_dir = tempfile.TemporaryDirectory()

        self.file_path = os.path.join(
            self.temp_dir.name,
            "integration_events.json"
        )

    def tearDown(self):
        """Clean up temporary files after every test."""

        self.profiler.stop()
        self.temp_dir.cleanup()

    def test_function_instrumentation_integration(self):
        """Test function instrumentation with profiler and collector."""

        instrumented_function = self.function_instrumentor.instrument(
            calculate_total
        )

        result = instrumented_function(1000)

        events = self.profiler.get_events()

        self.assertEqual(result, sum(range(1000)))

        event_types = [event.event_type for event in events]

        self.assertIn(EventType.TASK_STARTED, event_types)
        self.assertIn(EventType.TASK_COMPLETED, event_types)

    def test_context_manager_integration(self):
        """Test context manager with profiler and collector."""

        with self.profiler.track("database_operation"):
            result = sum(range(1000))

        events = self.profiler.get_events()

        self.assertEqual(result, sum(range(1000)))

        event_types = [event.event_type for event in events]

        self.assertIn(EventType.TASK_STARTED, event_types)
        self.assertIn(EventType.TASK_COMPLETED, event_types)

    def test_thread_instrumentation_integration(self):
        """Test thread instrumentation with profiler."""

        thread = self.thread_instrumentor.create_thread(
            target=calculate_total,
            args=(1000,),
            name="calculation_thread"
        )

        thread.start()
        thread.join()

        events = self.profiler.get_events()

        event_types = [event.event_type for event in events]

        self.assertIn(EventType.THREAD_STARTED, event_types)
        self.assertIn(EventType.THREAD_COMPLETED, event_types)

    def test_performance_metrics_integration(self):
        """Test metrics calculation using collected events."""

        with self.profiler.track("task1"):
            sum(range(1000))

        with self.profiler.track("task2"):
            sum(range(2000))

        events = self.profiler.get_events()

        report = self.metrics.calculate(events)

        self.assertEqual(report["total_executions"], 2)
        self.assertEqual(report["successful_executions"], 2)
        self.assertEqual(report["failed_executions"], 0)

    def test_json_export_integration(self):
        """Test exporting actual profiler events into JSON."""

        with self.profiler.track("export_task"):
            sum(range(1000))

        events = self.profiler.get_events()

        self.exporter.export_to_json(
            events,
            self.file_path
        )

        self.assertTrue(os.path.exists(self.file_path))

        imported_data = self.exporter.import_from_json(
            self.file_path
        )

        self.assertEqual(len(imported_data), len(events))
        self.assertEqual(
            imported_data[0]["name"],
            events[0].name
        )

    def test_complete_system_integration(self):
        """Test the complete TachyonPulse workflow."""

        # 1. Instrument a normal function
        instrumented_function = self.function_instrumentor.instrument(
            calculate_total
        )

        instrumented_function(1000)

        # 2. Track a specific code block
        with self.profiler.track("context_task"):
            sum(range(2000))

        # 3. Track thread execution
        thread = self.thread_instrumentor.create_thread(
            target=calculate_total,
            args=(3000,),
            name="worker_thread"
        )

        thread.start()
        thread.join()

        # 4. Collect all events
        events = self.profiler.get_events()

        self.assertGreaterEqual(len(events), 6)

        # 5. Calculate performance metrics
        report = self.metrics.calculate(events)

        self.assertGreaterEqual(
            report["total_executions"],
            3
        )

        # 6. Export events to JSON
        self.exporter.export_to_json(
            events,
            self.file_path
        )

        # 7. Import exported events
        imported_events = self.exporter.import_from_json(
            self.file_path
        )

        self.assertEqual(
            len(imported_events),
            len(events)
        )

        print("\n===== TACHYONPULSE INTEGRATION REPORT =====")

        print("Total events:", len(events))
        print("Total executions:", report["total_executions"])
        print("Successful executions:", report["successful_executions"])
        print("Failed executions:", report["failed_executions"])
        print("Average duration:", report["average_duration_ns"])

        print("JSON export: Successful")
        print("JSON import: Successful")

        print("==========================================")

    def test_failed_function_integration(self):
        """Verify failed function execution is recorded."""

        def failing_function():
            raise ValueError("Intentional test failure")

        instrumented_function = self.function_instrumentor.instrument(
            failing_function
        )

        with self.assertRaises(ValueError):
            instrumented_function()

        events = self.profiler.get_events()

        event_types = [event.event_type for event in events]

        self.assertIn(EventType.TASK_STARTED, event_types)
        self.assertIn(EventType.TASK_FAILED, event_types)


if __name__ == "__main__":
    unittest.main()