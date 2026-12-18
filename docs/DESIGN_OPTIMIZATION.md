# 设计优化与代码升级报告 / Design & Code Optimization Guide

> 适用项目：**旋转手腕开合夹爪末端执行器 (`Rotary_Gripper_EE`)** · 开源协议：`MIT` · 参数化 CAD 兼容 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)**

---

## 一、参数化 CAD 设计优化（AISCAD / OpenSCAD 原生兼容）

- **新增参数化模型**：[`../cad_parametric/soft_jaw_pads_and_flange.scad`](../cad_parametric/soft_jaw_pads_and_flange.scad)
- **解决的工程痛点**：参数化 V 型槽防滑 TPU 软质夹爪指垫（适配圆柱/试管/平面物体高摩擦抓取）
- **English Summary**: Parametric V-groove serrated TPU soft jaw pads for cylindrical & flat grasping

> [!TIP]
> 直接在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 中打开 `.scad` 文件，即可实时拖动右侧参数滑块调节公差与尺寸、执行多零件 `.scadz` 拆解与体素 FEM 校核，并一键导出 `.STL` / `.STEP` / `.3MF` 用于 3D 打印。

---

## 二、机械结构、3D 打印 DFM 与电控设计优化（中文）

1. **软质防滑夹爪升级**：使用 95A TPU 打印 [`soft_jaw_pads_and_flange.scad`](../cad_parametric/soft_jaw_pads_and_flange.scad) 加装至原凹槽指片内侧，显著提升光滑瓶体/电子元件抓取稳定性。
2. **旋转限位与防绞线**：由于 360° 连续旋转腕部无导电滑环，固件看门狗限制单次连续旋转 ≤ 10 s；若需无限旋转可增加 4 路微型导电滑环（Ø12.5 mm）。
3. **平行四连杆顺滑度**：连杆铰接螺丝改用带尼龙防松螺母的 M3 螺钉并留 `0.15 mm` 轴向间隙，避免拧死导致舵机堵转。
4. **与六轴臂无缝对接**：直接配合 `6-DOF_Articulated_Robot_ArmV1/cad_parametric/wrist_ee_adapter_flange.scad` 安装为第 6 自由度末端。

### 推荐 3D 打印与加工工艺参数
- `结构件 PLA+ / PETG（4 层壁，40% 填充）| 指垫 95A TPU（25% 陀螺填充）| 跳过参考占位件 2.舵机MG996R-2.STL`

---

## 三、Mechanical, DFM & Electrical Optimizations (English)

1. **TPU Soft Jaw Pads**: Print [`soft_jaw_pads_and_flange.scad`](../cad_parametric/soft_jaw_pads_and_flange.scad) in 95A TPU for secure cylindrical and delicate grasps.
2. **Cable Twist Protection**: Firmware enforces a 10 s continuous-rotation timeout; install an optional Ø12.5 mm 4-wire slip ring for unlimited rotation.
3. **Linkage Clearance**: Use M3 locknuts with `0.15 mm` axial play on linkage pivots to prevent servo stalling.
4. **Arm Integration**: Mounts directly onto `6-DOF_Articulated_Robot_ArmV1`'s parametric wrist adapter flange.

---

## 四、代码架构与安全优化摘要 / Code Optimization Summary

### 中文
- 全面升级 [`2025_9_22_position_lock.ino`](../四舵机手机蓝牙控制代码/2025_9_22_position_lock/2025_9_22_position_lock.ino)：(1) 蓝牙断连自动停转 360° 腕部舵机；(2) 新增 10 秒连续旋转安全看门狗（防线缆绞断）；(3) 新增比例开合指令 `G<0~100>` 与任意腕部摆角 `W<0~180>`，100% 兼容原有 `0`/`00`/`360`/`-360`/`S`/`1`/`2`/`3`。
- 新增 Python BLE 协议构建与通知解析库 [`sdk/gripper_protocol.py`](../sdk/gripper_protocol.py)（支持毫米级开口到百分比映射）及 2 项单元测试 [`tests/test_gripper_protocol.py`](../tests/test_gripper_protocol.py)。

### English
- Upgraded [`2025_9_22_position_lock.ino`](../四舵机手机蓝牙控制代码/2025_9_22_position_lock/2025_9_22_position_lock.ino) with BLE-disconnect failsafe stop, 10-second continuous-rotation cable watchdog, proportional aperture `G<0-100>`, and arbitrary wrist swing `W<0-180>` (100% backward compatible).
- Added Python BLE command builder & parser [`sdk/gripper_protocol.py`](../sdk/gripper_protocol.py) and 2 `pytest` unit tests.

### 本地自动化测试命令 / Verification Command
```bash
pytest -v tests/test_gripper_protocol.py
```
