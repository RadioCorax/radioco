import logging
import time
from dataclasses import dataclass

logger = logging.getLogger(__name__)


class ScheduleTracerError(Exception): ...


@dataclass
class SlowScheduleTracer:
    def __init__(self, schedule):
        self._start_time = None
        self._schedule = schedule

    def start(self):
        if self._start_time is not None:
            raise ScheduleTracerError("ScheduleTracer already running")

        self._start_time = time.perf_counter()

    def stop(self):
        if self._start_time is None:
            raise ScheduleTracerError("ScheduleTracer not running")

        elapsed_time = time.perf_counter() - self._start_time
        self.start_time = None

        if elapsed_time > 0.5:
            logger.warning(
                f"Slow schedule detected: slot {self._schedule.slot} / schedule {self._schedule}"
            )

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *exc_info):
        self.stop()
