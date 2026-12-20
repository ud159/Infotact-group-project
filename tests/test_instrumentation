import unittest



from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.instrumentation import FunctionInstrumentor
from runtime_instrumentation.event import EventType



class TestFunctionInstrumentor(unittest.TestCase):

    def setUp(self):
        self.profiler = Profiler()
        self.instrumentor = FunctionInstrumentor(self.profiler)

def test_instrument_successful_function(self):
    """Successful function should generate start and completion events."""

    self.profiler.start()

    def sample_function():
        return "success"

    instrumented = self.instrumentor.instrument(sample_function)

    result = instrumented()

    self.assertEqual(result, "success")

    events = self.profiler.get_events()

    self.assertEqual(len(events), 2)
    self.assertEqual(
        events[0].event_type,
        EventType.TASK_STARTED
    )
    self.assertEqual(
        events[1].event_type,
        EventType.TASK_COMPLETED
    )

def test_instrument_failed_function(self):
    """Failed function should generate start and failure events."""

    self.profiler.start()

    def failing_function():
        raise ValueError("Something went wrong")

    instrumented = self.instrumentor.instrument(failing_function)

    with self.assertRaises(ValueError):
        instrumented()

    events = self.profiler.get_events()

    self.assertEqual(len(events), 2)
    self.assertEqual(
        events[0].event_type,
        EventType.TASK_STARTED
    )
    self.assertEqual(
        events[1].event_type,
        EventType.TASK_FAILED
    )

def test_instrument_when_profiler_stopped(self):
    """Function should execute without recording events when stopped."""

    def sample_function():
        return 100

    instrumented = self.instrumentor.instrument(sample_function)

    result = instrumented()

    self.assertEqual(result, 100)
    self.assertEqual(len(self.profiler.get_events()), 0)

def test_function_arguments(self):
    """Instrumented function should support arguments and keyword arguments."""

    self.profiler.start()

    def add(a, b):
        return a + b

    instrumented = self.instrumentor.instrument(add)

    result = instrumented(10, 20)

    self.assertEqual(result, 30)
    self.assertEqual(len(self.profiler.get_events()), 2)

def test_function_metadata_preserved(self):
    """Original function metadata should be preserved."""

    def sample_function():
        """Sample function documentation."""
        pass

    instrumented = self.instrumentor.instrument(sample_function)

    self.assertEqual(instrumented.__name__, "sample_function")
    self.assertEqual(
        instrumented.__doc__,
        "Sample function documentation."
    )

def test_invalid_function(self):
    """Non-callable objects should be rejected."""

    with self.assertRaises(TypeError):
        self.instrumentor.instrument(123)


if __name__ == "**main**":\
unittest.main()