# Unitree Used Inspection CLI（二手机器人 48 项实机验机校验工具 `NJ-01..NJ-48`）

[![License: MIT](https://img.shields.io/badge/License-MIT-2563EB?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-0D9488?style=flat-square)](#安装)
[![Tests](https://img.shields.io/badge/Tests-7_Passing_(pytest)-10B981?style=flat-square)](tests/test_inspection_cli.py)
[![48-Pt Standard](https://img.shields.io/badge/Protocol-NJ--01_to_NJ--48-0F172A?style=flat-square)](https://robotandpet.com/guides/48-point-video-inspection.html)
[![HF Benchmark](https://img.shields.io/badge/Hugging_Face-48--Pt_Valuation_Bench-F59E0B?style=flat-square)](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench)

> [English](README.md) | **简体中文**

**面向二手宇树（G1 / H2-X / R1 / Go2 / As2 / B2）及多品牌具身机器人的零依赖 48 项实机验机校验与报告 CLI（覆盖 `NJ-01` 至 `NJ-48` 7 大维度、18 项一票否决硬门控、BMS 电池 SOH/压差、云端解绑、SDK2 授权与 30 分钟烤机验收）。**

![Unitree Used Inspection Pipeline](docs/pipeline.svg)

---

## 权威标准与配套生态

- **机复宝 48 项实机铭牌视频验机标准**：[中文指南 (`robotandpet.com/guides/48-point-video-inspection.html`)](https://robotandpet.com/guides/48-point-video-inspection.html) · [机复宝行情主站](https://robotandpet.com/)
- **Hugging Face 开放估值基准数据集**：[`zbr/used-embodied-robot-valuation-48pt-bench`](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench)（212 款行情区间 + 完整 48 项验机字段）
- **2026 宇树选型与工程问答中心**：[鼓马机器人问答中心 (`lllrobots.com/guides/`)](https://www.lllrobots.com/guides/) · [买租 ROI 计算器 (`goomrobot.com`)](https://goomrobot.com/)
- **配套开源工具**：[`humanoid-daq-audit`](https://github.com/guma-robots/humanoid-daq-audit)（具身数采质检） · [`awesome-unitree-robotics`](https://github.com/guma-robots/awesome-unitree-robotics)（`v1.1.0` 全栈索引）

---

## 安装

仅需 **Python 3.10+ 标准库（零第三方依赖）**：

```bash
git clone https://github.com/guma-robots/unitree-used-inspection-cli.git
cd unitree-used-inspection-cli
pip install -e .
```

---

## 快速开始

```bash
# 1. 查看全部 48 项验机标准（或仅筛选 18 项一票否决 veto 门控）
unitree-used-inspect list-checks
unitree-used-inspect list-checks --weight veto

# 2. 生成空白 48 项验机 JSON 模板
unitree-used-inspect init-template --model "Unitree G1 EDU" --unit-id G1-LAB-01 --out ./g1_check.json

# 3. 校验验机记录并输出 JSON / Markdown / HTML5 SVG 证书报告
unitree-used-inspect audit examples/sample_g1_edu_pass.json \
  --json ./pass_report.json \
  --md ./pass_report.md \
  --html ./pass_report.html

# 严格门控：若触发一票否决（如未解绑、BMS SOH < 70%、SDK2 假冒 EDU），退出码返回 2
unitree-used-inspect audit examples/sample_go2_fail_locked.json --strict
```

## 安全提示

对二手机器人执行动态负载与 30 分钟烤机（`NJ-42`..`NJ-47`）前，人形机型务必悬挂承重龙门架保护并确认有线急停开关（`NJ-20`）可用；交付前必须完成卖家 Wi-Fi/地图/人脸语音数据 100% 清空脱敏（`NJ-48`）。

## 开源协议

基于 [MIT License](LICENSE) 开源，由 [GUMA Robots Engineering](https://github.com/guma-robots) 维护。
