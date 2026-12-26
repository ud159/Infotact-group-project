import json
from pathlib import Path

from runtime_instrumentation.event import ProfilerEvent


class EventExporter:
    """Exports profiler events into JSON files."""

    def export_to_json(self, events: list[ProfilerEvent], file_path: str) -> None:

        if not isinstance(events, list):
            raise TypeError("events must be a list")

        if not isinstance(file_path, str) or not file_path.strip():
            raise ValueError("file_path must be a non-empty string")

        for event in events:
            if not isinstance(event, ProfilerEvent):
                raise TypeError("All items must be ProfilerEvent instances")

        data = [event.to_dict() for event in events]

        path = Path(file_path)

        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def import_from_json(self, file_path: str) -> list[dict]:
        """Read previously exported JSON events."""

        if not isinstance(file_path, str) or not file_path.strip():
            raise ValueError("file_path must be a non-empty string")

        path = Path(file_path)

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("JSON data must contain a list of events")

        return data