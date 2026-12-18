# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 修复 `2025_9_22_position_lock.ino` 中夹爪开关指令仅识别 `"00"` 而与 `控制说明.txt`（输入 `0`）不一致的缺陷，现同时兼容 `0` 与 `00`，并同步校对 `控制说明.txt` 与实际固件协议。
- 全新升级中英文双语文档（`README.md` / `README_EN.md`），补充 14 件 STL 打印清单、ESP32-S3 4 路舵机引脚映射表（GPIO 47/41/3/2）与 BLE Nordic UART 控制协议说明。
- 新增 `CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **旋转手腕开合夹爪末端执行器 (Rotary Wrist Gripper End-Effector)** 初始版本开源归档与基础文档发布。
