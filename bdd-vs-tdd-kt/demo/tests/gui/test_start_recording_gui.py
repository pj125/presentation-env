"""BDD at GUI level: the same scenarios, driven through the real Start button.

Needs Tkinter and a display; the tests are skipped otherwise.
"""

import re

import pytest
from pytest_bdd import given, scenarios, then, when

tk = pytest.importorskip("tkinter")
from recorder.gui import IDLE_TEXT, RecorderApp  # noqa: E402

scenarios("start_recording.feature")

ID_PATTERN = r"Recording ID: (REC-[0-9A-F]{12})"


def shown_id(gui):
    match = re.fullmatch(ID_PATTERN, gui.recording_id.get())
    return match and match.group(1)


@given("the application is running", target_fixture="gui")
def gui():
    try:
        root = tk.Tk()
    except tk.TclError:
        pytest.skip("no display available")
    root.withdraw()
    yield RecorderApp(root)
    root.destroy()


@given("no recording is currently active")
def no_active_recording(gui):
    assert gui.status.get() == IDLE_TEXT


@given("a recording is already active", target_fixture="first_id")
def recording_already_active(gui):
    gui.start_button.invoke()
    return shown_id(gui)


@when("the user presses Start once")
@when("the user presses Start again")
def press_start(gui):
    gui.start_button.invoke()


@then("a new recording should be initiated")
def recording_initiated(gui):
    assert gui.status.get() == "Recording..."


@then("a unique Recording ID should be generated")
def recording_id_generated(gui):
    assert shown_id(gui)


@then("the Recording ID should be associated with the recording")
def id_associated(gui):
    assert shown_id(gui) == gui.manager.active.recording_id


@then("the existing recording should continue")
def existing_continues(gui):
    assert gui.status.get() == "Recording..."


@then("the Recording ID should remain unchanged")
def id_unchanged(gui, first_id):
    assert shown_id(gui) == first_id


@then("no additional recording should be created")
def no_additional_recording(gui):
    assert gui.count.get() == "Recordings created: 1"
