<div align="center">

# Drone & UAV Security: CVE & Advisory Catalog (2019–2026)

### Publicly Disclosed Flight Stack, Protocol, Vendor, Remote ID & Robotics Middleware Vulnerabilities

[![Track](https://img.shields.io/badge/Track-Drone%20Hacking%20Research-0f172a?style=for-the-badge&logo=github)](../README.md)
[![CISA](https://img.shields.io/badge/CISA-ICSA--26--090--02-red?style=for-the-badge&logo=securityscorecard)](#1-protocol-level-cves--cisa-ics-advisories)
[![Ecosystems](https://img.shields.io/badge/Coverage-PX4%20%7C%20ArduPilot%20%7C%20DJI%20%7C%20ROS%202-0078D4?style=for-the-badge&logo=shield)](#table-of-contents)
[![Scope](https://img.shields.io/badge/Use-Defensive%20%26%20Authorized%20Only-10b981?style=for-the-badge&logo=checkmarx)](#8-prioritized-defensive-remediation-matrix)

</div>

---

> [!IMPORTANT]
> **Responsible Use & Severity Notes:** This catalog is strictly for **defensive engineering, patch management, vulnerability triage, and authorized lab research**. No exploit payloads or PoCs are included. CVSS scores shown reflect publicly reported CNA/NVD values (scores can differ between CNA, NVD, and CVSS v3.1 vs. v4.0 assessments); entries awaiting NVD enrichment are marked **Pending / Verify NVD** rather than estimated. Always verify exact fixed commits/tags against official vendor advisories before fielding aircraft.

---

## Table of Contents

- [Summary Across Ecosystems](#summary-across-ecosystems)
- [1. Protocol-Level CVEs & CISA ICS Advisories](#1-protocol-level-cves--cisa-ics-advisories)
- [2. PX4 Autopilot CVEs & GitHub Security Advisories](#2-px4-autopilot-cves--github-security-advisories)
- [3. ArduPilot CVEs](#3-ardupilot-cves)
- [4. DJI Drones, QuickTransfer, SDK & AeroScope CVEs](#4-dji-drones-quicktransfer-sdk--aeroscope-cves)
- [5. Parrot, Yuneec, Autel, Holy Stone & Other Platforms](#5-parrot-yuneec-autel-holy-stone--other-platforms)
- [6. Companion Middleware CVEs (ROS 2 / DDS / Micro-XRCE-DDS)](#6-companion-middleware-cves-ros-2--dds--micro-xrce-dds)
- [7. Ground Control Stations & SDK Client Tracking Note](#7-ground-control-stations--sdk-client-tracking-note)
- [8. Prioritized Defensive Remediation Matrix](#8-prioritized-defensive-remediation-matrix)
- [Official Vulnerability Tracking Portals](#official-vulnerability-tracking-portals)

---

## Summary Across Ecosystems

```mermaid
flowchart TD
    Root["UAV Vulnerability Surface (Public CVEs 2019–2026)"]
    Root --> Proto["MAVLink Protocol & CISA\n(3 Core Entries)"]
    Root --> PX4["PX4 Autopilot\n(17 CVEs + 2 CI GHSAs)"]
    Root --> AP["ArduPilot\n(3 Key CVEs)"]
    Root --> DJI["DJI Ecosystem & AeroScope\n(12 Rows / 16 CVEs)"]
    Root --> Other["Parrot / Yuneec / Autel / Holy Stone\n(8 Key CVEs)"]
    Root --> DDS["ROS 2 / Fast DDS / Cyclone DDS / XRCE\n(9 CVEs + 3 ROS 1 EOL)"]

    style Root fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style Proto fill:#1e293b,stroke:#ef4444,color:#fff
    style PX4 fill:#1e293b,stroke:#f59e0b,color:#fff
    style AP fill:#1e293b,stroke:#10b981,color:#fff
    style DJI fill:#1e293b,stroke:#06b6d4,color:#fff
    style Other fill:#1e293b,stroke:#a855f7,color:#fff
    style DDS fill:#1e293b,stroke:#0ea5e9,color:#fff
```

---

## 1. Protocol-Level CVEs & CISA ICS Advisories

| ID / Advisory | Year | Component | Class / CWE | CVSS (Reported) | Technical Summary | Primary Mitigation |
| :--- | :---: | :--- | :--- | :---: | :--- | :--- |
| **`CVE-2026-1579`** / **`ICSA-26-090-02`** | 2026 | PX4 Autopilot (up to `v1.16.0_SITL_latest_stable`) & unauthenticated MAVLink interfaces | Missing Authentication (`CWE-306`) | **9.8 Critical** | CISA ICS Advisory (March 31, 2026; discovered by **CYVIATION**). Without MAVLink 2 signing enforced, any peer with serial/radio/network access can inject commands including `SERIAL_CONTROL` for interactive shell access without credentials. | Enforce MAVLink 2 message signing, wrap IP/radio telemetry in VPN/AES link encryption, disable unused shell/FTP services, follow PX4 Hardening Guide. |
| **`CVE-2020-10282`** | 2020 | MAVLink Protocol v1.0 | Missing Authentication / Authorization | **9.8 Critical** (CVSS v3.0) | MAVLink v1.0 provides no native authentication or authorization, enabling spoofing, unauthorized command injection, and MitM attacks on exposed links. | Migrate to MAVLink 2.0 with signing enforced plus transport-layer encryption. |
| **`CVE-2020-10283`** | 2020 | MAVLink Protocol v2.0 (`AUTOPILOT_VERSION` handshake) | Version Downgrade / Auth Bypass | **9.8 Critical** / **8.1 High** *(varies by tracker)* | Flaws in protocol-version negotiation allow peers to downgrade an autopilot session to unauthenticated MAVLink v1.0 (`CVE-2020-10282`). | Reject MAVLink v1.0 frames outright and enforce MAVLink 2 signing strictly on all untrusted links. |

---

## 2. PX4 Autopilot CVEs & GitHub Security Advisories

| ID / GHSA | Year | Component | Class / CWE | CVSS (Reported) | Affected / Fixed | Summary |
| :--- | :---: | :--- | :--- | :---: | :--- | :--- |
| **`CVE-2026-32709`** / `GHSA-fh32-qxj9-x32f` | 2026 | MAVLink FTP | Path Traversal (`CWE-22`) | **5.4** (CNA) / **6.8 Medium** (NVD) | `< 1.17.0-rc2` → Fixed in `1.17.0-rc2` | Unauthenticated MAVLink peers can read/write/create/delete/rename arbitrary files (empty FTP root on NuttX; bypassed/default-true write-path checks on POSIX). |
| **`CVE-2026-32708`** / `GHSA-69g4-hcqf-j45p` | 2026 | Zenoh uORB subscriber | Unbounded Stack Allocation (VLA) | **8.0 High** | `< 1.17.0-rc2` → Fixed in `1.17.0-rc2` | Allocates a stack variable-length array from incoming payload length without bounds checking; oversized fragmented messages crash the Zenoh bridge task. |
| **`CVE-2026-32706`** / `GHSA-mqgj-hh4g-fg5p` | 2026 | `crsf_rc` parser | Classic Buffer Overflow | **8.1 High** | Pre-patch (`< 1.17.0-rc2`) | Oversized variable-length CRSF RC packet copied into a fixed 64-byte global buffer without bounds checking (adjacent/raw serial attack vector). |
| **`CVE-2026-32705`** / `GHSA-79mp-34pp-2f3f` | 2026 | BST telemetry probe | Stack Buffer Overflow | **6.8 Medium** (CNA) | `< 1.17.0-rc2` → Fixed in `1.17.0-rc2` | Writes string terminator using device-reported `dev_name_len` without bounds checks, crashing the driver task. |
| **`CVE-2026-32724`** | 2026 | `MavlinkShell::available()` (`SERIAL_CONTROL` ID 126) | Heap Use-After-Free (`CWE-416`) | **5.3 Medium** | `< 1.17.0-rc1` → Fixed in `1.17.0-rc1` | Race condition between MAVLink receiver thread (shell lifecycle) and telemetry sender thread causes DoS or memory corruption. |
| **`CVE-2026-32743`** / `GHSA-97c4-68r9-96p5` | 2026 | `MavlinkLogHandler` | Stack Buffer Overflow | **6.5 Medium** | `<= 1.17.0-rc2` | Unbounded `sscanf()` without width specifier overflows 60-byte `LogEntry.filepath` (chainable via deeply nested MAVLink FTP directories), crashing the MAVLink task. |
| **`CVE-2026-86713`** | 2026 | `load_mon` (`exit_and_cleanup()`) | Use-After-Free | **7.1 High** | Through `1.17.0` | Frees `LoadMon` object/perf counter before `perf_end()` references it when stopped from shell, destabilizing the flight stack. |
| **`CVE-2026-102809`** | 2026 | `file2` test command (`-c`) | Uncontrolled Stack Allocation | Pending / Verify NVD | Through `1.17.0` | Missing validation on write chunk size `-c` allows shell-access crash via stack overflow. |
| **`CVE-2026-26741`** | 2026 | Mode switching (Auto → Manual) | Logic Flaw / Missing Safety Gate | **8.1 High** | `1.12.x`–`1.15.x` | Switching Auto → Manual while still ARMED post-landing lacks throttle-stick threshold gating, risking sudden uncontrolled ascent. |
| **`CVE-2026-26742`** | 2026 | Re-arm Grace Period logic | Protection Mechanism Failure | **8.1 High** | `1.12.x`–`1.15.x` | Applies in-air emergency re-arm logic on ground during the grace period (default 5 s), bypassing pre-flight/throttle checks. |
| **`CVE-2025-15150`** | 2025 | `mavlink_log_handler.cpp` (`state_listing` / `log_entry_from_id`) | Stack Buffer Overflow | **5.3 Medium** (v3.1) / **4.8** (v4.0) | Up to `v1.16.0` | Local/low-priv malformed MAVLink log request triggers stack buffer overflow. |
| **`CVE-2025-5640`** | 2025 | `mavlink_receiver.cpp` (`TRAJECTORY_REPRESENTATION_WAYPOINTS`) | Stack Buffer Overflow | **3.3 Low** (NVD) / **4.8** *(alt.)* | `v1.12.3` | Bounds error in waypoint trajectory message handler leads to stack overflow. |
| **`GHSA-mq93-4g5w-w34h`** & **`GHSA-rfc7-3pxc-c68p`** | 2025 | GitHub Actions CI (`docs_pr_comment.yml`, `docs_flaw_checker.yml`) | CI/CD Code/Command Injection | Verify GHSA | Aug 2025 workflows | Privileged workflow injection risks in repository automation (supply-chain hardening lesson). |
| **`CVE-2024-40427`** | 2024 | PX4-Autopilot core | Classic Buffer Overflow (`CWE-120`) | **7.9 High** (CISA ADP) | `v1.14.3` | Local stack overflow allowing crashes or unexpected command execution. |
| **`CVE-2024-38951`** | 2024 | MAVLink message handling | Buffer Overflow | **6.5 Medium** (CVSS v4.0) | `v1.12.3` | Crafted MAVLink message triggers stack-based buffer overflow / DoS. |
| **`CVE-2024-30800`** | 2024 | Geofence enforcement | Improper Value Handling | **5.6 Medium** | `v1.14` | Enables bypassing configured geofence boundaries into restricted areas. |
| **`CVE-2024-29460`** | 2024 | `mission_block.cpp` | Improper Value Handling (`CWE-229`) | **6.6 Medium** (CISA ADP) | `v1.14.0` | Manipulating home-point values alters flight path / Return-to-Home behavior. |
| **`CVE-2024-24255`** | 2024 | `geofence.cpp` & `mission_feasibility_checker.cpp` | Race Condition | **4.2 Medium** | Pre-patch 2024 | Race condition allows bypassing mission feasibility checks for unintended flight paths. |

---

## 3. ArduPilot CVEs

ArduPilot has fewer direct MAVLink buffer-overflow CVEs than PX4 because `pymavlink` generates strict bounded message parsers, though notable memory, serial-control, and web-UI flaws have been disclosed:

| ID | Year | Component | Class / CWE | CVSS (Reported) | Affected / Fixed | Summary |
| :--- | :---: | :--- | :--- | :---: | :--- | :--- |
| **`CVE-2026-38971`** | 2026 | ArduPlane `libraries/GCS_MAVLink/GCS_serial_control.cpp` (`handle_serial_control()`) | Out-of-Bounds Read | **9.1 Critical** | Up to `Plane-4.6.3` → Fixed in `Plane-4.7.0` / `4.6.4+` *(PRs #32524 / #32587)* | MAVLink-reachable out-of-bounds read in `SERIAL_CONTROL` handler (`AV:N/AC:L/PR:N/UI:N/C:H/I:N/A:H`). |
| **`CVE-2024-48519`** | 2024 *(NVD 2026)* | Rover / `AP_InertialSensor_ADIS1647x.cpp` | Buffer / Thread Stack Overflow (`CWE-120`) | **6.2 Medium** | Up to commit `c56439b` → Patched post-issue `#27937` | Local stack/buffer overflow in IMU driver path leading to autopilot crash / DoS. |
| **`CVE-2022-28711`** / `GHSA-g969-j9qm-fx8r` (`TALOS-2022-1512`) | 2022 | APWeb (`cgi.c` unescape) | Memory Corruption / OOB Write | **9.8 Critical** | APWeb commits `50b6b7ac`–`46177cb9` → Patched post-Talos advisory | Specially crafted HTTP request to APWeb interface causes memory corruption / potential RCE. |

---

## 4. DJI Drones, QuickTransfer, SDK & AeroScope CVEs

| ID | Year | Product / Component | Class / CWE | CVSS (Reported) | Summary |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **`CVE-2026-78251`** | 2026 | Internal FTP service (`/blackbox/upgrade/`) | Hardcoded Credentials | **9.3 Critical** | Hardcoded FTP credentials allow arbitrary uploads to `/blackbox/upgrade/`, exhausting storage and breaking logging/firmware operations. |
| **`CVE-2026-77812`** | 2026 | QuickTransfer / BLE DUML exchange | Cleartext Transmission / Info Disclosure | **9.4 Critical** | Unencrypted DUML messages over BLE expose Wi-Fi SSID, PSK passphrase, and session UUIDs to passive sniffers within Bluetooth range. |
| **`CVE-2026-78306`** | 2026 | Bluetooth / DUML command interface (Neo, Air 3/3S, Avata, Mavic 3, Mini 2–5 Pro pre-patch) | Missing Authentication | **8.5 High** | Unauthenticated Bluetooth DUML interface allows modifying Wi-Fi SSID/PSK/MAC or resetting wireless modules mid-flight (DoS). |
| **`CVE-2026-128908`** | 2026 | AeroScope Mobile (TP703) 1300 board (`uavmonitor_usbv1`, TCP 16000) | OS Command Injection (`CWE-78`) | **8.8 High** | Unauthenticated local-network command injection executes arbitrary commands as `root`. |
| **`CVE-2026-128909`** | 2026 | AeroScope Mobile (TP703) 1300 firmware updater | Signature Verification Bypass (`CWE-347`) | **8.8 High** | Accepts modified firmware images carrying a matching MD5 checksum, granting persistent root code execution on discontinued AeroScope units. |
| **`CVE-2026-26673`** | 2026 | Enhanced-Wi-Fi subsystem (Mavic Mini, Spark, Mavic Air, Mini SE) | Remote DoS | **7.5 High** | Disrupts the Wi-Fi control link, potentially forcing emergency landings on legacy consumer lines. |
| **`CVE-2023-6951`** | 2023–2024 | QuickTransfer Wi-Fi (Mavic 3 series, Mini 3 Pro) | Weak Credentials (`CWE-334`) | **6.6 Medium** | Weak WPA2 PSK generation allows adjacent attackers to derive the Wi-Fi key (Nozomi Networks Labs). |
| **`CVE-2023-6949`** | 2023–2024 | HTTP service, port 80 (Mini 3 Pro) | Missing Authentication | **5.2 Medium** | Unauthenticated listing and download of stored photos/videos over port 80 (Nozomi Networks Labs). |
| **`CVE-2023-51452` – `CVE-2023-51456`** | 2023–2024 | `v2_sdk_service` TCP 10000 (`libv2_sdk.so`; Mavic 3 Pro, Matrice 300/M30, Mini 3 Pro) | Input Validation / OOB Writes | **3.0 Low** (`51452`, CNA); *verify rest on NVD* | Crafted local-network payloads trigger missing size checks, array-index errors, or service crashes (Nozomi Networks Labs). |
| **`CVE-2022-46415`** | 2022 | DJI Spark (`01.00.0900`) | Resource Exhaustion (DoS) | Unscored / Verify NVD | DHCP IP pool exhaustion blocks legitimate controller connections. |
| **`CVE-2022-29945`** | 2022 | AeroScope / DroneID broadcast (2017–2022 models) | Cleartext Broadcast / Privacy | Unscored / Verify NVD | Unencrypted radio telemetry exposes aircraft and operator location coordinates to passive observers. |
| **`CVE-2020-29664`** | 2020 | Mavic 2 Remote Controller (`dji_sys`, `< 01.00.0510`) | OS Command Injection | Verify NVD | Crafted firmware upgrade XML metadata (`file.cfg.sig` / `file.cfg.fw`) yields arbitrary code execution. |

---

## 5. Parrot, Yuneec, Autel, Holy Stone & Other Platforms

| ID | Year | Vendor / Model | Class | CVSS (Reported) | Summary |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **`CVE-2024-33844`** | 2024 | Parrot ANAFI USA (`1.10.4`) | Improper Validation (MAVLink) | **7.5 High** | Control service fails to validate `MAV_MISSION_TYPE`; malformed `MISSION_COUNT` drops the controller–drone connection. |
| **`CVE-2022-46416`** | 2022 | Parrot Bebop (`v4.7.1`) | Resource Exhaustion (DoS) | **5.9 Medium** | Exhausting the internal Wi-Fi DHCP pool blocks legitimate connections. |
| **`CVE-2019-3944`** | 2019 | Parrot ANAFI | Wireless Deauthentication | **7.5 High** | Unauthenticated 802.11 deauth attacks disconnect the controller mid-flight. |
| **`CVE-2019-3945`** | 2019 | Parrot ANAFI | Buffer / Parser Crash | **7.5 High** | Oversized date parameter sent to `Common_CurrentDateTime` crashes the onboard web server. |
| **`CVE-2021-34125`** | 2021 | Yuneec Mantis Q (and PX4 `<= v1.11.3`) | Arbitrary Shell Execution | Verify NVD | Interface access allows executing arbitrary NuttX shell commands and reading sensitive system info. |
| **`CVE-2023-47335`** | 2023 | Autel EVO Nano (`v1.6.5`) | Insecure Permissions (`setNFZEnable`) | **6.5 Medium** | Client-side permission flaw lets operators manipulate app logic (e.g., via instrumentation) to bypass No-Fly Zones. |
| **`CVE-2023-50121`** | 2023 | Autel EVO Nano (`v1.6.5`) | Uncontrolled Resource Consumption (DoS) | **5.7 Medium** | Adjacent-network DoS disrupts flight control operations. |
| **`CVE-2024-52876`** | 2024 | Holy Stone Remote ID Module (`HSRID01`, app `< 1.1.8`) | Unauthenticated Remote Power-Off | **7.1–7.5 High** | Sequential BLE GATT reads on ASTM Remote ID profile `0xFFFA` power off the broadcasting Remote ID module. |

> [!NOTE]
> **Platforms with Sparse Public CVEs:** Educational **Ryze/DJI Tello** drones carry few brand-specific NVD CVEs, yet academic literature widely documents unencrypted UDP/Wi-Fi control risks. **Skydio** keeps public NVD entries sparse through closed-source stacks, private security coordination, and rapid OTA updates.

---

## 6. Companion Middleware CVEs (ROS 2 / DDS / Micro-XRCE-DDS)

Modern autonomous UAVs run **ROS 2** over **DDS** (Fast DDS, Cyclone DDS) and bridge Linux companion computers to flight controllers via **Micro-XRCE-DDS**—making middleware CVEs directly relevant to drone fleets:

| ID | Year | Stack Component | Class | CVSS (Reported) | Summary |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **`CVE-2025-67109`** | 2025 | Eclipse Cyclone DDS (`< v0.10.5`) | Improper Certificate Verification | **10.0 Critical** | Flaw in time-certificate validation enables bypassing DDS security checks. |
| **`CVE-2023-50716`** | 2023 | eProsima Fast DDS | Bad Free (`DATA_FRAG`) | **9.8 Critical** | Invalid `DATA_FRAG` submessage triggers bad-free crash remotely across DDS participants. |
| **`CVE-2024-38922`** | 2024 | ROS 2 Nav2 (`nav2_amcl`) | Heap Buffer Overflow | **9.8 Critical** / **8.8 High** *(varies)* | Crafted `/initialpose` message overflows heap in localization node. |
| **`CVE-2026-151433`** | 2026 | Cyclone DDS C++ (`cyclonedds-cxx` / `idlc`) | Unchecked Resource Allocation | **8.7 High** | Sequence bounds checked *after* reading length from untrusted wire data. |
| **`CVE-2026-151234`** | 2026 | Cyclone DDS (`11.0.0`–`11.0.1`) | Integer Overflow | **8.3 High** | Unchecked 32-bit multiplication in received-sequence buffer sizing. |
| **`CVE-2023-24010`** | 2023 | DDS Security implementations | Permissions Validation Flaw | **8.2 High** | Non-compliant permissions document checks let valid-cert peers exceed authorized databus scopes. |
| **`CVE-2026-22591`** | 2026 | eProsima Fast DDS (`DDSSQLFilter`) | Algorithmic DoS / Crash | **7.5 High** | Deeply nested SQL filter in SEDP `DATA` submessage crashes remote DDS participants. |
| **`CVE-2025-63548`** (`EUVD-2025-209605`) | 2025 | Micro-XRCE-DDS Agent (`v3.0.1`) | Input Validation / DoS | **7.5 High** | Malformed Boolean/MTU headers remotely crash the MCU-to-ROS 2 bridge agent. |
| **`CVE-2025-64438`** | 2025 | eProsima Fast DDS | OOM Denial of Service | **High** *(verify NVD)* | Malformed RTPS `GAP` submessages under RELIABLE QoS exhaust participant memory. |

*(Legacy context: Before ROS 1 Noetic reached end-of-life, tooling CVEs such as `CVE-2024-39289` (`rosparam`), `CVE-2024-39835` (`roslaunch`), and `CVE-2024-39780` (`dynparam`) also highlighted unsafe parsing/evaluation in robot ground/companion stacks.)*

---

## 7. Ground Control Stations & SDK Client Tracking Note

Direct NVD CVE entries assigned to **QGroundControl**, **Mission Planner**, **MAVProxy**, and **MAVSDK** are rare or absent across 2020–2026. Most publicly tracked vulnerabilities map instead to:
1. The **underlying MAVLink protocol** (`CVE-2020-10282`, `CVE-2020-10283`, `CVE-2026-1579`).
2. The **flight controller firmware** (PX4 / ArduPilot) parsing malformed packets.
3. **Companion computer / OS / middleware** layers (ROS 2, DDS, OpenSSL, embedded Linux).

MAVSDK's threat model explicitly treats incoming MAVLink data as untrusted; always track upstream GitHub Security Advisories directly.

---

## 8. Prioritized Defensive Remediation Matrix

| Priority | Control Area | Immediate Action |
| :---: | :--- | :--- |
| **P0 — Critical** | **Authentication & Encryption** | Enforce **MAVLink 2 signing** (reject v1.0), disable `SERIAL_CONTROL` / unused shells & FTP, wrap IP/radio telemetry in WireGuard/IPsec/AES links, disable QuickTransfer BLE/Wi-Fi in untrusted zones. |
| **P0 — Critical** | **Autopilot Patching** | Upgrade PX4 past `1.17.0-rc2` (check post-`1.17.0` fixes for `CVE-2026-86713` / `CVE-2026-102809`), ArduPlane to `4.7.0+` / `4.6.4+`, and patch DJI/Parrot/Autel/Holy Stone devices to latest vendor firmware. |
| **P1 — High** | **Companion & DDS Hardening** | Patch Fast DDS (`v3.6.3+` / latest), Cyclone DDS (`>= 0.10.5` / post-`11.0.1`), and Micro-XRCE-DDS; enable **SROS2** PKI + XML topic allowlists; segment companion-to-FC links. |
| **P2 — Medium** | **Hardware & Legacy Fleet** | Lock JTAG/SWD and flash readout protection; decommission or network-isolate discontinued hardware (e.g., AeroScope Mobile TP703); monitor CI/CD workflow permissions on open-source flight stacks. |

---

## Official Vulnerability Tracking Portals

- **NIST NVD:** [nvd.nist.gov](https://nvd.nist.gov/)
- **CISA ICS Advisories:** [cisa.gov/news-events/ics-advisories](https://www.cisa.gov/news-events/ics-advisories)
- **PX4-Autopilot Security Advisories:** [github.com/PX4/PX4-Autopilot/security/advisories](https://github.com/PX4/PX4-Autopilot/security/advisories)
- **ArduPilot Repository & Security:** [github.com/ArduPilot/ardupilot](https://github.com/ArduPilot/ardupilot)
- **DJI Security Response Center (DSRC):** [security.dji.com](https://security.dji.com/)
- **Robot Vulnerability Database (RVD):** [github.com/aliasrobotics/RVD](https://github.com/aliasrobotics/RVD)

---

<div align="center">

[⬅️ Drone Hacking Module](../README.md) · [🛠️ Tools Catalog](../03_Tools/Drone_Security_Tools_Catalog.md) · [📖 Fundamentals Report](../01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md) · [🏠 Cyber-Blog Root](../../../README.md)

</div>
