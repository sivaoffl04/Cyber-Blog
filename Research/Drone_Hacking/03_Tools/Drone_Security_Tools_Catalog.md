<div align="center">

# Drone & UAV Security Tools Catalog (Authorized Lab & Defense)

### Simulation • Protocol Analysis • Remote ID • Passive RF/SDR • Firmware RE • Hardware Debug • Fuzzing • ROS 2 Security

[![Track](https://img.shields.io/badge/Track-Drone%20Hacking%20Research-0f172a?style=for-the-badge&logo=github)](../README.md)
[![Categories](https://img.shields.io/badge/Categories-10%20Domains-0078D4?style=for-the-badge&logo=toolbox)](#table-of-contents)
[![CVE Catalog](https://img.shields.io/badge/Companion-CVE%20%26%20Advisory%20Catalog-red?style=for-the-badge&logo=securityscorecard)](../02_CVEs/Drone_CVE_and_Advisory_Catalog.md)
[![Scope](https://img.shields.io/badge/Scope-Authorized%20Labs%20%26%20Defense-10b981?style=for-the-badge&logo=shield)](#safe-lab-workflow--legal-guardrails)

</div>

---

> [!IMPORTANT]
> **Authorized-Use & Safety Policy:** This catalog intentionally focuses on **open-source, defensive, diagnostic, simulation, reverse-engineering, and authorized security-assessment tools**—excluding weaponized exploit kits and jamming scripts. Always test inside **software simulation (SITL), receive-only passive SDR observation, cabled RF with inline attenuators, certified Faraday cages**, or on aircraft you own with explicit written authorization.

---

## Table of Contents

- [Safe Lab Workflow & Legal Guardrails](#safe-lab-workflow--legal-guardrails)
- [1. Simulation, Autopilots & Vulnerable Training Labs](#1-simulation-autopilots--vulnerable-training-labs)
- [2. MAVLink & Telemetry Protocol Analysis](#2-mavlink--telemetry-protocol-analysis)
- [3. Remote ID & Broadcast Monitoring](#3-remote-id--broadcast-monitoring)
- [4. Wireless, Passive RF & SDR Analysis](#4-wireless-passive-rf--sdr-analysis)
- [5. Firmware Extraction, Automated Auditing & Binary RE](#5-firmware-extraction-automated-auditing--binary-re)
- [6. Hardware Interfacing & Embedded Debugging](#6-hardware-interfacing--embedded-debugging)
- [7. Fuzzing & Safety-Policy Verification](#7-fuzzing--safety-policy-verification)
- [8. Companion Computer, Robotics & ROS 2 Security](#8-companion-computer-robotics--ros-2-security)
- [9. Mobile Companion App & Cloud API Auditing](#9-mobile-companion-app--cloud-api-auditing)
- [10. Vulnerability Databases, Threat Intel & Community Resources](#10-vulnerability-databases-threat-intel--community-resources)

---

## Safe Lab Workflow & Legal Guardrails

```mermaid
flowchart LR
    L1["1. Simulate (Zero RF Risk)\nPX4/ArduPilot SITL + Gazebo + DVD"] --> L2["2. Inspect Protocols\nWireshark + MAVProxy + OpenDroneID"]
    L2 --> L3["3. Observe RF Passively\nKismet + GNU Radio + inspectrum"]
    L3 --> L4["4. Audit Firmware & Bench HW\nBinwalk + EMBA + Ghidra + OpenOCD"]
    L4 --> L5["5. Fuzz & Harden\nAFL++ / PGFuzz + SROS2 + MAVLink Signing"]
```

| Environment Tier | Legal Safety | Typical Tools |
| :--- | :---: | :--- |
| **Virtual / Docker Loopback** | Lowest risk — recommended starting point | PX4/ArduPilot SITL, Gazebo, Damn Vulnerable Drone, Wireshark, AFL++, PGFuzz |
| **Passive Receive-Only RF** | Low risk (no transmissions) | RTL-SDR / HackRF / USRP (rx-only), Kismet, GNU Radio, inspectrum, `DroneSecurity` receiver |
| **Conducted / Shielded Bench** | Requires owned hardware & RF isolation | Cabled coaxial + inline attenuators, certified Faraday enclosure, UART/SWD/JTAG probes |
| **Live Outdoor / Airspace** | Strictly regulated (DGCA / FAA / EASA) | Only authorized operational tests with valid flight permissions and zero active RF interference |

---

## 1. Simulation, Autopilots & Vulnerable Training Labs

| Tool | Official Source / Portal | License / Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **PX4 Autopilot (SITL)** | [github.com/PX4/PX4-Autopilot](https://github.com/PX4/PX4-Autopilot) | BSD-3-Clause | Software-in-the-Loop flight-stack testing, MAVLink signing validation, patch verification, fuzzing harness target. |
| **ArduPilot (SITL)** | [github.com/ArduPilot/ardupilot](https://github.com/ArduPilot/ardupilot) | GPL-3.0 | Full Copter/Plane/Rover/Sub simulation for failsafe, geofence, parameter validation, and protocol testing. |
| **Gazebo** | [gazebosim.org](https://gazebosim.org/) | Apache-2.0 | Physics simulator paired with PX4/ArduPilot SITL for closed-loop sensor and control-stability testing. |
| **QGroundControl** | [qgroundcontrol.com](https://qgroundcontrol.com/) | Apache-2.0 / GPL-3.0 | Cross-platform GCS for telemetry inspection, mission planning, and testing MAVLink 2 signing workflows. |
| **Mission Planner** | [ardupilot.org/planner](https://ardupilot.org/planner/) | GPL-3.0 | Windows GCS for ArduPilot configuration, flight-log forensics (`.BIN` / `.tlog`), and signing key setup. |
| **Damn Vulnerable Drone (DVD)** | [github.com/nicholasaleks/Damn-Vulnerable-Drone](https://github.com/nicholasaleks/Damn-Vulnerable-Drone) | Open Source Lab | Docker + Gazebo + ArduPilot/MAVLink intentionally vulnerable training simulator for safe hands-on drone security labs. |

---

## 2. MAVLink & Telemetry Protocol Analysis

| Tool | Official Source / Portal | License / Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **MAVProxy** | [github.com/ArduPilot/MAVProxy](https://github.com/ArduPilot/MAVProxy) | GPL-3.0 | Scriptable CLI GCS/proxy for telemetry routing, packet logging, parameter auditing, and isolated lab MAVLink testing. |
| **pymavlink** | [github.com/ArduPilot/pymavlink](https://github.com/ArduPilot/pymavlink) | LGPL-3.0 | Python MAVLink parser/generator library used to audit `.tlog` flight logs, build test clients, and validate message signing. |
| **MAVSDK** | [github.com/mavlink/MAVSDK](https://github.com/mavlink/MAVSDK) | BSD-3-Clause | Multi-language SDK (C++, Python, Swift, Rust) for building defensive monitors and authorized automated SITL regression suites. |
| **Wireshark (MAVLink dissector)** | [wireshark.org](https://www.wireshark.org/) | GPL-2.0 | Packet-level dissection of MAVLink 1/2 frames, signature trailers, `incompat_flags`, DDS/RTPS, HTTP, and RTSP traffic. |
| **tcpdump** | [tcpdump.org](https://www.tcpdump.org/) | BSD | Lightweight packet capture on Linux companion computers and isolated Docker/SITL bridges. |
| **Scapy** | [scapy.net](https://scapy.net/) | GPL-2.0 | Offline PCAP inspection and custom loopback protocol parser prototyping in Python. |

---

## 3. Remote ID & Broadcast Monitoring

| Tool | Official Source / Portal | License / Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **OpenDroneID Core C** | [github.com/opendroneid/opendroneid-core-c](https://github.com/opendroneid/opendroneid-core-c) | Apache-2.0 | Reference C implementation for encoding/decoding ASTM F3411 / ASD-STAN prEN 4709-002 Direct Remote ID messages. |
| **OpenDroneID Wireshark Dissector** | [github.com/opendroneid/wireshark-dissector](https://github.com/opendroneid/wireshark-dissector) | Open Source | Decodes captured Wi-Fi Beacon, Wi-Fi NAN, and Bluetooth LE Remote ID frames inside Wireshark. |
| **OpenDroneID Android Receiver** | [github.com/opendroneid/receiver-android](https://github.com/opendroneid/receiver-android) | Apache-2.0 | Reference passive receiver app for auditing Broadcast Remote ID emissions on compliance test rigs. |
| **ArduRemoteID** | [github.com/ArduPilot/ArduRemoteID](https://github.com/ArduPilot/ArduRemoteID) | GPL-3.0 | Open-source Remote ID transmitter firmware supporting MAVLink and DroneCAN integrations. |
| **RUB-SysSec/DroneSecurity** | [github.com/RUB-SysSec/DroneSecurity](https://github.com/RUB-SysSec/DroneSecurity) | Academic Artifact | NDSS 2023 research suite containing an SDR-based passive DJI DroneID receiver and DUML protocol research artifacts (offline/receive-only defense auditing). |

---

## 4. Wireless, Passive RF & SDR Analysis

| Tool / Hardware | Official Source / Portal | Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **Kismet** | [github.com/kismetwireless/kismet](https://github.com/kismetwireless/kismet) | Software (GPL-2.0) | Passive Wi-Fi/BLE/802.11 detector, sniffer, and wireless IDS (identifies consumer drone APs, beacon anomalies, and Remote ID traffic). |
| **GNU Radio** | [gnuradio.org](https://www.gnuradio.org/) | Software (GPL-3.0) | Modular DSP/SDR framework for receive-only demodulation, spectrum monitoring, and RF protocol research. |
| **inspectrum** | [github.com/miek/inspectrum](https://github.com/miek/inspectrum) | Software (GPL-3.0) | Graphical IQ spectrogram analyzer for measuring symbol rates, modulation, bursts (e.g., OFDM DroneID), and framing offline. |
| **Universal Radio Hacker (URH / urh-ng)** | [github.com/jopohl/urh](https://github.com/jopohl/urh) *(archived)* · [github.com/PentHertz/urh-ng](https://github.com/PentHertz/urh-ng) *(fork)* | Software (GPL-3.0) | End-to-end unknown wireless protocol inspection, demodulation, and bit-level analysis (use read-only/shielded for active tests). |
| **RTL-SDR / HackRF / LimeSDR / BladeRF / USRP** | Commercial / Open Hardware | SDR Hardware | Spectrum observation hardware ranging from low-cost receive-only dongles (RTL-SDR) to wideband lab transceivers (USRP/BladeRF/LimeSDR). |

---

## 5. Firmware Extraction, Automated Auditing & Binary RE

| Tool | Official Source / Portal | License / Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **Binwalk** | [github.com/ReFirmLabs/binwalk](https://github.com/ReFirmLabs/binwalk) | MIT | Extracting embedded filesystems, bootloaders, compressed kernels, and firmware images from vendor OTA updates or flash dumps. |
| **EMBA** | [github.com/e-m-b-a/emba](https://github.com/e-m-b-a/emba) | GPL-3.0 | Automated embedded/IoT firmware security analyzer covering extraction, static CVE/binary checks, secret scanning, and emulation reporting. |
| **Ghidra** | [github.com/NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | Apache-2.0 | Disassembler & decompiler supporting ARM Cortex-M (STM32), Cortex-A, MIPS, and RTOS binary analysis. |
| **IDA Pro / Rizin** | Hex-Rays / [rizin.re](https://rizin.re/) | Commercial / LGPL-3.0 | Alternative interactive disassemblers and headless scripting engines for firmware reverse engineering. |
| **GDB multiarch & QEMU** | GNU / [qemu.org](https://www.qemu.org/) | GPL | Cross-architecture debugging and user/system-mode emulation for isolated ARM/Linux companion binary triage. |
| **Avatar2** | [github.com/avatartwo/avatar2](https://github.com/avatartwo/avatar2) | GPL-3.0 | Dynamic firmware analysis orchestration bridging real MCU hardware debuggers with emulators (QEMU/angr). |

---

## 6. Hardware Interfacing & Embedded Debugging

| Tool | Official Source / Portal | Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **OpenOCD** | [openocd.org](https://openocd.org/) | Software (GPL-2.0) | On-chip debugger supporting JTAG/SWD access to inspect SRAM, verify RDP/Secure Boot locks, and dump authorized test firmware. |
| **ST-Link / J-Link** | STMicroelectronics / SEGGER | Hardware Probes | Standard SWD/JTAG debug probes for STM32F4/F7/H7 flight controllers. |
| **sigrok / PulseView** | [sigrok.org](https://sigrok.org/) | Software (GPL-3.0) | Open-source logic-analyzer GUI decoding UART, SPI, I2C, CAN, SBUS, and PWM avionics buses. |
| **Saleae Logic** | [saleae.com](https://www.saleae.com/) | Hardware / Software | High-speed logic analysis for capturing real-time flight-controller bus transactions. |
| **USB-to-UART, Multimeter & Oscilloscope** | Standard Bench Lab | Hardware | Mapping PCB test pads, identifying voltage rails (3.3 V / 1.8 V), checking baud rates, and verifying physical bus integrity. |

---

## 7. Fuzzing & Safety-Policy Verification

| Tool | Official Source / Portal | Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **AFL++** | [github.com/AFLplusplus/AFLplusplus](https://github.com/AFLplusplus/AFLplusplus) | Apache-2.0 | Coverage-guided C/C++ fuzzer for finding memory-corruption bugs in MAVLink/CRSF/DDS parsers and companion daemons. |
| **LibAFL** | [github.com/AFLplusplus/LibAFL](https://github.com/AFLplusplus/LibAFL) | MIT / Apache-2.0 | Modular Rust fuzzing library ideal for custom binary protocol, RTOS, or firmware-emulation fuzzing harnesses. |
| **PGFuzz** | [github.com/purseclab/PGFuzz](https://github.com/purseclab/PGFuzz) | Academic Open Source | NDSS 2021 policy-guided fuzzer encoding Metric Temporal Logic (MTL) safety rules for ArduPilot, PX4, and Paparazzi. |
| **RVFuzzer** *(Research Reference)* | USENIX Security 2019 | Academic Paper | Control-guided parameter fuzzing methodology coupling input mutation with physical control-instability detection. |

---

## 8. Companion Computer, Robotics & ROS 2 Security

| Tool | Official Source / Portal | Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **SROS2** | [github.com/ros2/sros2](https://github.com/ros2/sros2) | Apache-2.0 | Official ROS 2 tooling to generate DDS-Security PKI keystores, identities, encryption configs, and XML topic access-control policies. |
| **Aztarna** | [github.com/aliasrobotics/aztarna](https://github.com/aliasrobotics/aztarna) | GPL-3.0 | Authorized network footprinting/discovery tool for auditing exposed ROS/robotic services on internal test subnets. |
| **Docker / Linux Namespaces** | [docker.com](https://www.docker.com/) | Container Platform | Isolating SITL environments, companion-computer microservices, fuzzing harnesses, and lab networks. |

---

## 9. Mobile Companion App & Cloud API Auditing

| Tool | Official Source / Portal | Type | Primary Security Use Case |
| :--- | :--- | :---: | :--- |
| **jadx** | [github.com/skylot/jadx](https://github.com/skylot/jadx) | Apache-2.0 | Decompiling Android drone GCS APKs (DEX → Java) to audit hardcoded secrets, crypto misuse, and telemetry permissions. |
| **apktool** | [apktool.org](https://apktool.org/) | Apache-2.0 | Decoding Android resources, manifests, and Smali for authorized mobile companion-app audits. |
| **Frida** | [frida.re](https://frida.re/) | wxWindows Library | Dynamic instrumentation on owned test devices to inspect TLS pinning, SDK behavior, and client-side safety checks (e.g., NFZ logic research). |
| **Burp Suite / OWASP ZAP** | [portswigger.net](https://portswigger.net/) / [zaproxy.org](https://www.zaproxy.org/) | Commercial / Apache-2.0 | Intercepting HTTP/REST/MQTT-adjacent APIs on authorized fleet-management and UTM test backends. |

---

## 10. Vulnerability Databases, Threat Intel & Community Resources

| Resource | Official Source / Portal | Purpose |
| :--- | :--- | :--- |
| **Robot Vulnerability Database (RVD)** | [github.com/aliasrobotics/RVD](https://github.com/aliasrobotics/RVD) | Specialized open archive tracking drone, ROS, and robotics vulnerabilities and safety impacts. |
| **NIST NVD & CISA ICS Advisories** | [nvd.nist.gov](https://nvd.nist.gov/) · [cisa.gov](https://www.cisa.gov/news-events/ics-advisories) | Authoritative CVE records, CVSS scores, CWEs, and critical autopilot/UAS advisories. |
| **PX4 Security Advisories & Hardening Guide** | [github.com/PX4/PX4-Autopilot/security/advisories](https://github.com/PX4/PX4-Autopilot/security/advisories) | Upstream GHSAs plus official MAVLink security hardening documentation. |
| **DJI Security Response Center (DSRC)** | [security.dji.com](https://security.dji.com/) | Coordinated vulnerability disclosure and bug-bounty portal for DJI platforms. |
| **DroneSec** | [dronesec.com](https://dronesec.com/) | Commercial drone threat intelligence, Drone SecOps training, and C-UAS site assessment methodologies. |
| **DEF CON Aerospace Village** | [aerospacevillage.org](https://www.aerospacevillage.org/) | Annual aviation/UAS security talks, workshops, and hardware/CTF education community. |

---

<div align="center">

[⬅️ Drone Hacking Module](../README.md) · [🛡️ CVE Catalog](../02_CVEs/Drone_CVE_and_Advisory_Catalog.md) · [📖 Fundamentals Report](../01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md) · [🏠 Cyber-Blog Root](../../../README.md)

</div>
