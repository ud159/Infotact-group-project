# TachyonPulse – Runtime Instrumentation and Performance Monitoring

## Overview

TachyonPulse is a Python-based runtime instrumentation and performance monitoring system designed to observe application execution, collect structured runtime events, measure execution performance and export monitoring data.

The system provides function-level, context-manager-based and thread-level instrumentation with centralized event collection.

## Key Features

- **Runtime Event Tracking:** Captures task and thread lifecycle events.
- **Function Instrumentation:** Tracks function execution using decorators and wrappers.
- **Context Manager Instrumentation:** Monitors specific blocks of code.
- **Thread Instrumentation:** Observes thread execution and lifecycle events.
- **Thread-Safe Event Collection:** Uses synchronization mechanisms to protect shared event storage.
- **Performance Metrics:** Calculates execution counts and duration statistics.
- **JSON Export and Import:** Saves collected runtime events for later inspection.
- **Exception Tracking:** Records failed executions.

## Project Architecture

The system consists of the following components:

| Module | Responsibility |
|---|---|
| event.py | Defines structured runtime events |
| collector.py | Collects and stores profiler events |
| profiler.py | Controls instrumentation lifecycle |
| instrumentation.py | Instruments function execution |
| context_manager.py | Tracks code blocks |
| thread_instrumentation.py | Tracks thread execution |
| metrics.py | Calculates performance statistics |
| exporter.py | Exports and imports JSON event data |

## Technology Stack

- Python
- Object-Oriented Programming
- Python Decorators
- Context Managers
- Multithreading
- Thread Synchronization
- JSON
- Unit Testing using unittest

## Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate into the project:

```bash
cd TachyonPulse
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

No external dependencies are required for the core implementation if it uses only the Python standard library.

## Basic Usage

```python
from runtime_instrumentation.profiler import Profiler

profiler = Profiler()

profiler.start()

with profiler.track("sample_task"):
    result = sum(range(100000))

profiler.stop()

events = profiler.get_events()

for event in events:
    print(event.to_dict())
```

## Performance Metrics

Performance statistics can be calculated using:

```python
report = profiler.get_performance_metrics()

print(report)
```

The report includes:

- Total executions
- Successful executions
- Failed executions
- Average duration
- Minimum duration
- Maximum duration
- Total duration

## JSON Export

```python
from runtime_instrumentation.exporter import EventExporter

exporter = EventExporter()

exporter.export_to_json(
    profiler.get_events(),
    "output/events.json"
)
```

To import the exported data:

```python
data = exporter.import_from_json(
    "output/events.json"
)

print(data)
```

## Testing

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

The tests cover:

- Event creation and validation
- Event collection
- Profiler functionality
- Function instrumentation
- Context manager instrumentation
- Thread instrumentation
- Performance metrics
- JSON export and import
- Integration between components

## Project Objective

The primary objective of TachyonPulse is to make Python application execution observable by converting runtime activities into structured events that can be collected, analysed and persisted.

## Future Enhancements

- Interactive monitoring dashboard.
- Real-time execution visualization.
- Advanced performance analysis.
- Historical execution comparisons.
- Additional monitoring and reporting capabilities.