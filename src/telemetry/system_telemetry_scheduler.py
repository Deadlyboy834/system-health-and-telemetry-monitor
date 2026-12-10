from threading import Event, Thread

from src.config import CONFIG_DICT
from src.telemetry.system_telemetry_manager import TelemetryManager

class TelemetryScheduler:
    def __init__(self, telemetry_manager: TelemetryManager):
        self.telemetry_manager = telemetry_manager

        # shut down signal
        self.stop_event: Event = Event()
        self.thread: Thread | None = None

    def start(self):
        if self.thread is not None and self.thread.is_alive():
            # stop multiple scheduling threads from appearing
            return

        self.stop_event.clear()

        self.thread = Thread(
            target=self._periodic_updates,
            daemon=True
        )

        assert self.thread is not None
        self.thread.start()

    # periodic updates
    def _periodic_updates(self):
        while not self.stop_event.is_set():
            self.telemetry_manager.update_telemetry()
            self.stop_event.wait(CONFIG_DICT["telemetry"]["update_frequency"])

    def stop(self):
        self.stop_event.set()
        print("Scheduler is stopped")

        if self.thread is not None:
            self.thread.join()