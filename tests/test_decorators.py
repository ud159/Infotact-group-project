import unittest

from runtime_instrumentation.profiler import Profiler
from runtime_instrumentation.instrumentation import FunctionInstrumentor
from runtime_instrumentation.event import EventType


class TestInstrumentationDecorator(unittest.TestCase):

    def setUp(self):
        self.profiler = Profiler()
        self.instrumentor = FunctionInstrumentor(self.profiler)
#def sample_function():
    #return "success"

#sample_function = self.instrumentor.instrument(sample_function)  which is equal
    def test_decorator_successful_function(self):
        """Decorator should record successful function execution."""

        self.profiler.start()

        @self.instrumentor.instrument
        def sample_function():
            return "success"

        result = sample_function()

        self.assertEqual(result, "success")

        events = self.profiler.get_events()

        self.assertEqual(len(events), 2)
        self.assertEqual(events[0].event_type, EventType.TASK_STARTED)
        self.assertEqual(events[1].event_type, EventType.TASK_COMPLETED)

    def test_decorator_failed_function(self):
        """Decorator should record failed function execution."""

        self.profiler.start()

        @self.instrumentor.instrument
        def failing_function():
            raise ValueError("Something went wrong")

        with self.assertRaises(ValueError):
            failing_function()

        events = self.profiler.get_events()

        self.assertEqual(len(events), 2)
        self.assertEqual(events[0].event_type, EventType.TASK_STARTED)
        self.assertEqual(events[1].event_type, EventType.TASK_FAILED)

    def test_decorator_with_arguments(self):
        """Decorator should support positional arguments."""

        self.profiler.start()

        @self.instrumentor.instrument
        def add(a, b):
            return a + b

        result = add(10, 20)

        self.assertEqual(result, 30)
        self.assertEqual(len(self.profiler.get_events()), 2)

    def test_decorator_with_keyword_arguments(self):
        """Decorator should support keyword arguments."""

        self.profiler.start()

        @self.instrumentor.instrument
        def greet(name, message="Hello"):
            return f"{message} {name}"

        result = greet(name="Uday", message="Welcome")

        self.assertEqual(result, "Welcome Uday")
        self.assertEqual(len(self.profiler.get_events()), 2)

    def test_decorator_preserves_metadata(self):
        """Decorator should preserve function metadata."""

        @self.instrumentor.instrument
        def sample_function():
            """Sample documentation."""
            pass

        self.assertEqual(sample_function.__name__, "sample_function")
        self.assertEqual(
            sample_function.__doc__,
            "Sample documentation."
        )

    def test_decorator_when_profiler_stopped(self):
        """Function should execute without recording events."""

        @self.instrumentor.instrument
        def sample_function():
            return 100

        result = sample_function()

        self.assertEqual(result, 100)
        self.assertEqual(len(self.profiler.get_events()), 0)

    def test_multiple_decorated_functions(self):
        """Multiple functions should be instrumented independently."""

        self.profiler.start()

        @self.instrumentor.instrument
        def task_one():
            return 1

        @self.instrumentor.instrument
        def task_two():
            return 2

        self.assertEqual(task_one(), 1)
        self.assertEqual(task_two(), 2)

        events = self.profiler.get_events()

        self.assertEqual(len(events), 4)

        self.assertEqual(events[0].name, "task_one")
        self.assertEqual(events[2].name, "task_two")


if __name__ == "__main__":
    unittest.main()