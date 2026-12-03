"""Console fallback when no GUI is available: ``python -m recorder.simulate``."""

from .core import RecordingManager


def show(manager: RecordingManager) -> None:
    if manager.active is None:
        print("  state: idle - no recording active")
    else:
        print(f"  state: recording - ID {manager.active.recording_id}")
    print(f"  recordings created: {len(manager.recordings)}")


def main() -> None:
    manager = RecordingManager()
    print("Recorder simulation  [s] Start  [x] Stop  [q] Quit")
    show(manager)
    while (key := input("> ").strip().lower()) != "q":
        if key == "s":
            manager.press_start()
        elif key == "x":
            manager.press_stop()
        show(manager)


if __name__ == "__main__":
    main()
