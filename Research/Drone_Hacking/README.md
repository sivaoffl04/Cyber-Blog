<div align="center">

# 🚁 Drone Hacking & UAV Cybersecurity

### From Fundamentals to Professional Vulnerability Research & Counter-UAS Engineering

[![Level](https://img.shields.io/badge/Level-Fundamentals%20to%20Professional-0078D4?style=for-the-badge&logo=target)](./01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md)
[![Focus](https://img.shields.io/badge/Focus-UAS%20%7C%20RF%20%7C%20Firmware%20%7C%20C--UAS-orange?style=for-the-badge&logo=shield)](./01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md)
[![Advisories](https://img.shields.io/badge/CISA-ICSA--26--090--02-red?style=for-the-badge&logo=securityscorecard)](./01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md#4-notable-real-world-research-incidents--cves-2011-2026)
[![Standards](https://img.shields.io/badge/Standards-DO--326A%20%7C%20ASTM%20F3411%20%7C%20DGCA-10b981?style=for-the-badge&logo=checkmarx)](./01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md#global-cybersecurity--airworthiness-standards-matrix)

<p align="center">
  <a href="./01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md"><b>📖 Fundamentals Report</b></a> •
  <a href="./02_CVEs/Drone_CVE_and_Advisory_Catalog.md"><b>🛡️ CVE &amp; Advisory Catalog (2019–2026)</b></a> •
  <a href="./03_Tools/Drone_Security_Tools_Catalog.md"><b>🛠️ Security Tools Catalog</b></a>
</p>

</div>

---

> [!IMPORTANT]
> **Responsible Research & Legal Notice:** This module is strictly educational and defensive. All testing concepts assume **authorized lab environments** (PX4/ArduPilot SITL simulation, receive-only passive SDR observation, cabled RF attenuation, Faraday shielding, or explicit written permission). Unauthorized RF jamming, GNSS spoofing, wireless disruption, or interference with airspace is illegal.

---

## 📚 Module Documents

| Folder | Document | Description | Coverage |
| :--- | :--- | :--- | :--- |
| `01_Fundamentals/` | [**Fundamentals of Drone Hacking & UAV Security**](./01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md) | Complete end-to-end deep research report spanning UAS architecture, protocol anatomy, cyber-physical sensor attacks, embedded firmware archaeology, fuzzing frameworks, 2011–2026 incidents & CVEs, Counter-UAS (C-UAS), defense-in-depth hardening, global regulations, and a 4-stage learning roadmap. | **Part I – Part IX + 15 Primary References** |
| `02_CVEs/` | [**CVE & Advisory Catalog (2019–2026)**](./02_CVEs/Drone_CVE_and_Advisory_Catalog.md) | Verified public CVEs, GHSAs, and CISA advisories across MAVLink, PX4 Autopilot, ArduPilot, DJI/AeroScope, Parrot, Yuneec, Autel, Holy Stone, and ROS 2 / DDS middleware—with CVSS, CWEs, affected/fixed versions, and remediation priorities. | **56 Unique CVEs • 6 Ecosystems** |
| `03_Tools/` | [**Drone Security Tools Catalog**](./03_Tools/Drone_Security_Tools_Catalog.md) | Curated open-source, diagnostic, simulation, passive RF/SDR, Remote ID, firmware RE, hardware debugging, fuzzing, ROS 2 security, mobile/API auditing, and threat-intel tools for authorized labs and defensive research. | **10 Domains • Authorized Labs** |

*Planned track slots: `04_Labs/` (SITL / Damn Vulnerable Drone notes), `05_Counter_UAS/` (C-UAS deep dive), and `images/` (visual assets per `CONTRIBUTING.md`).*

---

## 🗺️ What You Will Learn

- **UAS System Architecture:** Air, Ground, Space/Environment, and Cloud/UTM segments across STM32/RTOS flight controllers, Linux/ROS 2 companion computers, ESCs, BMS, and RF links.
- **9-Layer Attack Surface Taxonomy:** Physical/hardware debug pads, bootloaders & RTOS firmware, internal buses, RF physical layer, telemetry protocols, sensors & perception AI, middleware, GCS/mobile/cloud, and supply chain.
- **Protocol Deep Dives:** MAVLink 2 frame & 13-byte signature trailer, RC control links (ExpressLRS, TBS Crossfire, FrSky ACCST/ACCESS, Spektrum DSMX), DJI DroneID vs. ASTM F3411 Remote ID, DroneCAN vs. OpenCyphal, and ROS 2 vs. SROS2.
- **Cyber-Physical Sensor Security:** GNSS spoofing, MEMS IMU acoustic resonance, optical flow manipulation, LiDAR dazzle/illusion, and physical adversarial ML patches.
- **Vulnerability Research & Real-World CVEs:** Firmware acquisition/RE pipeline, `SAVIOR`, `RVFuzzer`, `PGFuzz`, DUML generational fuzzing, and landmark incidents/advisories from 2011 through 2026 (`CVE-2025-15150`, `CVE-2026-1579` / `ICSA-26-090-02`, `CVE-2026-32709`, `CVE-2026-32724`, `CVE-2026-32743`).
- **Counter-UAS & Defense-in-Depth:** Multi-modal DTI (passive RF, radar, EO/IR, acoustic), soft-kill vs. hard-kill effectors, fiber-optic tethered FPV & edge-AI shifts, hardening checklists, DO-326A/ED-202A, EASA SORA, NDAA/Blue UAS, and India's DGCA Drone Rules 2021 / DigitalSky / NPNT.
- **Safe Lab Roadmap:** Four-stage progression from electronics & simulation basics to professional research, CVE hunting, and C-UAS assessments.

---

<div align="center">

[⬅️ Back to Research Hub](../README.md) · [🏠 Back to Cyber-Blog Root](../../README.md)

</div>
