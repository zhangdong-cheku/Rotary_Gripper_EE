# 旋转手腕开合夹爪末端执行器 — 完整项目全套实施方案（从零复刻到联调验收）

[English Full Solution](./FULL_SOLUTION_EN.md) | [中文系统说明](./SYSTEM_SPEC_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [机读 BOM.csv](../bom/BOM.csv)

---

## 阶段一：物料采购与预算清单

- **整套预估预算**：约 ¥170 ~ ¥210
- **可导入采购软件的机读清单**：[`../bom/BOM.csv`](../bom/BOM.csv)

| 类别 | 器件名称 | 规格型号 | 数量 | 参考单价 | 备注 |
|---|---|---|---:|---:|---|
| 执行器 | 35kg 大扭矩标准舵机 | 180度 6V | 1 | ¥45 | 主腕部摆动承重 |
| 执行器 | MG996R 舵机 | 180度 x2 + 360度连续 x1 | 3 | ¥18 | 双夹爪 + 连续旋转腕 |
| 主控 | ESP32-S3 开发板 | 支持 NimBLE | 1 | ¥28 | GPIO 47/41/3/2 |
| 电源 | 6V 5A BEC / 稳压模块 | 外接供电共地 | 1 | ¥20 | 防止舵机拉低主控电压 |
| 紧固件 | M3 螺钉 + 防松螺母 | M3x12 / M3x16 / M3x20 | 1套 | ¥12 | 四连杆铰接 |
| 打印件 | 13 件结构 STL + TPU 软垫 | PLA+ / TPU | 1套 | ¥25 | 机械夹爪STL/ + cad_parametric/ |

---

## 阶段二：3D 打印、机加工与参数化定制

1. **原始 CAD 加工**：使用仓库现有 SolidWorks / `.STEP` / `.STL` / `.3MF` 文件切片或委托机加工。
2. **参数化增强件**：在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 或 OpenSCAD 中打开 [`../cad_parametric/soft_jaw_pads_and_flange.scad`](../cad_parametric/soft_jaw_pads_and_flange.scad)，按实测打印机公差微调并导出 `.STL` 打印。
3. **推荐打印工艺**：`结构件 PLA+ / PETG（4 层壁，40% 填充）| 指垫 95A TPU（25% 陀螺填充）| 跳过参考占位件 2.舵机MG996R-2.STL`

---

## 阶段三：机械装配与润滑动调

1. 核对全部轴承、热熔铜螺母、销轴与紧固件数量，先用烙铁（`240°C~260°C`）垂直压入所有热熔螺母并冷却定型。
2. 涉及舵机类关节，**严禁在未上电归中前紧固摇臂**；涉及摆线/齿轮类关节，合盖前务必在齿面和滚子处均匀涂抹低黏度润滑脂（虎头 0#）。
3. 机械总装完成后先手动盘动各自由度，确认全程顺滑无干涉后再接入电机动力。

---

## 阶段四：电气接线与分级上电检查

- **电控方案**：ESP32-S3：`GPIO 47`（左爪）、`GPIO 41`（右爪）、`GPIO 3`（腕旋 360°）、`GPIO 2`（腕摆 180°）；独立 `5V~6V / ≥5A` 稳压电源共地供电。
- **分级上电准则**：
  1. 断电状态下使用万用表蜂鸣档确认主电源正负极无短路。
  2. 先仅给主控板 USB 供电，烧录固件并确认串口/传感器读数正常。
  3. 再接入经限流设置的动力电源，空载低速验证每个执行器旋转方向与软限位。

---

## 阶段五：固件烧录、Python SDK 部署与自动化测试

1. 按仓库主 [README.md](../README.md) 及子目录固件说明烧录对应下位机程序（所有 Wi-Fi 凭据与设备 ID 已脱敏为占位符，请按实际环境填写）。
2. 安装 Python 依赖并执行离线回归单元测试：
   ```bash
   python -m pytest -v tests/test_gripper_protocol.py
   ```
3. 核心 SDK 入口：[`../sdk/gripper_protocol.py`](../sdk/gripper_protocol.py)

---

## 阶段六：整机联调验收清单（Acceptance Checklist）

- [ ] 上电后夹爪自动张开，腕部居中（90°）且 360° 舵机静止无漂移。
- [ ] 手机连接 `ESP32_Servo_Control`，分别验证 `0`、`G50`、`W45`、`360`、`S`，并测试主动断开蓝牙后腕部立即停转。
- [ ] 运行 `pytest tests/test_gripper_protocol.py` 全部通过（2/2）。

---

## 阶段七：开源平台维护与同步发布

完成二次开发或硬件改版后，可参考工作区根目录的 `OPEN_SOURCE_PUBLISH_GUIDE.md` 或使用标准 Git 工作流同步至 GitHub / Gitee / GitCode（务必确保不提交 `~$*` 锁文件、`__pycache__` 及个人 Wi-Fi 密码）。
