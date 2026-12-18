<div align="center">

# Rotary Gripper EE

**Rotary Wrist Gripper End-Effector**  
Parallel-Linkage Gripper + Continuous-Rotation & Pitch Wrist · 14 Verified STLs · ESP32-S3 + NimBLE Smartphone Control

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![3D Print](https://img.shields.io/badge/STL-14%20Verified%20Parts-2563eb.svg)](#repository-structure--stl-parts)
[![Firmware](https://img.shields.io/badge/Firmware-ESP32--S3%20NimBLE%20UART-0f766e.svg)](#esp32-s3-pinout--ble-control-protocol)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

<p align="center">
  <img src="./pictures/末端执行器.jpg" alt="Rotary Wrist Gripper End-Effector" width="600"/>
</p>

## Overview

**Rotary_Gripper_EE** is a compact, easy-to-control open-source rotary wrist gripper end-effector created by **MOOC2.AI · ZhangGong Garage** under the **MIT License**.

Driven by **4 servos** (dual parallel-linkage gripper jaws, a 360° continuous-rotation wrist, and a 180° swing wrist) and controlled wirelessly via **ESP32-S3 NimBLE UART**, it pairs directly with [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) for light-payload pick-and-place, sorting, service robotics, and STEM education.

<p align="center">
  <img src="./pictures/末端执行器.gif" alt="Rotary Wrist Gripper Motion Demo" width="600"/>
</p>

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD High-Precision Parametric CAD (`.scadz`) & Multi-Body Simulation (v1.5.0 · AISCAD v0.3.0+)

> **Required CAD & Simulation Tool**: All parametric CAD assets and multi-body mechanism assemblies in this repository have been refactored to **v1.5.0 high-precision native `.scadz` packages** powered by **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)**. Quantitatively verified at **Modeling Fidelity `99.0%` & Simulation Maturity `91.5%` (Overall `95.2%` ≥ 90%)**.

<p align="center">
  <img src="./aiscad/rotary_gripper_ee_aiscad_sim.gif" alt="Rotary_Gripper_EE AISCAD v0.3.0 High-Precision Physics Simulation GIF" width="700"/>
</p>

| Evaluation Metric | v1.5.0 (AISCAD v0.3.0) Verified Score | Architecture & Physics Details |
|---|---|---|
| **Modeling Fidelity** | **`99.0%`** (`19` parts / `12,930` triangles) | 19-part rotary gripper assembly (2020 mount post, 35kg wrist pitch yoke, 360° rotary turret, **true 4-bar parallelogram linkage & TPU 95A pads**) + **AISCAD v0.3.0 horizontal 3D `pinch` grasping: live free-body cylinder pinch, lift, ±48° mid-air wrist roll & tray placement** |
| **Simulation Maturity** | **`91.5%`** (`Rapier3D`, `16/22` active nodes) | Overall Maturity **`95.2%`** (zero solver stall, 28-frame live-recorded HQ GIF `579.5 KB`) |

| `.scadz` Archive | Type | How to Open & Simulate |
|---|---|---|
| **[`aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz`](./aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz)** | **⚡ v1.5.0 High-Fidelity Multi-Body Simulation Assembly** (`AISCAD v0.3.0+`) | Open in **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** and click **"▶ Start Physics Simulation"** to reproduce the live dynamics above (see [`aiscad/README.md`](./aiscad/README.md)) |
| [`aiscad/soft_jaw_pads_and_flange.scadz`](./aiscad/soft_jaw_pads_and_flange.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad_parametric/soft_jaw_pads_and_flange.scadz`](./cad_parametric/soft_jaw_pads_and_flange.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |

---
<!-- AISCAD_SECTION_END -->

## Repository Structure & STL Parts

```text
Rotary_Gripper_EE/
├── 机械夹爪STL/                                    # 14 verified 3D-printable STL meshes
│   ├── 机械夹爪 - 1.机架(35kg舵机）-1.STL          # Main frame (fits 35kg standard servo)
│   ├── 机械夹爪 - 2.舵机MG996R-2.STL               # MG996R reference mockup (do not print)
│   ├── 机械夹爪 - 2.被动杆-2 / -3.STL              # Parallel-linkage passive links (L/R)
│   ├── 机械夹爪 - 3.主动杆-1 / -2.STL & 主动干3-3 / -4.STL  # Drive links (L/R)
│   ├── 机械夹爪 - 6.夹爪(凹槽）-1 / -2.STL         # Grooved gripper jaws (L/R)
│   └── 机械夹爪 - 10._ 一字摇臂-1 / 舵机摆件 / 舵机支架.STL  # Horn, wrist swings & mount
├── 四舵机手机蓝牙控制代码/
│   └── 2025_9_22_position_lock/
│       ├── 2025_9_22_position_lock.ino            # ESP32-S3 + ESP32Servo + NimBLE firmware
│       └── 控制说明.txt                           # Pinout & BLE command quick reference
├── pictures/                                      # Hardware photo & animated GIF
├── QQ群/                                          # Community QR code
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                                        # MIT License
```

---

## ESP32-S3 Pinout & BLE Control Protocol

### Hardware Wiring (ESP32-S3)

| Actuator | Macro | GPIO | Servo Type & Range |
|---|---|---:|---|
| Left Claw | `CLAW_LEFT_PIN` | `GPIO 47` | 180° servo (open `35°` / closed `120°`) |
| Right Claw | `CLAW_RIGHT_PIN` | `GPIO 41` | 180° servo (open `140°` / closed `60°`) |
| Wrist Rotation | `WRIST_ROTATE_PIN` | `GPIO 3` | 360° continuous servo (`1500 us` stop, `1700` CW, `1300` CCW) |
| Wrist Swing | `WRIST_SWING_PIN` | `GPIO 2` | 180° servo (`0°` / `90°` / `180°`, init `90°`) |

> Power the 4 servos from a dedicated `5V–6V` ≥ 5A DC power supply sharing a common GND with the ESP32-S3.

### BLE Nordic UART Service & Commands

- **Advertising Name**: `ESP32_Servo_Control`
- **Service UUID**: `6E400001-B5A3-F393-E0A9-E50E24DCCA9E`
- **RX (Write)**: `6E400002-B5A3-F393-E0A9-E50E24DCCA9E` | **TX (Notify)**: `6E400003-B5A3-F393-E0A9-E50E24DCCA9E`

| UTF-8 Command | Action | TX Notification |
|---|---|---|
| `0` or `00` | Toggle gripper open / closed *(v1.1.0 accepts both `0` and `00`)* | `claw_closed` / `claw_open` |
| `360` | Continuous clockwise wrist rotation | `rotate_cw` |
| `-360` | Continuous counter-clockwise wrist rotation | `rotate_ccw` |
| `S` or `s` | Stop wrist rotation | `stop` |
| `1` / `2` / `3` | Swing wrist to `0°` (left) / `90°` (center) / `180°` (right) | `swing_0` / `swing_90` / `swing_180` |

---

## Quick Start

1. **Print Parts**: Slice structural STLs in [`机械夹爪STL/`](./机械夹爪STL/) (skip `2.舵机MG996R-2.STL`, which is a CAD mockup).
2. **Flash Firmware**: Install `ESP32Servo` and `NimBLE-Arduino` in Arduino IDE, then upload [`四舵机手机蓝牙控制代码/2025_9_22_position_lock/2025_9_22_position_lock.ino`](./四舵机手机蓝牙控制代码/2025_9_22_position_lock/2025_9_22_position_lock.ino) to your ESP32-S3.
3. **Connect over BLE**: Pair with **`ESP32_Servo_Control`** using LightBlue or nRF Connect and send UTF-8 commands to the RX characteristic.

---

## Complete Engineering Suite & Turnkey Solution

This repository ships with **optimized firmware/code, AISCAD-compatible parametric CAD, bilingual system specs, a turnkey reproduction guide, machine-readable BOM, and automated `pytest` tests**:

| Deliverable | Path | Highlights |
|---|---|---|
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Architecture, mechanical/electrical budgets, protocol & troubleshooting |
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | Full Chinese technical specification |
| **Turnkey Full Solution** | [`docs/FULL_SOLUTION_EN.md`](./docs/FULL_SOLUTION_EN.md) / [中文](./docs/FULL_SOLUTION_ZH.md) | Sourcing, slicing profile, assembly, staged power-up & acceptance checks |
| **Design & Code Optimization** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | Tolerances, DFM, power/EMI design & firmware/SDK upgrades |
| **Parametric CAD (`.scad`)** | [`cad_parametric/soft_jaw_pads_and_flange.scad`](./cad_parametric/soft_jaw_pads_and_flange.scad) | Opens directly in [AISCAD](https://github.com/zhangdong-cheku/AISCAD) for tuning & simulation |
| **Machine-Readable BOM** | [`bom/BOM.csv`](./bom/BOM.csv) | Clean UTF-8 CSV ready for spreadsheets & sourcing |
| **Python SDK & Unit Tests** | [`sdk/gripper_protocol.py`](./sdk/gripper_protocol.py) · [`tests/test_gripper_protocol.py`](./tests/test_gripper_protocol.py) | Run `pytest -v tests/test_gripper_protocol.py` |

---

## MOOC2.AI Open-Source Robotics Ecosystem

| Category | Repository | Description |
|---|---|---|
| CAD & Simulation | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | Parametric 3D CAD, `.scadz` disassembly, MuJoCo/Rapier physics, voxel FEM & offline AI studio |
| End-Effectors | **[Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE)** | **This repo**: Rotary wrist gripper end-effector (14 STLs + ESP32-S3 BLE) |
| End-Effectors | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10-servo 5-finger dexterous hand |
| Arms & Actuators | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 6-DOF articulated robotic arm (ideal host arm for this end-effector) |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 planetary-cycloidal reducer |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 double-cycloidal actuator |
| Arms & Actuators | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | MOOC2-ROBOT desktop embodied robotic arm |
| Perception & Teleop | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | Bionic animatronic head |
| Perception & Teleop | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4-channel AS5600 teleoperation leader arm |
| Perception & Teleop | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | Visual hand pose perception system |
| Perception & Teleop | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | Remote robotic arm teleoperation architecture |
| Mobile Platforms | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | Vertical Linear Stage AGV |
| Mobile Platforms | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | Dual-arm wheeled humanoid robot roadmap |

---

## Acknowledgments & Community

Thanks to **Qianjie Zhang (张钱杰)** for mechanical design and BLE control development, **Prof. Dong Zhang (张冬)** for guidance, and all team contributors.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

## License

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
