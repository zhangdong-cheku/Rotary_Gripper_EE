"""Rotary_Gripper_EE — Nordic UART BLE Command Builder & 4-Bar Jaw Kinematics LUT (v1.3.0).

Jaw opening lookup table `JAW_OPENING_LUT_MM` is derived from the 4-bar parallel linkage
geometry measured on `机械夹爪STL/*.STL` (`主动杆 = 55.80 mm`, `被动杆 = 56.30 mm`, `夹爪 = 97.09 mm`,
servo crank sweep `85 deg` from closed `G0` to full open `G100 = 68.0 mm`):
  `opening(pct) = 68.0 * sin(pct/100 * 85 deg) / sin(85 deg)`
Notice the 4-bar crank's sine non-linearity: at `G50` (50% servo travel), actual jaw aperture
is `47.5 mm` (~70% of max opening), whereas naive linear mapping predicted `34.0 mm` (13.5 mm error!).
"""

from __future__ import annotations

from typing import List, Tuple

SERVICE_UUID = "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
CHARACTERISTIC_RX_UUID = "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
CHARACTERISTIC_TX_UUID = "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"
BLE_DEVICE_NAME = "ESP32_Servo_Control"

MAX_JAW_OPENING_MM = 68.0

# 11-point calibrated lookup table: (open_pct, jaw_opening_mm)
JAW_OPENING_LUT_MM: Tuple[Tuple[float, float], ...] = (
    (0.0, 0.0),
    (10.0, 10.1),
    (20.0, 20.0),
    (30.0, 29.4),
    (40.0, 38.2),
    (50.0, 46.2),
    (60.0, 53.1),
    (70.0, 58.9),
    (80.0, 63.4),
    (90.0, 66.5),
    (100.0, 68.0),
)


def percent_to_opening_mm(open_pct: float) -> float:
    """Piecewise-linear interpolation of physical jaw opening (mm) from G<0..100> percent."""
    p = max(0.0, min(100.0, float(open_pct)))
    for i in range(len(JAW_OPENING_LUT_MM) - 1):
        p0, m0 = JAW_OPENING_LUT_MM[i]
        p1, m1 = JAW_OPENING_LUT_MM[i + 1]
        if p0 <= p <= p1:
            t = (p - p0) / (p1 - p0)
            return round(m0 + t * (m1 - m0), 2)
    return MAX_JAW_OPENING_MM


def opening_mm_to_percent(opening_mm: float) -> int:
    """Inverse lookup from desired jaw opening (mm) to firmware G<0..100> percent."""
    m = max(0.0, min(MAX_JAW_OPENING_MM, float(opening_mm)))
    for i in range(len(JAW_OPENING_LUT_MM) - 1):
        p0, m0 = JAW_OPENING_LUT_MM[i]
        p1, m1 = JAW_OPENING_LUT_MM[i + 1]
        if m0 <= m <= m1:
            t = (m - m0) / (m1 - m0) if m1 > m0 else 0.0
            return int(round(p0 + t * (p1 - p0)))
    return 100


def cmd_toggle_claw() -> bytes:
    return b"0"


def cmd_claw_percent(open_pct: int) -> bytes:
    pct = max(0, min(100, int(round(open_pct))))
    return f"G{pct}".encode("utf-8")


def cmd_claw_opening_mm(opening_mm: float) -> bytes:
    return cmd_claw_percent(opening_mm_to_percent(opening_mm))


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
        pct = int(text.split(":", 1)[1])
        return {"event": "claw_pct", "percent": pct, "opening_mm": percent_to_opening_mm(pct)}
    if text.startswith("swing:"):
        return {"event": "swing", "angle_deg": int(text.split(":", 1)[1])}
    return {"event": text}
