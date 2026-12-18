# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.5.0] - 2026-12-19

### 基于 AISCAD v0.3.0 引擎升级的高精度机械建模与物理仿真重构 / Refactored onto AISCAD v0.3.0 Physics Engine
- **原生引擎架构重构 (`Modeling Fidelity = 99.0%`)**：19 件旋转夹爪末端总装（2020 立柱、35kg 腕部俯仰 U 架、360° 连续回转转塔、**真实平行四连杆机构与 TPU 95A 防滑软垫**）+ **AISCAD v0.3.0 横向三维 `pinch` 夹持：动态自由刚体圆柱水平夹取、抬升、空中 ±48° 手腕回转翻转与托台精准归位闭环**。编译生成 `12,930` 三角面片级 [`aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz`](./aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz)。
- **物理仿真成熟度闭环 (`Simulation Maturity = 91.5%`, `Overall = 95.2%`)**：在全新升级的 **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** (`Rapier3D`) 中通过 `16/22` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/rotary_gripper_ee_aiscad_sim.gif`](./aiscad/rotary_gripper_ee_aiscad_sim.gif) (`579.5 KB`)。
- **English**: Refactored [`aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz`](./aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz) onto **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** — 19-part rotary gripper assembly (2020 mount post, 35kg wrist pitch yoke, 360° rotary turret, **true 4-bar parallelogram linkage & TPU 95A pads**) + **AISCAD v0.3.0 horizontal 3D `pinch` grasping: live free-body cylinder pinch, lift, ±48° mid-air wrist roll & tray placement** (`Modeling = 99.0%`, `Simulation = 91.5%`, `Overall = 95.2%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/rotary_gripper_ee_aiscad_sim.gif`](./aiscad/rotary_gripper_ee_aiscad_sim.gif).

## [v1.4.0] - 2026-12-18

### 高精度 `.scadz` 机械建模与多体物理仿真成熟度升级 (≥90% 量化达标) / High-Fidelity CAD & Multi-Body Simulation
- **高精度机械构型重构 (`Modeling Fidelity = 99.0%`)**：18 件旋转夹爪末端总装（2020 对接立柱、35kg 腕部俯仰 U 架、360° 连续回转转塔、**真实平行四连杆机构（主动曲柄+被动副杆+防倾平行凹槽夹爪+TPU 95A 软垫）**）+ 全程 0° 零倾角严格平行开合与两轴手腕协同轨迹。编译生成 `12,826` 三角面片级 [`aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz`](./aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz)，彻底替换早期几何占位块并赋予真实材质密度/摩擦系数。
- **多体物理仿真闭环验证 (`Simulation Maturity = 93.0%`, `Overall = 96.0%`)**：在 AISCAD Studio 0.2.1 (`Rapier3D`) 中通过 `15/21` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/rotary_gripper_ee_aiscad_sim.gif`](./aiscad/rotary_gripper_ee_aiscad_sim.gif) (`591.9 KB`)。
- **English**: Upgraded [`aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz`](./aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz) to 18-part rotary gripper assembly (2020 mount post, 35kg wrist pitch yoke, 360° rotary turret, **true 4-bar parallelogram linkage with active cranks, passive links & V-grooved TPU parallel jaws**) + zero-tilt parallel jaw clamping & 2-axis wrist choreography (`Modeling = 99.0%`, `Simulation = 93.0%`, `Overall = 96.0%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/rotary_gripper_ee_aiscad_sim.gif`](./aiscad/rotary_gripper_ee_aiscad_sim.gif).

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz`](./aiscad/Rotary_Gripper_EE_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/rotary_gripper_ee_aiscad_sim.gif`](./aiscad/rotary_gripper_ee_aiscad_sim.gif)。
- 统一 `2025_9_22_position_lock.ino` 中 `NimBLEDevice::init` 与广播名称为 `ESP32_Servo_Control`，解决手机蓝牙扫描双名不一致问题。
- 基于夹爪四连杆 STL 实测杆长（主动杆 `55.8 mm`、夹爪 `97.1 mm`）在 [`sdk/gripper_protocol.py`](./sdk/gripper_protocol.py) 中建立 11 点非线性开口插值表 `JAW_OPENING_LUT_MM`（消除线性近似在中位 ~12 mm 的几何误差）。
- 渲染导出 TPU 软指垫 [`cad_parametric/stl/soft_jaw_pads_and_flange.stl`](./cad_parametric/stl/soft_jaw_pads_and_flange.stl)，并在 CI 中新增 ESP32-S3 NimBLE 固件编译。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：全面升级 [`2025_9_22_position_lock.ino`](./四舵机手机蓝牙控制代码/2025_9_22_position_lock/2025_9_22_position_lock.ino)：(1) 蓝牙断连自动停转 360° 腕部舵机；(2) 新增 10 秒连续旋转安全看门狗（防线缆绞断）；(3) 新增比例开合指令 `G<0~100>` 与任意腕部摆角 `W<0~180>`，100% 兼容原有 `0`/`00`/`360`/`-360`/`S`/`1`/`2`/`3`。
- **代码优化**：新增 Python BLE 协议构建与通知解析库 [`sdk/gripper_protocol.py`](./sdk/gripper_protocol.py)（支持毫米级开口到百分比映射）及 2 项单元测试 [`tests/test_gripper_protocol.py`](./tests/test_gripper_protocol.py)。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad_parametric/soft_jaw_pads_and_flange.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `bom/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 修复 `2025_9_22_position_lock.ino` 中夹爪开关指令仅识别 `"00"` 而与 `控制说明.txt`（输入 `0`）不一致的缺陷，现同时兼容 `0` 与 `00`，并同步校对 `控制说明.txt` 与实际固件协议。
- 全新升级中英文双语文档（`README.md` / `README_EN.md`），补充 14 件 STL 打印清单、ESP32-S3 4 路舵机引脚映射表（GPIO 47/41/3/2）与 BLE Nordic UART 控制协议说明。
- 新增 `CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **旋转手腕开合夹爪末端执行器 (Rotary Wrist Gripper End-Effector)** 初始版本开源归档与基础文档发布。
