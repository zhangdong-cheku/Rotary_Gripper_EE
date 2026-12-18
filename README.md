<div align="center">

# Rotary Gripper EE

**旋转手腕开合夹爪末端执行器（Rotary Wrist Gripper End-Effector）**  
3 自由度腕部摆动 + 连续旋转 + 平行四连杆夹爪 · 14 件 3D 打印 STL · ESP32-S3 + NimBLE 手机蓝牙无线控制

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![3D Print](https://img.shields.io/badge/STL-14%20Verified%20Parts-2563eb.svg)](#目录结构与-stl-零件清单)
[![Firmware](https://img.shields.io/badge/Firmware-ESP32--S3%20NimBLE%20UART-0f766e.svg)](#esp32-s3-引脚定义与-ble-蓝牙控制协议)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

<p align="center">
  <img src="./pictures/末端执行器.jpg" alt="旋转手腕开合夹爪末端执行器实物外观" width="600"/>
</p>

## 项目简介

**Rotary_Gripper_EE** 是由 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 开源的一款结构紧凑、控制直观的多自由度旋转腕部夹爪末端执行器（基于 **MIT 协议** 开源）。

系统采用 **4 路舵机驱动（双开合夹爪连杆 + 360° 连续旋转手腕 + 180° 摆动手腕）** 与全 3D 打印机械件设计，通过 **ESP32-S3 + NimBLE 蓝牙 UART 服务** 即可直接用手机 App（LightBlue / nRF Connect / 蓝牙调试助手）无线操控，非常适合作为 [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) 的第 6 自由度末端执行器，用于物品分拣、轻载搬运、服务机器人操作及教学实验。

<p align="center">
  <img src="./pictures/末端执行器.gif" alt="旋转手腕开合夹爪末端执行器动作演示" width="600"/>
</p>

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 参数化 CAD (`.scadz`) 与物理运动仿真 (v1.3.0)

> **专用打开与物理仿真软件**：本仓库所有参数化 CAD 资产及整机多体运动机构均已提供原生 **`.scadz`** 工程包，需使用 **[AISCAD (v0.2.1+)](https://github.com/zhangdong-cheku/AISCAD)** 打开、调参拆解并运行刚体物理仿真（已通过 Manifold 几何编译与 `Rapier3D` `15` 刚体节点动态仿真测试）。

<p align="center">
  <img src="./aiscad/rotary_gripper_ee_aiscad_sim.gif" alt="Rotary_Gripper_EE AISCAD 物理运动仿真动画" width="680"/>
</p>

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz`](./aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz)** | **⚡ 多部件物理运动仿真总装包** (`assembly` + `sim.rigid`) | 用 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 运动（详细说明见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/soft_jaw_pads_and_flange.scadz`](./aiscad/soft_jaw_pads_and_flange.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad_parametric/soft_jaw_pads_and_flange.scadz`](./cad_parametric/soft_jaw_pads_and_flange.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

### v1.3.0 工程升级要点
- 统一 `2025_9_22_position_lock.ino` 中 `NimBLEDevice::init` 与广播名称为 `ESP32_Servo_Control`，解决手机蓝牙扫描双名不一致问题。
- 基于夹爪四连杆 STL 实测杆长（主动杆 `55.8 mm`、夹爪 `97.1 mm`）在 [`sdk/gripper_protocol.py`](./sdk/gripper_protocol.py) 中建立 11 点非线性开口插值表 `JAW_OPENING_LUT_MM`（消除线性近似在中位 ~12 mm 的几何误差）。
- 渲染导出 TPU 软指垫 [`cad_parametric/stl/soft_jaw_pads_and_flange.stl`](./cad_parametric/stl/soft_jaw_pads_and_flange.stl)，并在 CI 中新增 ESP32-S3 NimBLE 固件编译。

---
<!-- AISCAD_SECTION_END -->

## 目录结构与 STL 零件清单

```text
Rotary_Gripper_EE/
├── 机械夹爪STL/                                    # 14 件可直接切片的 3D 打印 STL 文件
│   ├── 机械夹爪 - 1.机架(35kg舵机）-1.STL          # 主机架（适配 35kg 大扭矩标准舵机）
│   ├── 机械夹爪 - 2.舵机MG996R-2.STL               # MG996R 舵机参考占位模型
│   ├── 机械夹爪 - 2.被动杆-2.STL / -3.STL          # 平行四连杆被动杆（左右对称）
│   ├── 机械夹爪 - 3.主动杆-1.STL / -2.STL          # 平行四连杆主动杆（左右对称）
│   ├── 机械夹爪 - 3.主动干3-3.STL / -4.STL         # 副驱动连杆（左右对称）
│   ├── 机械夹爪 - 6.夹爪(凹槽）-1.STL / -2.STL     # 防滑凹槽夹爪指片（左右对称）
│   ├── 机械夹爪 - 10._ 一字摇臂-1.STL              # 一字舵机摇臂
│   ├── 机械夹爪 - 舵机摆件-1.STL / 舵机摆件二-1.STL # 腕部摆动连接件
│   └── 机械夹爪 - 舵机支架-1.STL                   # 舵机固定支架
├── 四舵机手机蓝牙控制代码/
│   └── 2025_9_22_position_lock/
│       ├── 2025_9_22_position_lock.ino            # ESP32-S3 + ESP32Servo + NimBLE 固件
│       └── 控制说明.txt                           # 蓝牙 UUID、引脚与指令速查表
├── pictures/                                      # 实物图与动作 GIF
├── QQ群/                                          # 开源社区交流群二维码
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                                        # MIT 开源许可证
```

---

## ESP32-S3 引脚定义与 BLE 蓝牙控制协议

### 硬件接线（ESP32-S3）

| 功能 | 固件宏定义 | ESP32-S3 引脚 | 舵机类型与行程 |
|---|---|---:|---|
| 左夹爪舵机 | `CLAW_LEFT_PIN` | `GPIO 47` | 180° 位置舵机（张开 `35°` / 闭合 `120°`） |
| 右夹爪舵机 | `CLAW_RIGHT_PIN` | `GPIO 41` | 180° 位置舵机（张开 `140°` / 闭合 `60°`） |
| 腕部旋转舵机 | `WRIST_ROTATE_PIN` | `GPIO 3` | 360° 连续旋转舵机（停止 `1500 us` / 正转 `1700 us` / 反转 `1300 us`） |
| 腕部摆动舵机 | `WRIST_SWING_PIN` | `GPIO 2` | 180° 位置舵机（`0°` / `90°` / `180°`，初始 `90°`） |

> 4 路舵机请使用独立 `5V~6V` 大电流直流稳压电源供电（建议 ≥ 5A），并与 ESP32-S3 共地。

### BLE 蓝牙服务与指令表

- **广播名称**：`ESP32_Servo_Control`
- **Service UUID**：`6E400001-B5A3-F393-E0A9-E50E24DCCA9E`（Nordic UART 规范）
- **RX（写入）**：`6E400002-B5A3-F393-E0A9-E50E24DCCA9E`
- **TX（通知反馈）**：`6E400003-B5A3-F393-E0A9-E50E24DCCA9E`

| 发送字符串（UTF-8） | 执行动作 | BLE 通知返回 |
|---|---|---|
| `0` 或 `00` | 夹爪闭合 / 张开状态切换 *(v1.1.0 已修复兼容 `0` 与 `00`)* | `claw_closed` / `claw_open` |
| `360` | 腕部连续正向旋转 | `rotate_cw` |
| `-360` | 腕部连续反向旋转 | `rotate_ccw` |
| `S` 或 `s` | 腕部立即停止旋转 | `stop` |
| `1` / `2` / `3` | 腕部摆动至 `0°`（最左）/ `90°`（居中）/ `180°`（最右） | `swing_0` / `swing_90` / `swing_180` |

---

## 快速开始

1. **切片打印**：使用 Bambu Studio / Cura 打印 [`机械夹爪STL/`](./机械夹爪STL/) 中的结构件（注意 `2.舵机MG996R-2.STL` 为参考占位模型，无需打印）。
2. **安装依赖库并烧录固件**：
   - 在 Arduino IDE 中安装 **`ESP32Servo`** 与 **`NimBLE-Arduino`** 库。
   - 打开 [`四舵机手机蓝牙控制代码/2025_9_22_position_lock/2025_9_22_position_lock.ino`](./四舵机手机蓝牙控制代码/2025_9_22_position_lock/2025_9_22_position_lock.ino) 并上传至 ESP32-S3。
3. **手机蓝牙联调**：打开 LightBlue / nRF Connect 扫描连接 **`ESP32_Servo_Control`**，向 RX 特征值写入上述 UTF-8 指令即可操控夹爪与腕部动作。

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad_parametric/soft_jaw_pads_and_flange.scad`](./cad_parametric/soft_jaw_pads_and_flange.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`bom/BOM.csv`](./bom/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`sdk/gripper_protocol.py`](./sdk/gripper_protocol.py) · [`tests/test_gripper_protocol.py`](./tests/test_gripper_protocol.py) | 运行 `pytest -v tests/test_gripper_protocol.py` 一键验收 |

---

## MOOC2.AI · 墨刻具身工场开源生态

| 类别 | 开源仓库 | 简介 |
|---|---|---|
| 参数化 CAD & 仿真 | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | 开源参数化 3D CAD、`.scadz` 多零件拆装、MuJoCo/Rapier 物理仿真、FEM 与离线 AI 建模工作台 |
| 末端执行器 | **[Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE)** | **本项目**：旋转手腕开合夹爪末端执行器（14 件 STL + ESP32-S3 BLE 四舵机控制） |
| 末端执行器 | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10 舵机五指多自由度灵巧手 |
| 机械臂与关节 | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 六自由度关节式机械臂（推荐搭配本夹爪作为第 6 自由度末端） |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 行星摆线复合减速机 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 双摆线关节执行器 |
| 机械臂与关节 | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | 木克兔桌面具身机械臂 |
| 感知与遥操作 | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | 仿生多舵机具身感知头 |
| 感知与遥操作 | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4 路 AS5600 具身学习操控器 |
| 感知与遥操作 | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | 手部视觉姿态感知系统 |
| 感知与遥操作 | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | 机械臂远程遥操作系统 |
| 移动与整机平台 | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | 垂直滑台自主机器人小车 |
| 移动与整机平台 | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | 双臂轮式具身机器人整机路线图 |

---

## 致谢与社区

感谢项目组成员 **张钱杰** 在机械夹爪结构设计与蓝牙控制调试中的贡献，感谢 **张冬老师** 在项目方案上的精准指导，也感谢项目组其他成员的通力协作。

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="320"/>
</p>

## 开源协议

本项目基于 **[MIT License](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。
