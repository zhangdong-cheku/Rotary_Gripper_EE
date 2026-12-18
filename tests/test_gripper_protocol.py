import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdk"))
from gripper_protocol import (
    cmd_claw_opening_mm,
    cmd_claw_percent,
    cmd_toggle_claw,
    cmd_wrist_rotate,
    cmd_wrist_swing,
    parse_notification,
)


def test_gripper_commands():
    assert cmd_toggle_claw() == b"0"
    assert cmd_claw_percent(120) == b"G100"
    assert cmd_claw_opening_mm(34.0) == b"G50"
    assert cmd_wrist_rotate("cw") == b"360"
    assert cmd_wrist_rotate("ccw") == b"-360"
    assert cmd_wrist_rotate("stop") == b"S"
    assert cmd_wrist_swing(200) == b"W180"


def test_parse_notifications():
    assert parse_notification(b"claw_pct:75") == {"event": "claw_pct", "percent": 75}
    assert parse_notification(b"swing:90") == {"event": "swing", "angle_deg": 90}
    assert parse_notification(b"stop_timeout") == {"event": "stop_timeout"}
    with pytest.raises(ValueError):
        cmd_wrist_rotate("invalid")
