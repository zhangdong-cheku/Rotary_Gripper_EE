# 旋转手腕开合夹爪末端执行器 — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**旋转手腕开合夹爪末端执行器 (`Rotary_Gripper_EE`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`MIT`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>sdk/gripper_protocol.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：4 舵机驱动（双开合平行四连杆夹爪 + 360° 连续旋转手腕 + 180° 摆动手腕），最大开口约 `68 mm`；全套 14 件已校验 `.STL` 模型（含 35kg 大扭矩机架）。
- **参数化设计优化件**：[`cad_parametric/soft_jaw_pads_and_flange.scad`](../cad_parametric/soft_jaw_pads_and_flange.scad)（参数化 V 型槽防滑 TPU 软质夹爪指垫（适配圆柱/试管/平面物体高摩擦抓取））
- **制造与切片工艺**：结构件 PLA+ / PETG（4 层壁，40% 填充）| 指垫 95A TPU（25% 陀螺填充）| 跳过参考占位件 2.舵机MG996R-2.STL

## 3. 电气与供电系统规范

- **核心电控与配电**：ESP32-S3：`GPIO 47`（左爪）、`GPIO 41`（右爪）、`GPIO 3`（腕旋 360°）、`GPIO 2`（腕摆 180°）；独立 `5V~6V / ≥5A` 稳压电源共地供电。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：Nordic UART BLE（名称 `ESP32_Servo_Control`，Service `6E400001-...`）：`0`/`00` 开合切换、`G<0-100>` 比例开合、`360`/`-360`/`S` 腕部旋停、`1`/`2`/`3`/`W<0-180>` 腕部摆动。
- **核心 Python SDK**：[`sdk/gripper_protocol.py`](../sdk/gripper_protocol.py)
- **自动化验证套件**：[`tests/test_gripper_protocol.py`](../tests/test_gripper_protocol.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
