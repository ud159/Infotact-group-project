from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.exporter import EventExporter

profiler = Profiler()
profiler.start()

with profiler.track("task1"):
    sum(range(100000))

with profiler.track("task2"):
    sum(range(500000))

with profiler.track("task3"):
    sum(range(1000000))

events = profiler.get_events()

exporter = EventExporter()

exporter.export_to_json(
    events,
    "output/events.json"
)

print("Events exported successfully!")

print(f"Total events exported: {len(events)}")
print("File location: output/events.json")