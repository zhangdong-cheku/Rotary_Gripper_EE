"""Rotary_Gripper_EE — Nordic UART BLE Command Builder & State Parser."""

from __future__ import annotations

SERVICE_UUID = "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
CHARACTERISTIC_RX_UUID = "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
CHARACTERISTIC_TX_UUID = "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"
BLE_DEVICE_NAME = "ESP32_Servo_Control"

MAX_JAW_OPENING_MM = 68.0


def cmd_toggle_claw() -> bytes:
    return b"0"


def cmd_claw_percent(open_pct: int) -> bytes:
    pct = max(0, min(100, int(round(open_pct))))
    return f"G{pct}".encode("utf-8")


def cmd_claw_opening_mm(opening_mm: float) -> bytes:
    pct = int(round(max(0.0, min(MAX_JAW_OPENING_MM, opening_mm)) / MAX_JAW_OPENING_MM * 100.0))
    return cmd_claw_percent(pct)


def cmd_wrist_rotate(direction: str) -> bytes:
    d = direction.strip().lower()
    if d in ("cw", "fwd", "360"):
        return b"360"
    if d in ("ccw", "rev", "-360"):
        return b"-360"
    if d in ("stop", "s", "0"):
        return b"S"
    raise ValueError(f"Unsupported rotation direction: {direction}")


def cmd_wrist_swing(angle_deg: int) -> bytes:
    deg = max(0, min(180, int(round(angle_deg))))
    return f"W{deg}".encode("utf-8")


def parse_notification(payload: bytes) -> dict:
    text = payload.decode("utf-8", errors="replace").strip()
    if text.startswith("claw_pct:"):
        return {"event": "claw_pct", "percent": int(text.split(":", 1)[1])}
    if text.startswith("swing:"):
        return {"event": "swing", "angle_deg": int(text.split(":", 1)[1])}
    return {"event": text}
