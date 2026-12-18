# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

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
