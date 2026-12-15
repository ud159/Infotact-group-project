class Profiler:
    """
    Controls the lifecycle of runtime instrumentation.
    """

    def __init__(self):
        self._is_running = False

    @property
    def is_running(self) -> bool:
        """
        Check whether the profiler is currently running.
        """
        return self._is_running

    def start(self) -> bool:
        """
        Start the profiler.

        Returns:
            True if profiler started successfully.
            False if profiler was already running.
        """

        if self._is_running:
            return False

        self._is_running = True
        return True

    def stop(self) -> bool:
        """
        Stop the profiler.

        Returns:
            True if profiler stopped successfully.
            False if profiler was already stopped.
        """

        if not self._is_running:
            return False

        self._is_running = False
        return True