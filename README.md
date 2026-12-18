# Unitree Used Inspection CLI (`NJ-01..NJ-48`)

<!-- JIFUBAO_TOP_DESK:START -->
> **Overseas New Unitree / Event Rental (EXW-DDP, custom quote · `400-160-6010`)**: [**Wholesale Quote**](https://www.lllrobots.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top15&utm_campaign=unitree-used-inspection-cli) | [**Event Rental**](https://www.lllrobots.com/en/services/robot-rental.html?utm_source=github&utm_medium=readme_top15&utm_campaign=unitree-used-inspection-cli) *(H1-2/H2/H2-X for research & static display only; stage choreography uses G1/R1)*
> **48-Pt Inspected Used Unitree Export (`400-110-1606`)**: [**JiFuBao (`robotandpet.com`)**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top15&utm_campaign=unitree-used-inspection-cli) — live Shanghai bench-test video & battery health logs
> **Custom Enterprise Dev & Shanghai Tech Tour**: [**Used Fleet Commissioning & Custom Integration Dev**](https://www.lllrobots.com/cases.html?utm_source=github&utm_medium=readme_top15&utm_campaign=unitree-used-inspection-cli) | [**Book Shanghai Showroom / Overseas Tech Tour**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top15&utm_campaign=unitree-used-inspection-cli)
<!-- JIFUBAO_TOP_DESK:END -->

<!-- R48_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://robotandpet.com/api/v1/assets/real-shots/g1-edu-hz-head.webp" alt="Unitree G1 EDU 48-point pre-owned bench check"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-used-inspection-cli">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://robotandpet.com/api/v1/assets/real-shots/b2-hz-front.webp" alt="Unitree B2 48-point pre-owned inspection hardware"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-used-inspection-cli">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-used-inspection-cli">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>git clone https://github.com/guma-robots/unitree-used-inspection-cli.git && cd unitree-used-inspection-cli && python3 -m unittest discover -s tests</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-used-inspection-cli"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-used-inspection-cli"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-used-inspection-cli"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-used-inspection-cli"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R48_2026_VISUAL_HERO:END -->

[![License: MIT](https://img.shields.io/badge/License-MIT-2563EB?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-0D9488?style=flat-square)](#installation)
[![Tests](https://img.shields.io/badge/Tests-7_Passing_(pytest)-10B981?style=flat-square)](tests/test_inspection_cli.py)
[![48-Pt Standard](https://img.shields.io/badge/Protocol-NJ--01_to_NJ--48-0F172A?style=flat-square)](https://robotandpet.com/en/guides/48-point-video-inspection.html)
[![HF Benchmark](https://img.shields.io/badge/Hugging_Face-48--Pt_Valuation_Bench-F59E0B?style=flat-square)](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench)

> **English** | [简体中文](README_zh.md)

**Zero-dependency Python CLI for validating pre-owned Unitree & embodied robots (`G1`, `H2-X`, `R1`, `Go2`, `As2`, `B2`) against the 7-dimension, 48-point hardware, BMS battery, cloud-unbinding, SDK2 tier, and 30-minute burn-in acceptance standard (`NJ-01` to `NJ-48`).**

> **⚡ 1-Line 30-Second Quickstart**: `pip install git+https://github.com/guma-robots/unitree-used-inspection-cli.git && unitree-used-inspect list-checks --weight veto`  
> **⭐ Star this repo** if it helped you check a used G1/Go2/B2 before buying · **💬 [Inspection Q&A](https://github.com/guma-robots/unitree-used-inspection-cli/discussions)** · **🧮 [Live TCO & 48-Pt Calculator (`HF Space`)](https://huggingface.co/spaces/zbr/unitree-used-tco-48pt-calculator)** · **📦 [Hardware Quote (`EXW/FOB/DDP`)](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-inspection-cli)**

![Unitree Used Inspection Terminal Output](docs/terminal_preview.svg)

```mermaid
flowchart LR
    A[48-Pt JSON Input] --> B[Veto Gate Screener]
    B --> C[BMS SOH & Cell Delta]
    B --> D[Cloud Unbind & SDK2 Tier]
    B --> E[30-Min Burn-In Checks]
    C & D & E --> F[JSON / Markdown / HTML5 Report]
```

![Unitree Used Inspection Pipeline](docs/pipeline.svg)

---

## Live References & Companion Tools

- **Interactive Browser Calculator (Zero Login)**: [`zbr/unitree-used-tco-48pt-calculator` on Hugging Face Spaces](https://huggingface.co/spaces/zbr/unitree-used-tco-48pt-calculator) (used vs new price bands + 48-pt self-check)
- **Official 48-Point Video & Nameplate Standard**: [JiFuBao (`robotandpet.com/en/guides/48-point-video-inspection.html`)](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-inspection-cli) · [Live Valuation Marketplace](https://robotandpet.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-inspection-cli)
- **Open Hugging Face Dataset**: [`zbr/used-embodied-robot-valuation-48pt-bench`](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench) (212-model valuation bands + full `NJ-01..NJ-48` schema)
- **2026 Buyer & Engineering Guides**: [GUMA Robots Guides (`lllrobots.com/en/guides/`)](https://www.lllrobots.com/en/guides/?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-inspection-cli) · [Hardware Quote (`EXW/FOB/DDP`)](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-inspection-cli) · [2026 TCO Calculator (`goomrobot.com`)](https://goomrobot.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-inspection-cli)
- **Companion CLI Tools**: [`unitree-cyclonedds-doctor`](https://github.com/guma-robots/unitree-cyclonedds-doctor) (10s ROS 2 / CycloneDDS doctor) · [`humanoid-daq-audit`](https://github.com/guma-robots/humanoid-daq-audit) (Episode QA) · [`awesome-unitree-robotics`](https://github.com/guma-robots/awesome-unitree-robotics) (`v1.1.0` Index)

---

## Installation

Requires **Python 3.10+ only (zero third-party dependencies)**:

```bash
git clone https://github.com/guma-robots/unitree-used-inspection-cli.git
cd unitree-used-inspection-cli
pip install -e .
```

---

## Quickstart

### 1. List all 48 checkpoints (`NJ-01..NJ-48`) or filter 18 veto gates

```bash
unitree-used-inspect list-checks
unitree-used-inspect list-checks --weight veto
```

### 2. Generate a blank 48-point inspection template or audit the bundled examples

```bash
unitree-used-inspect init-template --model "Unitree G1 EDU" --unit-id G1-LAB-01 --out ./g1_check.json

unitree-used-inspect audit examples/sample_g1_edu_pass.json \
  --json ./pass_report.json \
  --md ./pass_report.md \
  --html ./pass_report.html

# Enforce fail-closed CI / procurement gating (exits 2 on REJECT)
unitree-used-inspect audit examples/sample_go2_fail_locked.json --strict
```

Example output on `examples/sample_go2_fail_locked.json`:

```text
48-Pt Audit [GO2-LOCKED-FAIL-002 | Unitree Go2 PRO]: verdict=REJECT grade=REJECT score=55/100 coverage=48/48 findings=7
  - [VETO] NJ-33 (battery): NJ-33 (Per-cell voltage delta balance) FAILED (Max cell delta <= 50 mV under full and low charge states)
  - [VETO] NJ-37 (ownership_sdk): NJ-37 (Official cloud/app unbinding verified) FAILED (Clean re-bind test succeeds; zero activation/rental/enterprise locks)
  - [VETO] NJ-36 (ownership_sdk): Real-machine nameplate + handwritten date video verification failed or missing
  - [VETO] NJ-37 (ownership_sdk): Official app/cloud binding not cleared (activation/rental lock risk)
  - [VETO] NJ-39 (ownership_sdk): SDK2 tier mismatch: declared='edu_open' vs observed='basic_only'
  - [VETO] NJ-32 (battery): BMS SOH 66.5% < 70.0% minimum threshold (battery swap required)
  - [VETO] NJ-33 (battery): Battery cell delta 84.0 mV > 50.0 mV threshold
```

---

## What the 7 Dimensions Cover (`NJ-01`..`NJ-48`)

| Dimension | Codes | Key Veto Gates & Quantitative Bounds |
|---|---|---|
| **1. Exterior & Structural** | `NJ-01`..`NJ-07` | Frame symmetry `<= 2.0 mm`, zero tamper/stripped fasteners |
| **2. Actuators & Powertrain** | `NJ-08`..`NJ-15` | 100% CAN/EtherCAT joints online, brake hold, `<= 15%` symmetric current delta, zero-offset `<= +-1.0 deg` |
| **3. Compute & Comms** | `NJ-16`..`NJ-22` | Orin/CPU trim parity (`AIR`/`PRO`/`EDU`), zero liquid/bodge wires, wired + remote E-stop cutoff |
| **4. LiDAR, RGB-D & Sensors** | `NJ-23`..`NJ-29` | 360-deg LiDAR point cloud, IMU 60 s bias stability, RGB-D `<= +-2%`, optional gripper/hand checks |
| **5. BMS Battery & Charging** | `NJ-30`..`NJ-35` | `SOH >= 85%` (`< 70%` veto), cell voltage delta `<= 50 mV`, smooth 15-min loaded discharge |
| **6. Ownership & SDK2 Tier** | `NJ-36`..`NJ-41` | 3-way SN parity + date-paper video, official cloud unbind, live DDS/SDK2 tier check, error-log review |
| **7. Dynamic & 30-Min Burn-In** | `NJ-42`..`NJ-48` | 5x stand-sit cycle, 30-min full-load burn-in, seller data wipe + tamper-seal QR |

---

## Safety & Disclaimer

Before running dynamic tests (`NJ-42`..`NJ-47`) on pre-owned humanoid units (`G1`, `H1`, `H2`, `R1`), always suspend the robot from a load-rated overhead gantry, verify the wired hardware E-stop (`NJ-20`), and clear residual seller Wi-Fi/map/biometric data (`NJ-48`).

## License

Released under the [MIT License](LICENSE). Maintained by [GUMA Robots Engineering](https://github.com/guma-robots).

## Inspection Standard Owner

Maintained alongside **JiFuBao** (Guangzhou Xiawa Technology Co., Ltd. / 广州夏蛙科技有限公司 · https://robotandpet.com/ · 400-110-1606) and **GUMA Robots** (Shanghai GUMA Robotics Co., Ltd. / 上海鼓马机器人有限公司 · https://www.lllrobots.com/ · 400-160-6010).

<!-- GUMA-R1-SELFTEST-MATRIX:BEGIN -->
## Unitree R1 / R1-A / G1 / Go2 Selection & SDK2 / ROS 2 Self-Check (EN / 中文 / 한국어 / 日本語)

| Model / Trim | Primary Use | `unitree_sdk2py` Low-Level & NIC Check | Export & Used Audit Gate |
|---|---|---|---|
| **R1 AIR / Basic / EDU / R1-A5 / R1-A7** | Lightweight humanoid research, lab teaching, fleet demo | Verify EDU/developer SKU for low-level joint control; pin wired NIC on `192.168.123.x/24` | UN38.3 air-pack summary (`<=30% SOC`), KC / CE batch docs ([R1 Spec & Quote](https://www.lllrobots.com/products/r1-7a.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli)) |
| **G1 / G1 EDU (23/29-DoF)** | Whole-body teleop, VLA DAQ, Isaac Lab Sim2Real | `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp` + `ROS_AUTOMATIC_DISCOVERY_RANGE=SUBNET` + `Domain 0` hardware vs `Domain 1` sim | Verify wrist/ankle zeroing & `humanoid-daq-audit` 50 Hz sync before rollout ([Contact / Quote](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli)) |
| **Go2 Air / Pro vs Go2 EDU / B2** | Quadruped patrol, industrial inspection, navigation | Only **EDU / B2** expose full wired Orin/PC `sdk2` torque control; avoid Wi-Fi AP (`192.168.12.x`) + RJ45 dual-link split-brain | Mandatory cloud unbinding + BMS SOH `>=88%` (`<=30 mV` delta) via [48-Pt Used Guide](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli) |

- **EN (Global Export & Pre-Owned Audit)**: Run `unitree-cyclonedds-doctor diagnose --robot g1` before field bringup. New EXW/FOB/DDP fleet quotes: [GUMA Robots (`lllrobots.com` · 400-160-6010)](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli); 48-point verified used valuation: [JiFuBao / Guangzhou Xiawa Tech (`robotandpet.com` · 400-110-1606)](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli).
- **中文（新机渠道拿货与二手 48 项验机）**：买新机/批量控标与 R1/G1 选型看 [宇树 R1 系列参数与报价](https://www.lllrobots.com/products/r1-7a.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli)（上海鼓马机器人 `400-160-6010`）；查二手 G1/Go2 云端解绑、BMS 压差与 212 款残值看 [机复宝 48 项验机指南](https://robotandpet.com/guides/?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli)（广州夏蛙科技 `400-110-1606`）。
- **한국어 (유니트리 R1 / G1 대량 수입 & KC·UN38.3 안내)**: 100대 단위 R1 AIR/EDU 도매 견적, KC 인증 서류 지원 및 EDU SDK2 확인은 [GUMA Robots 한국어 안내](https://www.lllrobots.com/ko/products.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli) 및 [중고 48항목 검수 가이드](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli)를 참고하세요.
- **日本語 (Unitree R1 / G1 / Go2 調達・SDK2 事前確認)**: EDU/通常版の SDK2 制御可否、UN38.3 航空輸送書類および 48 項目中古点検は [GUMA Robots お問い合わせ](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli) と [JiFuBao 中古点検ガイド](https://robotandpet.com/guides/?utm_source=github&utm_medium=r1_matrix&utm_campaign=unitree-used-inspection-cli) をご確認ください。
<!-- GUMA-R1-SELFTEST-MATRIX:END -->

<!-- GUMA-DOCS-CROSSLINK:BEGIN -->
## Field Troubleshooting & Open-Source Companion Docs

- **G1 EDU SDK2 DDS Timeout & Silent `rt/lowstate` Fixes**: https://guma-robots.github.io/docs/g1-edu-sdk2-dds-timeout/
- **Go2 Wi-Fi/AP vs Wired Ethernet SDK2 Routing Conflicts**: https://guma-robots.github.io/docs/go2-wifi-ap-vs-ethernet-sdk2/
- **ROS 2 & CycloneDDS 6-Trap Error Reference**: https://guma-robots.github.io/docs/cyclonedds-errors/
- **48-Point Pre-Owned Unitree Inspection (`NJ-01..NJ-48`)**: https://guma-robots.github.io/docs/48-point-used-inspection/
- **Interactive Developer Hub**: https://guma-robots.github.io/
- **Hugging Face Sim2Real Preflight Bench**: https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench
- **Hardware Quote / Lab Support**: https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_crosslink&utm_campaign=unitree-used-inspection-cli
<!-- GUMA-DOCS-CROSSLINK:END -->
