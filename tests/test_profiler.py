import unittest

from runtime_instrumentation.profiler import Profiler


class TestProfiler(unittest.TestCase):

    def setUp(self):#t executes automatically before every individual test method.
        self.profiler = Profiler()

    def test_initial_state(self):
        self.assertFalse(self.profiler.is_running)

    def test_start_profiler(self):
        result = self.profiler.start()

        self.assertTrue(result)
        self.assertTrue(self.profiler.is_running)

    def test_stop_profiler(self):
        self.profiler.start()

        result = self.profiler.stop()

        self.assertTrue(result)
        self.assertFalse(self.profiler.is_running)

    def test_start_already_running_profiler(self):
        self.profiler.start()

        result = self.profiler.start()

        self.assertFalse(result)
        self.assertTrue(self.profiler.is_running)

    def test_stop_already_stopped_profiler(self):
        result = self.profiler.stop()

        self.assertFalse(result)
        self.assertFalse(self.profiler.is_running)

    def test_restart_profiler(self):
        self.profiler.start()
        self.profiler.stop()

        result = self.profiler.start()

        self.assertTrue(result)
        self.assertTrue(self.profiler.is_running)


if __name__ == "__main__":
    unittest.main()