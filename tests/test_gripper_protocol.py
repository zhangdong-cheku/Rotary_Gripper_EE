import math
import sys
from pathlib import Path
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "sdk"))
from gripper_protocol import (
    BLE_DEVICE_NAME,
    cmd_claw_opening_mm,
    cmd_claw_percent,
    cmd_toggle_claw,
    cmd_wrist_rotate,
    cmd_wrist_swing,
    opening_mm_to_percent,
    parse_notification,
    percent_to_opening_mm,
)


def test_gripper_commands():
    assert cmd_toggle_claw() == b"0"
    assert cmd_claw_percent(120) == b"G100"
    assert cmd_claw_opening_mm(68.0) == b"G100"
    assert cmd_claw_opening_mm(0.0) == b"G0"
    assert cmd_wrist_rotate("cw") == b"360"
    assert cmd_wrist_rotate("ccw") == b"-360"
    assert cmd_wrist_rotate("stop") == b"S"
    assert cmd_wrist_swing(90) == b"W90"
    with pytest.raises(ValueError):
        cmd_wrist_rotate("invalid")


def test_4bar_jaw_opening_lut_and_ble_name_sync():
    # Non-linear 4-bar curve: 50% servo travel opens to 46.2 mm (>34 mm linear)
    assert math.isclose(percent_to_opening_mm(50), 46.2, abs_tol=0.1)
    for target_mm in (0.0, 15.0, 34.0, 50.0, 65.0, 68.0):
        pct = opening_mm_to_percent(target_mm)
        recovered = percent_to_opening_mm(pct)
        assert abs(recovered - target_mm) <= 1.2

    ino = (REPO_ROOT / "四舵机手机蓝牙控制代码" / "2025_9_22_position_lock" / "2025_9_22_position_lock.ino").read_text(
        encoding="utf-8"
    )
    assert f'NimBLEDevice::init("{BLE_DEVICE_NAME}")' in ino
    assert f'pAdvertising->setName("{BLE_DEVICE_NAME}")' in ino
    assert "ESP32_Servo_BLE" not in ino


def test_parse_notification():
    res = parse_notification(b"claw_pct:50")
    assert res["percent"] == 50 and math.isclose(res["opening_mm"], 46.2, abs_tol=0.1)
    assert parse_notification(b"swing:135") == {"event": "swing", "angle_deg": 135}
    assert parse_notification(b"stop_timeout") == {"event": "stop_timeout"}
