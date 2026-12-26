import unittest
import json
import os
import tempfile

from runtime_instrumentation.exporter import EventExporter
from runtime_instrumentation.event import ProfilerEvent, EventType


class TestEventExporter(unittest.TestCase):

    def setUp(self):
        self.exporter = EventExporter()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = os.path.join(
            self.temp_dir.name,
            "events.json"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_export_events_to_json(self):
        event = ProfilerEvent(
            event_type=EventType.TASK_STARTED,
            name="test_task"
        )

        self.exporter.export_to_json(
            [event],
            self.file_path
        )

        self.assertTrue(os.path.exists(self.file_path))

    def test_json_contains_event_data(self):
        event = ProfilerEvent(
            event_type=EventType.TASK_COMPLETED,
            name="task1",
            duration_ns=1000
        )

        self.exporter.export_to_json(
            [event],
            self.file_path
        )

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["name"], "task1")
        self.assertEqual(data[0]["event_type"], "TASK_COMPLETED")
        self.assertEqual(data[0]["duration_ns"], 1000)

    def test_export_empty_events(self):
        self.exporter.export_to_json(
            [],
            self.file_path
        )

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.assertEqual(data, [])

    def test_import_json(self):
        event = ProfilerEvent(
            event_type=EventType.TASK_STARTED,
            name="task1"
        )

        self.exporter.export_to_json(
            [event],
            self.file_path
        )

        imported_data = self.exporter.import_from_json(
            self.file_path
        )

        self.assertEqual(len(imported_data), 1)
        self.assertEqual(imported_data[0]["name"], "task1")

    def test_invalid_event_type(self):
        with self.assertRaises(TypeError):
            self.exporter.export_to_json(
                ["invalid event"],
                self.file_path
            )


if __name__ == "__main__":
    unittest.main()