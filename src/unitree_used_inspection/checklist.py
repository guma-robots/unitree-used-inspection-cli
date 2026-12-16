"""Canonical 48-point pre-owned embodied robot inspection protocol (NJ-01 to NJ-48)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple


@dataclass(frozen=True)
class InspectionItem:
    """Single hardware, sensor, battery, ownership, or burn-in inspection point."""

    code: str
    dimension: str
    dimension_zh: str
    title: str
    title_zh: str
    threshold: str
    weight: str  # "veto" | "core" | "cosmetic"
    optional: bool = False


DIMENSIONS: Dict[str, str] = {
    "structural": "Exterior & Mechanical Structure",
    "actuators": "Core Actuators & Servo Powertrain",
    "compute_comms": "Compute Mainboard & Communication Links",
    "sensors": "LiDAR, Depth Vision & Multimodal Sensors",
    "battery": "BMS Battery Health & Charging Safety",
    "ownership_sdk": "Ownership Provenance, Activation Lock & SDK2",
    "dynamic_burnin": "Dynamic Load & 30-Min Burn-In Verification",
}

_RAW_ITEMS: Tuple[Tuple[str, str, str, str, str, str, str, bool], ...] = (
    # 1. Structural (NJ-01 .. NJ-07)
    ("NJ-01", "structural", "外观与机械结构", "Chassis & housing integrity", "机身主壳体完整性", "Zero structural cracks/missing shells; <=3 light scuffs for Grade A", "cosmetic", False),
    ("NJ-02", "structural", "外观与机械结构", "Main frame & skeleton alignment", "主框架/骨骼形变检测", "Symmetry deviation <= 2.0 mm; zero drop deformation", "veto", False),
    ("NJ-03", "structural", "外观与机械结构", "Joint covers & dust/water seals", "关节外壳与防护罩密封", "Latches intact; seals free of aging or tearing", "cosmetic", False),
    ("NJ-04", "structural", "外观与机械结构", "Critical fasteners & tamper seals", "关键螺丝与防拆封条核查", "No unauthorized stripped screws; official repair receipts attached if opened", "veto", False),
    ("NJ-05", "structural", "外观与机械结构", "Foot pads / wheels / gripper wear", "末端足垫/履带/麦轮/抓手磨损", ">= 50% remaining wear life for Grade A (<30% requires replacement note)", "core", False),
    ("NJ-06", "structural", "外观与机械结构", "External harness & cable jackets", "外部线束与接口护套", "No split insulation, crushed jackets, or exposed copper", "core", False),
    ("NJ-07", "structural", "外观与机械结构", "Original accessories & flight case", "原厂配件与包装完整性", "Catalog controller, OEM charger, E-stop box, and flight case status", "cosmetic", False),
    # 2. Actuators (NJ-08 .. NJ-15)
    ("NJ-08", "actuators", "核心关节与伺服动力系统", "All DoF actuators online at boot", "上电自检关节全列表在线", "100% CAN/EtherCAT actuator nodes online with zero fault codes", "veto", False),
    ("NJ-09", "actuators", "核心关节与伺服动力系统", "Joint encoder zero-offset accuracy", "关节零点位置精度", "Deviation <= +-1.0 deg (manipulator arms <= +-0.1 deg)", "core", False),
    ("NJ-10", "actuators", "核心关节与伺服动力系统", "No-load full-range limit sweep", "空载全行程限位扫描", "Smooth traversal across soft/hard limits without binding", "veto", False),
    ("NJ-11", "actuators", "核心关节与伺服动力系统", "Gearbox backlash & play check", "关节减速器背隙/虚位测量", "Backlash within OEM factory tolerance; no clicking play", "core", False),
    ("NJ-12", "actuators", "核心关节与伺服动力系统", "Servo acoustic noise inspection", "伺服运转异响分贝检测", "No grinding/gear-skip noise; <= +5 dB above baseline at 50 cm", "veto", False),
    ("NJ-13", "actuators", "核心关节与伺服动力系统", "Symmetric phase-current consistency", "电流环与力矩输出一致性", "Left/right symmetric joint peak current delta <= 15%", "core", False),
    ("NJ-14", "actuators", "核心关节与伺服动力系统", "Electromagnetic brake hold test", "抱闸/电磁刹车锁止可靠性", "Instantaneous lock on E-stop cut-off without slow sag", "veto", False),
    ("NJ-15", "actuators", "核心关节与伺服动力系统", "15-min loaded thermal rise", "连续负载温升与散热检查", "Uniform thermal profile; no localized hot spots or thermal throttling", "core", False),
    # 3. Compute & Comms (NJ-16 .. NJ-22)
    ("NJ-16", "compute_comms", "电控、算力主板与通信链路", "Compute SKU & RAM/GPU parity", "主控/运算模块硬件核验", "CPU/Orin/RAM matches declared trim (AIR/PRO/EDU) with zero downgrade", "veto", False),
    ("NJ-17", "compute_comms", "电控、算力主板与通信链路", "Mainboard liquid/burn/bodge inspection", "主板进液/烧蚀/飞线排查", "Zero corrosion, burn marks, or unauthorized jumper wires", "veto", False),
    ("NJ-18", "compute_comms", "电控、算力主板与通信链路", "GbE, USB-C, HDMI & CAN/RS485 ports", "外设数据接口通断测试", "All standard I/O ports pass read/write & power delivery", "core", False),
    ("NJ-19", "compute_comms", "电控、算力主板与通信链路", "Wi-Fi / BLE / 4G-5G link stability", "Wi-Fi / 蓝牙 / 4G-5G 通信稳定性", "5-min 10 m telemetry & video link without drops or artifacting", "core", False),
    ("NJ-20", "compute_comms", "电控、算力主板与通信链路", "Hardware & remote E-Stop cutoff", "急停开关（E-Stop）与物理按键", "100% millisecond power cut & deterministic reset on chassis + remote", "veto", False),
    ("NJ-21", "compute_comms", "电控、算力主板与通信链路", "Mic array & speaker clarity", "语音阵列与扬声器交互", "Clean 3 m far-field pickup and distortion-free audio sweep", "core", False),
    ("NJ-22", "compute_comms", "电控、算力主板与通信链路", "Cooling fan & airflow duct health", "散热风扇与风道运行状态", "Normal PWM ramp under load; no bearing whine or dust blockage", "cosmetic", False),
    # 4. Sensors (NJ-23 .. NJ-29)
    ("NJ-23", "sensors", "激光雷达、深度视觉与多模态传感器", "LiDAR dome & 360-deg point cloud", "激光雷达（LiDAR）镜罩与点云质量", "No blind sectors or heavy stray noise; optical dome unoccluded", "veto", False),
    ("NJ-24", "sensors", "激光雷达、深度视觉与多模态传感器", "RGB-D alignment & depth accuracy", "深度相机（RGB-D）成像与深度精度", "Depth error <= +-2% at 1-3 m; zero dead pixels or lens fungus", "core", False),
    ("NJ-25", "sensors", "激光雷达、深度视觉与多模态传感器", "IMU 60 s static bias stability", "IMU 惯性测量单元零漂检测", "Stable static accel/gyro bias over 60 s with zero step jumps", "veto", False),
    ("NJ-26", "sensors", "激光雷达、深度视觉与多模态传感器", "Odometry & SLAM loop closure", "里程计与 SLAM 建图闭环", "Closed-loop map shows zero ghosting/tearing within OEM spec", "core", False),
    ("NJ-27", "sensors", "激光雷达、深度视觉与多模态传感器", "Cliff, ultrasonic & bumper sensors", "超声波/红外/防跌落/碰撞条传感器", "100% obstacle/drop-off trigger response", "core", False),
    ("NJ-28", "sensors", "激光雷达、深度视觉与多模态传感器", "Foot force / 6-axis wrench calibration", "足端力控/六维力传感器校准", "Linear load response and clean zeroing at no-load", "core", True),
    ("NJ-29", "sensors", "激光雷达、深度视觉与多模态传感器", "Dexterous hand / gripper actuation", "灵巧手/夹爪触觉与开合同步", "Smooth per-finger flexion & grip retention (NA if unequipped)", "core", True),
    # 5. Battery (NJ-30 .. NJ-35)
    ("NJ-30", "battery", "电池健康、循环寿命与充电安全", "Battery pack physical safety", "电池外壳物理安全核查", "Zero swelling, leakage, drop dents, or scorched terminals", "veto", False),
    ("NJ-31", "battery", "电池健康、循环寿命与充电安全", "BMS charge cycle count readout", "BMS 电池循环次数读取", "Logged faithfully (<=50 cycles S/A; >300 requires aging discount)", "core", False),
    ("NJ-32", "battery", "电池健康、循环寿命与充电安全", "BMS State of Health (SOH %)", "电池健康度（SOH）与满电容量", "SOH >= 85% optimal; 70-84% conditional; <70% reject/replace", "core", False),
    ("NJ-33", "battery", "电池健康、循环寿命与充电安全", "Per-cell voltage delta balance", "电芯单体压差一致性", "Max cell delta <= 50 mV under full and low charge states", "veto", False),
    ("NJ-34", "battery", "电池健康、循环寿命与充电安全", "OEM charger power & thermal curve", "原装充电器功率与温控测试", "20-min metered charge matches rated wattage without plug overheating", "core", False),
    ("NJ-35", "battery", "电池健康、循环寿命与充电安全", "15-min loaded discharge linearity", "高负载续航衰减实测", "Smooth voltage discharge curve with zero sudden drop-offs", "veto", False),
    # 6. Ownership & SDK2 (NJ-36 .. NJ-41)
    ("NJ-36", "ownership_sdk", "权属溯源、激活锁与 SDK/软件授权", "Three-way serial number parity", "三码合一核验", "Chassis nameplate SN == OS SN == invoice/box SN (100% match)", "veto", False),
    ("NJ-37", "ownership_sdk", "权属溯源、激活锁与 SDK/软件授权", "Official cloud/app unbinding verified", "官方账号与云端绑定解除", "Clean re-bind test succeeds; zero activation/rental/enterprise locks", "veto", False),
    ("NJ-38", "ownership_sdk", "权属溯源、激活锁与 SDK/软件授权", "Firmware & official OTA channel", "固件版本与官方升级通道", "Stock/verified firmware able to reach official update/recovery image", "core", False),
    ("NJ-39", "ownership_sdk", "权属溯源、激活锁与 SDK/软件授权", "EDU / SDK2 / ROS 2 access parity", "EDU / SDK / 二次开发权限验证", "Live DDS/SDK2 demo verified; AIR/PRO vs EDU tier matches listing", "core", False),
    ("NJ-40", "ownership_sdk", "权属溯源、激活锁与 SDK/软件授权", "Controller error log & runtime hours", "历史故障日志与黑匣子核查", "Exported error log & total hours free of major crash/water events", "core", False),
    ("NJ-41", "ownership_sdk", "权属溯源、激活锁与 SDK/软件授权", "Legal provenance & declassification", "来源合法性与非涉密核查", "Purchase proof / corporate disposal sheet + legal provenance signed", "veto", False),
    # 7. Dynamic & Burn-In (NJ-42 .. NJ-48)
    ("NJ-42", "dynamic_burnin", "实机动态负载与极端工况测试", "5x stand-sit / reset cycle", "标准起立/趴下/自复位循环", "5 consecutive cycles with zero jitter, leg collapse, or faults", "veto", False),
    ("NJ-43", "dynamic_burnin", "实机动态负载与极端工况测试", "5 m straight walk & yaw tracking", "直线行走与转向航向偏差", "Minimal lateral drift; responsive yaw steering", "core", False),
    ("NJ-44", "dynamic_burnin", "实机动态负载与极端工况测试", "10-15 deg ramp & bump traversal", "复杂地面/坡道通过性测试", "Stable gait & attitude compensation without slipping or falling", "core", False),
    ("NJ-45", "dynamic_burnin", "实机动态负载与极端工况测试", "5-min rated payload endurance", "额定负载承重运行测试", "No overload trip or chassis/arm sag under rated payload", "core", False),
    ("NJ-46", "dynamic_burnin", "实机动态负载与极端工况测试", "Gantry-tethered push recovery", "抗扰动/动态平衡恢复", "Prompt stepping recovery under controlled push disturbance", "core", False),
    ("NJ-47", "dynamic_burnin", "实机动态负载与极端工况测试", "30-min full-system burn-in run", "持续烤机稳定性（Burn-in）", "30 min continuous locomotion+sensors+comms with zero drops/overheat", "veto", False),
    ("NJ-48", "dynamic_burnin", "实机动态负载与极端工况测试", "Factory reset & tamper-seal QR", "出厂重置与验机封签溯源", "100% seller Wi-Fi/map/biometric wipe + tamper seal & QR report", "veto", False),
)

CHECKLIST_48: Tuple[InspectionItem, ...] = tuple(
    InspectionItem(
        code=row[0],
        dimension=row[1],
        dimension_zh=row[2],
        title=row[3],
        title_zh=row[4],
        threshold=row[5],
        weight=row[6],
        optional=row[7],
    )
    for row in _RAW_ITEMS
)

_BY_CODE: Dict[str, InspectionItem] = {item.code: item for item in CHECKLIST_48}


def get_check_item(code: str) -> InspectionItem:
    """Return an InspectionItem by code (e.g. 'NJ-36')."""
    if code not in _BY_CODE:
        raise KeyError(f"Unknown inspection code {code!r}")
    return _BY_CODE[code]
