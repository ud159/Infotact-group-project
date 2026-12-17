import uuid

from runtime_instrumentation.event import (
    EventType,
    ProfilerEvent
)


execution_id = uuid.uuid4().hex

events = [
    ProfilerEvent(
        EventType.TASK_CREATED,
        "download_task",
        execution_id=execution_id
    ),

    ProfilerEvent(
        EventType.TASK_STARTED,
        "download_task",
        execution_id=execution_id
    ),

    ProfilerEvent(
        EventType.TASK_COMPLETED,
        "download_task",
        execution_id=execution_id
    )
]


for event in events:

    print(event.to_dict())