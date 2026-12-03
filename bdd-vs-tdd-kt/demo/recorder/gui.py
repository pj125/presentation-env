"""Minimal Tkinter recorder window: ``python -m recorder.gui``."""

import tkinter as tk

from .core import RecordingManager

IDLE_TEXT = "Idle - no recording active"


class RecorderApp:
    def __init__(self, root: tk.Tk, manager: RecordingManager | None = None):
        self.root = root
        self.manager = manager or RecordingManager()
        root.title("Recorder demo")
        root.geometry("420x190")
        root.configure(padx=24, pady=20)

        self.status = tk.StringVar(value=IDLE_TEXT)
        self.recording_id = tk.StringVar(value="Recording ID: -")
        self.count = tk.StringVar(value="Recordings created: 0")

        tk.Label(root, textvariable=self.status, font=("Arial", 13, "bold")).pack(anchor="w")
        tk.Label(root, textvariable=self.recording_id, font=("Consolas", 12)).pack(anchor="w", pady=4)
        tk.Label(root, textvariable=self.count, font=("Arial", 11)).pack(anchor="w")

        buttons = tk.Frame(root)
        buttons.pack(anchor="w", pady=14)
        self.start_button = tk.Button(buttons, text="Start", width=10, command=self.on_start)
        self.start_button.pack(side="left", padx=(0, 8))
        self.stop_button = tk.Button(buttons, text="Stop", width=10, command=self.on_stop)
        self.stop_button.pack(side="left")

    def on_start(self) -> None:
        recording = self.manager.press_start()
        self.status.set("Recording...")
        self.recording_id.set(f"Recording ID: {recording.recording_id}")
        self._refresh_count()

    def on_stop(self) -> None:
        self.manager.press_stop()
        self.status.set(IDLE_TEXT)
        self.recording_id.set("Recording ID: -")

    def _refresh_count(self) -> None:
        self.count.set(f"Recordings created: {len(self.manager.recordings)}")


def main() -> None:
    root = tk.Tk()
    RecorderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
