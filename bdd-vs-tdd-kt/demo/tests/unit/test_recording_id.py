"""TDD: these tests were written first (Red), then new_recording_id() (Green)."""

import re

from recorder import new_recording_id


def test_recording_id_has_expected_format():
    assert re.fullmatch(r"REC-[0-9A-F]{12}", new_recording_id())


def test_each_recording_id_is_unique():
    ids = {new_recording_id() for _ in range(1000)}
    assert len(ids) == 1000
