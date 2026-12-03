"""Recording logic behind the Start button (no GUI code in here)."""

import uuid
from dataclasses import dataclass


def new_recording_id() -> str:
    """Return a new Recording ID such as ``REC-3F9A1C02B7DE``."""
    return f"REC-{uuid.uuid4().hex[:12].upper()}"


@dataclass
class Recording:
    recording_id: str
    is_running: bool = True


class RecordingManager:
    def __init__(self, id_factory=new_recording_id):
        self._new_id = id_factory
        self.recordings: dict[str, Recording] = {}
        self.active: Recording | None = None

    def press_start(self) -> Recording:
        # Start is idempotent: while a recording is active, keep it.
        if self.active is None:
            recording = Recording(self._new_id())
            self.recordings[recording.recording_id] = recording
            self.active = recording
        return self.active

    def press_stop(self) -> None:
        if self.active is not None:
            self.active.is_running = False
            self.active = None
