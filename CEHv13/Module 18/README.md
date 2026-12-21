<div align="center">

![CEH v13 Module 18 Banner](../images/banners/module_18_banner.jpg)

# 🛡️ CEH v13 — Module 18: IoT and OT Hacking
### Phase 3 (Web, Wireless & Modern Tech) • Blueprint Domain 7 (10% | ~12 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-18%20of%2020-06b6d4?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-3%20%7C%20Web%20%26%20Modern-6366f1?style=for-the-badge)](../README.md#4-all-20-modules-index-notes-cards--pdfs)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%207-f59e0b?style=for-the-badge)](#exam-blueprint-snapshot)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>A clear, beginner-friendly study guide for CEH v13 Module 18 covering IoT architectures, the OWASP IoT Top 10, telemetry protocols, hardware and firmware review concepts, Operational Technology (OT/ICS) fundamentals, and the Purdue Model. It also summarizes historic industrial case lessons and safety-first OT defenses including Level 3.5 IDMZ segmentation, unidirectional Data Diodes, and passive monitoring.</b>
</p>

[🏠 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Part 1](./CEHv13%20-%20Module%2018%20-%20IoT%20and%20OT%20Hacking%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2018%20-%20IoT%20and%20OT%20Hacking%20Part%202.pdf) • [🗺️ Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 18 Is Really About**
> Regular IT systems guard **files and databases**. **IoT** (smart sensors, cameras, thermostats) and **OT** (power grids, water plants, factory lines) touch the **physical world**. Because downtime or bad commands can damage equipment or endanger lives, OT flips the CIA triad upside down into **AIC — Availability and Safety first, Integrity second, Confidentiality third**. Protecting these environments means isolating legacy controllers behind an **Industrial DMZ**, verifying firmware signatures, and watching traffic passively instead of running noisy scans.

## Exam Blueprint Snapshot

| Field | CEH v13 Exam Detail |
| :--- | :--- |
| **Blueprint Domain** | Domain 7 — Mobile, IoT & OT Hacking *(shared with Module 17)* |
| **Exam Weight** | `10%` (~12 Qs) on Knowledge Exam `312-50` *(125 MCQs total)* |
| **Practical Relevance** | Protocol recognition, firmware hygiene checks, and OT architecture zoning |
| **Top Focus Areas** | IoT protocols (MQTT/CoAP/Zigbee), UART/JTAG concepts, AIC vs. CIA, Purdue Model (0–5 + 3.5 IDMZ), Data Diodes |

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. IoT 3-Layer and 5-Layer Architecture](#1-iot-3-layer-and-5-layer-architecture)
- [2. OWASP IoT Top 10](#2-owasp-iot-top-10)
- [3. Key IoT Protocols](#3-key-iot-protocols)
- [4. Hardware and Firmware Analysis Concepts](#4-hardware-and-firmware-analysis-concepts)
- [5. OT and ICS Fundamentals (AIC vs CIA)](#5-ot-and-ics-fundamentals-aic-vs-cia)
- [6. The Purdue Model (Levels 0–5 and Level 3.5 IDMZ)](#6-the-purdue-model-levels-05-and-level-35-idmz)
- [7. Key OT Protocols](#7-key-ot-protocols)
- [8. Historic Cyber-Physical Case Lessons](#8-historic-cyber-physical-case-lessons)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

![CEH v13 Module 18 Quick-Revision Card](../images/cards/module_18_card.png)

---

## 1. IoT 3-Layer and 5-Layer Architecture

CEH v13 presents both the simplified **3-layer** model and the detailed **5-layer** reference model for IoT deployments.

```mermaid
flowchart TD
    subgraph Five["5-Layer IoT Architecture"]
        B["5. Business Layer (Analytics, Governance, ROI)"]
        A["4. Application Layer (Mobile Apps, Dashboards, APIs)"]
        M["3. Middleware / Processing Layer (Cloud Brokers, Storage)"]
        N["2. Network / Gateway Layer (Wi-Fi, BLE, Zigbee, LoRaWAN, 5G)"]
        P["1. Perception / Edge Layer (Sensors, Actuators, MCUs)"]
        B --> A --> M --> N --> P
    end
```

| 3-Layer Model | 5-Layer Equivalent | Primary Components | Key Security Concern |
| :--- | :--- | :--- | :--- |
| **Application Layer** | **Business + Application** | Mobile apps, web portals, cloud APIs, analytics | Broken API auth, excessive PII exposure, weak dashboards |
| **Network Layer** | **Middleware + Network / Gateway** | Gateways, brokers (MQTT), Wi-Fi, Zigbee, cellular | Unencrypted telemetry, weak pairing, rogue gateways |
| **Perception Layer** | **Perception / Edge** | Sensors, actuators, microcontrollers, PCB chips | Exposed debug pins, default passwords, physical tampering |

---

## 2. OWASP IoT Top 10

The **OWASP IoT Top 10 (2018)** captures the most common systemic weaknesses found in connected products.

| ID | Risk Category | Core Meaning | Primary Mitigation |
| :--- | :--- | :--- | :--- |
| **I1** | **Weak, Guessable, or Hardcoded Passwords** | Factory defaults or embedded vendor credentials | Unique per-device credentials and forced setup rotation |
| **I2** | **Insecure Network Services** | Unnecessary open management services on LAN/WAN | Disable unused ports and restrict exposure |
| **I3** | **Insecure Ecosystem Interfaces** | Weak web, API, cloud, or mobile companion apps | Strong auth, TLS, and API input validation |
| **I4** | **Lack of Secure Update Mechanism** | No signed OTA updates or unverified firmware images | Cryptographically signed, rollback-protected OTA |
| **I5** | **Use of Insecure or Outdated Components** | End-of-life embedded OS kernels and old libraries | SBOM tracking and lifecycle patch planning |
| **I6** | **Insufficient Privacy Protection** | Over-collected personal data stored or shared carelessly | Data minimization, consent, and encryption |
| **I7** | **Insecure Data Transfer and Storage** | Cleartext telemetry or unencrypted flash secrets | TLS/DTLS in transit and hardware-backed storage |
| **I8** | **Lack of Device Management** | No asset inventory, decommissioning, or fleet visibility | Centralized device lifecycle and monitoring |
| **I9** | **Insecure Default Settings** | Permissive ship-time configurations hard to lock down | Secure-by-default baselines |
| **I10** | **Lack of Physical Hardening** | Open debug headers, exposed flash, tamper-blind cases | Disable debug ports, lock fuses, tamper controls |

---

## 3. Key IoT Protocols

| Protocol | Transport / Default Port(s) | Typical Use Case | Security Highlight |
| :--- | :--- | :--- | :--- |
| **MQTT** | TCP `1883` (plaintext) / `8883` (TLS) | Lightweight publish-subscribe telemetry via broker | Supports wildcards (`+` single-level, `#` multi-level); require TLS, auth, and topic ACLs |
| **CoAP** | UDP `5683` (plaintext) / `5684` (DTLS) | REST-like messaging for constrained nodes | Mirrors HTTP verbs (`GET/POST/PUT/DELETE`); protect with DTLS |
| **AMQP** | TCP `5672` (plaintext) / `5671` (TLS) | Enterprise/cloud message queuing | Richer reliability and routing than MQTT; enforce TLS and broker RBAC |
| **Zigbee** | IEEE 802.15.4 (2.4 GHz / sub-GHz) | Smart home and sensor mesh networks | Legacy insecure key transport during pairing is a common risk |
| **Z-Wave** | Sub-1 GHz (~908 MHz US) | Home automation mesh (locks, lights) | Prefer **S2** security framework over legacy S0 pairing |
| **BLE** | 2.4 GHz (GATT profile) | Wearables, beacons, short-range setup | Avoid `Just Works` pairing for sensitive controls; enforce authenticated pairing |
| **LoRaWAN** | Sub-1 GHz LPWAN (license-free ISM) | Long-range, low-power agriculture/city sensors | Separates network and application session keys; safeguard root keys |

---

## 4. Hardware and Firmware Analysis Concepts

In authorized product security reviews, evaluators examine physical circuit boards and firmware images to verify that debug interfaces are locked and secrets are not embedded in plain text.

| Interface / Concept | Description | Why Reviewers Inspect It |
| :--- | :--- | :--- |
| **UART** | Asynchronous serial pins (`TX`, `RX`, `GND`, `VCC`); common baud rates include `9600`, `38400`, and `115200` | Unsecured boot/console headers can expose privileged device shells |
| **JTAG** | IEEE 1149.1 boundary-scan debug interface (`TDI`, `TDO`, `TCK`, `TMS`, `TRST`) | Allows CPU halting and internal memory access if left unlocked in production |
| **SWD** | Compact 2-pin ARM Serial Wire Debug interface (`SWDIO`, `SWCLK`) | Provides similar debug capabilities to JTAG with fewer board pins |
| **SPI / I2C Flash** | Low-level board buses connecting MCUs to external EEPROM/flash memory | Plaintext credentials, keys, or firmware stored off-chip increase offline exposure |
| **Firmware Unpacking (`Binwalk`)** | Signature-scanning concept used to inspect composite `.bin`/`.img` images (bootloader, kernel, SquashFS) | Identifies hardcoded secrets, outdated libraries, and weak default configs prior to release |
| **SDR / RF Inspection** | Software-Defined Radio passive capture across ISM bands | Verifies whether wireless IoT telemetry uses proper encryption, rolling codes, and replay resistance |

> [!NOTE]
> Production hardware should blow debug fuses, disable serial boot shells, remove test-header labels, and store keys inside tamper-resistant secure elements rather than readable external flash.

---

## 5. OT and ICS Fundamentals (AIC vs CIA)

Operational Technology (**OT**) and Industrial Control Systems (**ICS**) run physical infrastructure. Their operational constraints are fundamentally different from corporate IT.

| Dimension | Enterprise IT | Operational Technology (OT / ICS) |
| :--- | :--- | :--- |
| **Priority Triad** | **CIA** — Confidentiality, Integrity, Availability | **AIC** — **Availability** & Safety, Integrity, Confidentiality |
| **Primary Goal** | Protect data and business applications | Ensure **human safety**, physical reliability, and continuous uptime |
| **Asset Lifespan** | ~3–5 years | **15–30 years** |
| **Patching Cadence** | Weekly or monthly automated updates | Rare; tightly scheduled outage windows (often months to years apart) |
| **Scanning Tolerance** | Tolerates active vulnerability scanners | **Fragile** — aggressive active scans can crash legacy PLCs or trip processes |

### Core Industrial Components

- **PLC (Programmable Logic Controller):** Rugged controller reading sensors and driving actuators (pumps, valves, motors) via deterministic control logic.
- **RTU (Remote Terminal Unit):** Field controller connecting remote sites (e.g., pipelines, substations) back to central SCADA over radio or cellular links.
- **HMI (Human Machine Interface):** Operator touchscreen or console displaying live process states and alarms.
- **Historian:** Time-series database logging operational metrics for trend analysis and compliance (safely mirrored across the IDMZ).
- **Engineering Workstation (EWS):** Specialized station used to program, update, and maintain PLC logic—a high-value target requiring strict isolation.
- **SCADA (Supervisory Control and Data Acquisition):** Central supervisory platform coordinating geographically distributed sites and RTUs.
- **SIS (Safety Instrumented System):** Independent fail-safe layer designed to move a plant to a safe state if dangerous thresholds are exceeded.

---

## 6. The Purdue Model (Levels 0–5 and Level 3.5 IDMZ)

The **Purdue Enterprise Reference Architecture** segments IT and OT into strict trust zones. The single most tested boundary is **Level 3.5 — the Industrial DMZ (IDMZ)**, which forbids direct routing between corporate IT (Level 4) and plant operations (Level 3).

```mermaid
flowchart TD
    subgraph IT["Enterprise Zone (IT)"]
        L5["Level 5: Enterprise Network, Cloud and WAN"]
        L4["Level 4: Business Logistics (ERP, Email, Corporate IT)"]
    end

    subgraph DMZ["Buffer Boundary"]
        IDMZ["Level 3.5: Industrial DMZ (Jump Hosts, Historian Mirror, Patch Staging)"]
    end

    subgraph OT["Industrial Operations Zone (OT)"]
        L3["Level 3: Site Operations (Master Historian, Supervisory SCADA, EWS)"]
        L2["Level 2: Area Supervisory Control (HMIs, Control Room Consoles)"]
        L1["Level 1: Basic Control (PLCs, RTUs, IEDs, SIS)"]
        L0["Level 0: Physical Process (Sensors, Valves, Pumps, Motors)"]
    end

    L5 --- L4
    L4 --- IDMZ
    IDMZ --- L3
    L3 --- L2
    L2 --- L1
    L1 --- L0
```

---

## 7. Key OT Protocols

Many legacy OT protocols were engineered for deterministic speed on isolated serial lines—**not** hostile IP networks—so they historically lacked encryption and authentication.

| Protocol | Default Port(s) | Typical Sector / Vendor | Security Profile |
| :--- | :--- | :--- | :--- |
| **Modbus TCP** | TCP `502` | General industrial automation | No native auth or encryption; separates read/write functions for coils and registers |
| **DNP3** | TCP/UDP `20000` | Electric and water utilities (North America) | Legacy cleartext; modern deployments adopt Secure Authentication extensions |
| **S7comm** | TCP `102` | Siemens S7 PLC environments | Proprietary automation protocol; rely on strict zoning and modern protected variants |
| **BACnet** | UDP `47808` | Building automation (HVAC, elevators, doors) | Historically unauthenticated; modern deployments introduce BACnet/SC (TLS) |
| **OPC UA** | TCP `4840` | Cross-vendor industrial data exchange | Supports certificate-based auth, signing, and encryption when properly configured |
| **EtherNet/IP** | TCP `44818` / UDP `2222` | Factory automation (CIP over Ethernet) | Historically cleartext; CIP Security adds TLS/DTLS protection |

---

## 8. Historic Cyber-Physical Case Lessons

| Incident | Sector Affected | Core Engineering Lesson |
| :--- | :--- | :--- |
| **Stuxnet** | Industrial enrichment facility (PLCs & centrifuges) | Air gaps alone are insufficient; removable media, compromised engineering workflows, and falsified operator telemetry require independent safety monitoring |
| **Ukraine Power Grid** | Electric distribution substations | Remote access security, MFA, hardened operator workstations, and manual fallback readiness are essential when automated breakers are disrupted |
| **TRITON / TRISIS** | Petrochemical **Safety Instrumented System (SIS)** | Never assume safety systems are unreachable; physically segregate SIS from standard control networks and protect key-switch operational modes |

---

## CEH v13 AI Perspective

- **AI for Defenders:** Passive OT analytics increasingly use baseline anomaly detection to spot rare protocol deviations, unexpected engineering changes, or unusual east-west controller chatter without touching fragile PLCs.
- **AI Risks in IoT/OT:** Fleet-scale consumer IoT devices remain tempting targets for automated botnet discovery, so asset visibility and secure-by-default onboarding matter more than ever.

---

## Defense, Hardening & Detection Engineering

OT/IoT defense prioritizes **isolation and prevention**, **firmware and credential integrity**, and **passive visibility**.

| Defense Pillar | Concrete Control |
| :--- | :--- |
| **Zones & Conduits** | Enforce strict **Purdue Model** firewalls and route all IT↔OT transfers through **Level 3.5 IDMZ** jump hosts and brokers |
| **Unidirectional Data Diodes** | Hardware optical gateways allowing physical **one-way flow** (OT → IT for Historian telemetry), blocking inbound wire-level return paths |
| **Passive OT IDS** | Mirror switch traffic via **SPAN/TAP** into passive sensors (**Zeek**, **Nozomi Networks**, **Claroty**, **Dragos**) instead of active scanning |
| **Signed Secure Boot & OTA** | Require hardware-rooted **Secure Boot** and cryptographically signed firmware updates to prevent tampered images |
| **Credential & Port Hygiene** | Replace default vendor passwords, disable unused services and PCB debug headers, and enforce MFA on IT/IDMZ access |
| **Safe Change Windows** | Test patches offline on staging hardware, back up PLC logic offline, and execute changes only inside approved maintenance windows |

---

## High-Yield Exam Traps & Quick Distinctions

| Trap / Pair | Quick Distinction |
| :--- | :--- |
| **IT vs. OT Triad** | IT = **CIA** (Confidentiality first); OT = **AIC** (**Availability & Safety** first). |
| **Purdue Level 3.5** | The **Industrial DMZ (IDMZ)** separating enterprise IT (Level 4) from plant operations (Level 3). |
| **Data Diode vs. Firewall** | A firewall enforces *software rules* bidirectionally; a **Data Diode** enforces *one-way physics* (zero return channel). |
| **MQTT Ports & Wildcards** | `1883` = plaintext, `8883` = TLS; `+` matches *one topic level*, `#` matches *all sub-levels*. |
| **Modbus TCP Port** | TCP **`502`** — lacks built-in authentication or encryption. |
| **UART vs. JTAG** | **UART** = serial console (`TX/RX/GND/VCC`); **JTAG** = CPU/boundary-scan debugging (`TDI/TDO/TCK/TMS/TRST`). |
| **Active vs. Passive OT Discovery** | Prefer **passive TAP/SPAN monitoring**; aggressive active scanning can halt legacy PLCs. |

---

## Practice Check (3 Original 312-50-Style Questions)

**Q1.** A utility company wants real-time Historian data visible to corporate analysts on the business network while physically preventing any inbound network traffic from reaching the plant network. Which control best satisfies this requirement?
- A. Aggressive nightly active port scans
- B. Unidirectional Security Gateway (Data Diode)
- C. Direct site-to-site routing between Level 4 and Level 1
- D. Unencrypted MQTT on TCP port 1883

<details>
<summary>Conceptual Walkthrough</summary>

A Data Diode uses optical hardware (one-way transmit and receive optics with no return path) to allow telemetry to flow strictly from OT toward IT. Unlike software-configured firewalls, it physically prevents inbound network traffic from crossing back into the control environment.

</details>

**Q2.** Why are standard active vulnerability scanners typically avoided inside live production OT environments containing legacy PLCs?
- A. Legacy PLCs only speak HTTPS on port 443
- B. Malformed or high-rate probe packets can crash fragile controllers and disrupt physical safety
- C. Active scanners automatically patch firmware without approval
- D. OT networks always prioritize Confidentiality over Availability

<details>
<summary>Conceptual Walkthrough</summary>

Operational Technology prioritizes Availability and human safety (AIC) over Confidentiality. Many legacy controllers have limited network stacks designed for deterministic polling and can freeze or fault when exposed to unexpected probe traffic, so passive monitoring via TAP/SPAN is preferred.

</details>

**Q3.** Which MQTT feature allows a subscriber to match every sub-topic beneath a broker hierarchy when topic access controls (ACLs) are missing?
- A. The `+` single-level wildcard
- B. The `#` multi-level wildcard
- C. UDP port 5683
- D. TCP port 502

<details>
<summary>Conceptual Walkthrough</summary>

In MQTT topic filtering, `+` matches exactly one hierarchy level whereas `#` matches all nested sub-levels beneath a topic path (or the entire broker if unauthenticated and unscoped). Strong authentication, TLS on port 8883, and least-privilege topic ACLs prevent unintended broad subscriptions.

</details>

---

## Related Repository Resources

- [STUXNET Forensic Case Study Solution](../../Case%20Study%20Solutions/stuxnet-solution-report.md)
- [CEH v13 Exam Pattern & Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
- [CEH v13 Module Hub](../README.md)

---

<div align="center">

[⬅️ Previous: Module 17 — Hacking Mobile Platforms](../Module%2017/README.md) • [🏠 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [Next: Module 19 — Cloud Computing ➡️](../Module%2019/README.md)

</div>
