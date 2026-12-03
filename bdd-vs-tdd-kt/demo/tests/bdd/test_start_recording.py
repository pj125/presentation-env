"""BDD at unit level: the scenarios run directly against RecordingManager."""

import re

from pytest_bdd import given, scenarios, then, when

from recorder import RecordingManager

scenarios("start_recording.feature")

ID_PATTERN = r"REC-[0-9A-F]{12}"


@given("the application is running", target_fixture="app")
def app():
    return RecordingManager()


@given("no recording is currently active")
def no_active_recording(app):
    assert app.active is None


@given("a recording is already active", target_fixture="first")
def recording_already_active(app):
    return app.press_start()


@when("the user presses Start once", target_fixture="recording")
@when("the user presses Start again", target_fixture="recording")
def press_start(app):
    return app.press_start()


@then("a new recording should be initiated")
def recording_initiated(app, recording):
    assert recording.is_running and app.active is recording


@then("a unique Recording ID should be generated")
def recording_id_generated(recording):
    assert re.fullmatch(ID_PATTERN, recording.recording_id)


@then("the Recording ID should be associated with the recording")
def id_associated(app, recording):
    assert app.recordings[recording.recording_id] is recording


@then("the existing recording should continue")
def existing_continues(app, first):
    assert first.is_running and app.active is first


@then("the Recording ID should remain unchanged")
def id_unchanged(first, recording):
    assert recording.recording_id == first.recording_id


@then("no additional recording should be created")
def no_additional_recording(app):
    assert len(app.recordings) == 1
