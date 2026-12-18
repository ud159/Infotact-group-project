from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.event import EventType, ProfilerEvent


profiler = Profiler()

# Event while stopped
event1 = ProfilerEvent(
    EventType.TASK_CREATED,
    "task_1"
)

print("Recorded:", profiler.record_event(event1))

# Start profiling
profiler.start()

# Event while running
event2 = ProfilerEvent(
    EventType.TASK_STARTED,
    "task_1"
)

print("Recorded:", profiler.record_event(event2))

# Stop profiling
profiler.stop()

print("Total events:", len(profiler.get_events()))