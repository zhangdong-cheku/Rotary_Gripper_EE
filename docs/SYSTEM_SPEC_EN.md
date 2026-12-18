# Rotary Wrist Gripper End-Effector — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**Rotary Wrist Gripper End-Effector (`Rotary_Gripper_EE`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `MIT`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>sdk/gripper_protocol.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: 4-servo end-effector (parallel-linkage jaws + 360° continuous wrist + 180° pitch wrist, ~`68 mm` max opening); 14 verified `.STL` parts including 35kg-class main frame.
- **Parametric CAD Add-on**: [`cad_parametric/soft_jaw_pads_and_flange.scad`](../cad_parametric/soft_jaw_pads_and_flange.scad) (Parametric V-groove serrated TPU soft jaw pads for cylindrical & flat grasping)
- **Fabrication Profile**: `结构件 PLA+ / PETG（4 层壁，40% 填充）| 指垫 95A TPU（25% 陀螺填充）| 跳过参考占位件 2.舵机MG996R-2.STL`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: ESP32-S3: `GPIO 47` (left jaw), `GPIO 41` (right jaw), `GPIO 3` (360° wrist rotate), `GPIO 2` (180° wrist swing); dedicated `5–6V ≥ 5A` PSU with common GND.
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: Nordic UART BLE (`ESP32_Servo_Control`, Service `6E400001-...`): `0`/`00` toggle, `G<0-100>` proportional, `360`/`-360`/`S` rotate/stop, `1`/`2`/`3`/`W<0-180>` swing.
- **Reference Python SDK**: [`sdk/gripper_protocol.py`](../sdk/gripper_protocol.py)
- **Automated Test Suite**: [`tests/test_gripper_protocol.py`](../tests/test_gripper_protocol.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
