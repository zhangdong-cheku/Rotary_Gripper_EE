# Rotary Wrist Gripper End-Effector — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../bom/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 约 ¥170 ~ ¥210
- **Machine-Readable BOM**: [`../bom/BOM.csv`](../bom/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 执行器 | 35kg 大扭矩标准舵机 | 180度 6V | 1 | ¥45 | 主腕部摆动承重 |
| 执行器 | MG996R 舵机 | 180度 x2 + 360度连续 x1 | 3 | ¥18 | 双夹爪 + 连续旋转腕 |
| 主控 | ESP32-S3 开发板 | 支持 NimBLE | 1 | ¥28 | GPIO 47/41/3/2 |
| 电源 | 6V 5A BEC / 稳压模块 | 外接供电共地 | 1 | ¥20 | 防止舵机拉低主控电压 |
| 紧固件 | M3 螺钉 + 防松螺母 | M3x12 / M3x16 / M3x20 | 1套 | ¥12 | 四连杆铰接 |
| 打印件 | 13 件结构 STL + TPU 软垫 | PLA+ / TPU | 1套 | ¥25 | 机械夹爪STL/ + cad_parametric/ |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad_parametric/soft_jaw_pads_and_flange.scad`](../cad_parametric/soft_jaw_pads_and_flange.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `结构件 PLA+ / PETG（4 层壁，40% 填充）| 指垫 95A TPU（25% 陀螺填充）| 跳过参考占位件 2.舵机MG996R-2.STL`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: ESP32-S3: `GPIO 47` (left jaw), `GPIO 41` (right jaw), `GPIO 3` (360° wrist rotate), `GPIO 2` (180° wrist swing); dedicated `5–6V ≥ 5A` PSU with common GND.
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_gripper_protocol.py
   ```
3. Reference SDK module: [`../sdk/gripper_protocol.py`](../sdk/gripper_protocol.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 上电后夹爪自动张开，腕部居中（90°）且 360° 舵机静止无漂移。
- [ ] 手机连接 `ESP32_Servo_Control`，分别验证 `0`、`G50`、`W45`、`360`、`S`，并测试主动断开蓝牙后腕部立即停转。
- [ ] 运行 `pytest tests/test_gripper_protocol.py` 全部通过（2/2）。
