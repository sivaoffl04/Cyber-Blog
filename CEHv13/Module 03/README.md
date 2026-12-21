<div align="center">

![CEH v13 Module 03 Banner](../images/banners/module_03_banner.jpg)

# 🛡️ CEH v13 — Module 03: Scanning Networks

### Certified Ethical Hacker (CEH v13) Exam Notes • Host Discovery • TCP/IP Mechanics • Nmap & Hping3 • Stealth & Idle Scans • OS Fingerprinting • Evasion & Defense

[![Module](https://img.shields.io/badge/Module-03%20of%2020-success?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-1%20%7C%20Recon-0078D4?style=for-the-badge)](../README.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%202-blueviolet?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-red?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>Publication-grade, exam-oriented study guide for CEH v13 Module 03: Scanning Networks. Master host discovery, TCP header flags, all six Nmap port states, stealth and Idle (Zombie) scanning, timing templates, OS fingerprinting, banner grabbing, firewall evasion concepts, AI-enhanced discovery, and blue-team detection engineering.</b>
</p>

[📖 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Reference](./CEHv13%20-%20Module%2003%20-%20Scanning%20Networks.pdf) • [🗺️ Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 03 Is Really About**
> Think of every IP address as a massive hotel with **65,535 doors (ports)**. After doing background research in Module 02 (*Footprinting*), **Network Scanning** is walking down the hallway to check which rooms are occupied (**Host Discovery**), which doors are unlocked (**Port Scanning**), who answers inside (**Banner Grabbing & Service Detection**), and what operating system built the door (**OS Fingerprinting**).
> - **TCP Connect Scan (`-sT`):** Full polite greeting (*"Hi!" → "Hi back!" → "Nice to meet you!"*). Accurate and needs no admin privileges, but always lands in the application's guestbook (logs).
> - **SYN Stealth Scan (`-sS`):** Knock, hear *"Hello?"* (`SYN+ACK`), and immediately walk away (`RST`) before finishing the handshake — faster and quieter.
> - **FIN / NULL / Xmas Scans:** Sending bizarre, rule-breaking packets (`FIN+PSH+URG` lit up like a Christmas tree). RFC 793-compliant open Linux ports silently ignore nonsense, while closed ports snap back with `RST`. *(Windows ignores this rule and always sends `RST`!)*
> - **Idle / Zombie Scan (`-sI`):** Borrowing an idle third computer (*Zombie*) and spoofing its address to knock on the target while watching the Zombie's packet counter (`IP ID`) — so the target only ever logs the Zombie's IP.

---

## Exam Blueprint Snapshot

| Blueprint Field | CEH v13 (312-50) Details |
| :--- | :--- |
| **Exam Domain** | **Domain 2:** Scanning Networks, Enumeration, and Vulnerability Analysis |
| **Weight / Question Count** | **`17% | ~21 Qs`** (shared across Modules 03, 04, and 05) |
| **Practical Relevance** | Very High — core foundational skill tested in both 312-50 MCQ and CEH Practical lab scenarios |
| **High-Yield Exam Keywords** | `-sS`, `-sT`, `-sA`, `-sW`, `-sM`, `-sF`, `-sN`, `-sX`, `-sU`, `-sI`, `-sY`, `-sZ`, `-T0` to `-T5`, `IP ID`, RFC 793, Windows `RST` quirk, `ICMP Type 3 Code 3`, TTL defaults (`64` / `128` / `255`), `--badsum`, `-f`, `--mtu`, `-D`, `--source-port 53`, Hping3 |
| **AI Theme (CEH v13)** | AI-assisted host/service discovery, smart scan scheduling, LLM-driven Nmap output triage & NSE scripting, and ML-based scan detection |

---

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Network Scanning Fundamentals & Host Discovery](#1-network-scanning-fundamentals--host-discovery)
  - [Core Objectives & Lifecycle Position](#core-objectives--lifecycle-position)
  - [Host Discovery (Ping Sweep) Techniques](#host-discovery-ping-sweep-techniques)
- [2. TCP Header Mechanics & The 6 Classic Flags](#2-tcp-header-mechanics--the-6-classic-flags)
  - [TCP Header Layout](#tcp-header-layout)
  - [The 6 Classic Control Flags](#the-6-classic-control-flags)
  - [Flag Combinations vs. Individual Flags](#flag-combinations-vs-individual-flags)
  - [TCP 3-Way Handshake, Graceful Teardown & Abrupt Reset](#tcp-3-way-handshake-graceful-teardown--abrupt-reset)
- [3. All 6 Nmap Port States & Response Interpretation](#3-all-6-nmap-port-states--response-interpretation)
  - [Stimulus-Response Decision Logic](#stimulus-response-decision-logic)
  - [ICMP Type 3 Unreachable Codes](#icmp-type-3-unreachable-codes)
- [4. Complete Port Scan Comparison Matrix](#4-complete-port-scan-comparison-matrix)
  - [TCP Connect (`-sT`) vs. SYN Stealth (`-sS`)](#tcp-connect--st-vs-syn-stealth--ss)
  - [Inverse TCP Scans (`-sF`, `-sN`, `-sX`), Maimon (`-sM`) & Windows Exception](#inverse-tcp-scans--sf--sn--sx-maimon--sm--windows-exception)
  - [ACK (`-sA`), Window (`-sW`), UDP (`-sU`) & SCTP (`-sY`, `-sZ`)](#ack--sa-window--sw-udp--su--sctp--sy--sz)
- [5. Idle / Zombie Scan (`-sI`) & IP ID Mechanics](#5-idle--zombie-scan--si--ip-id-mechanics)
  - [Open vs. Closed/Filtered Target Scenarios](#open-vs-closedfiltered-target-scenarios)
  - [Modern Limitations](#modern-limitations)
- [6. Nmap Timing Templates, Checksums & Lab Syntax](#6-nmap-timing-templates-checksums--lab-syntax)
  - [Timing Templates (`-T0` to `-T5`)](#timing-templates--t0-to--t5)
  - [TCP Checksum Validation & `--badsum` IDS Detection](#tcp-checksum-validation----badsum-ids-detection)
  - [Safe Lab CLI Reference](#safe-lab-cli-reference)
- [7. Hping3 & Scanning Tools Ecosystem](#7-hping3--scanning-tools-ecosystem)
- [8. OS Fingerprinting & Banner Grabbing](#8-os-fingerprinting--banner-grabbing)
  - [Active vs. Passive OS Fingerprinting](#active-vs-passive-os-fingerprinting)
  - [Default TTL, Window Size & DF Bit Reference](#default-ttl-window-size--df-bit-reference)
  - [Active vs. Passive Banner Grabbing](#active-vs-passive-banner-grabbing)
- [9. Firewall/IDS Evasion, Proxy Chains & Network Diagramming](#9-firewallids-evasion-proxy-chains--network-diagramming)
  - [Scan Evasion & Spoofing Concepts](#scan-evasion--spoofing-concepts)
  - [Routing Manipulation & Source Routing](#routing-manipulation--source-routing)
  - [Proxy Chains, VPNs & Network Diagramming](#proxy-chains-vpns--network-diagramming)
- [10. Master CEH Scanning Decision Flowchart](#10-master-ceh-scanning-decision-flowchart)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

---

![CEH v13 Module 03 Quick-Revision Card](../images/cards/module_03_card.png)

## 1. Network Scanning Fundamentals & Host Discovery

**Network scanning** is the second phase of the CEH ethical hacking methodology, bridging **Footprinting & Reconnaissance** (Module 02) and **Enumeration** (Module 04). Rather than harvesting public OSINT records, scanning sends crafted Layer 2, Layer 3, and Layer 4 probes to authorized target IP ranges to build an accurate map of live assets and reachable attack surface.

### Core Objectives & Lifecycle Position

```mermaid
flowchart TD
    M02["Module 02: Footprinting (OSINT & IP Ranges)"] --> Scan["Module 03: Network Scanning"]
    Scan --> H["1. Host Discovery (Live Systems)"]
    Scan --> P["2. Port Scanning (Open TCP / UDP / SCTP)"]
    Scan --> B["3. Banner & Version Detection"]
    Scan --> OS["4. OS Fingerprinting (TTL / Window / DF)"]
    Scan --> FW["5. Firewall & IDS Mapping"]
    Scan --> ND["6. Network Topology Diagramming"]
    H --> M04["Module 04: Enumeration (Users / Shares / Policies)"]
    P --> M04
    B --> M04
    OS --> M04
    FW --> M04
    ND --> M04

    style M02 fill:#1e293b,stroke:#64748b,color:#fff
    style Scan fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style M04 fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#fff
    style H fill:#1e293b,stroke:#06b6d4,color:#fff
    style P fill:#1e293b,stroke:#10b981,color:#fff
    style B fill:#1e293b,stroke:#f59e0b,color:#fff
    style OS fill:#1e293b,stroke:#a855f7,color:#fff
    style FW fill:#1e293b,stroke:#ef4444,color:#fff
    style ND fill:#1e293b,stroke:#38bdf8,color:#fff
```

### Host Discovery (Ping Sweep) Techniques

Before scanning all 65,535 ports on every address in a subnet, scanners first identify **which hosts are alive** using Layer 2–4 discovery probes (`-sn` disables port scanning for pure ping sweeps; `-Pn` skips discovery entirely and assumes every target is online):

| Technique | Nmap Flag | Layer / Protocol | How It Works | Strengths & Exam Notes |
| :--- | :---: | :--- | :--- | :--- |
| **ARP Ping** | `-PR` | L2 (ARP) | Broadcasts ARP Who-Has on the local LAN; live hosts reply with their MAC | **Fastest & most reliable on local Ethernet**; host L3 firewalls rarely block ARP. Non-routable beyond local subnet. |
| **ICMP Echo Ping** | `-PE` | L3 (ICMP Type 8 / 0) | Sends Echo Request; awaits Echo Reply | Classic `ping` sweep; frequently blocked at perimeter firewalls and Windows Defender Firewall by default. |
| **ICMP Timestamp Ping** | `-PP` | L3 (ICMP Type 13 / 14) | Queries target system clock | Often slips past misconfigured firewalls that only block ICMP Type 8 (Echo). |
| **ICMP Address Mask Ping** | `-PM` | L3 (ICMP Type 17 / 18) | Requests subnet mask from host | Legacy probe; ignored by most modern OSes, occasionally works on older routers/appliances. |
| **TCP SYN Ping** | `-PS<port>` | L4 (TCP) | Sends empty `SYN` (default port `80`); `SYN+ACK` or `RST` proves host is alive | Works when ICMP is blocked; scanner aborts open replies with `RST`. |
| **TCP ACK Ping** | `-PA<port>` | L4 (TCP) | Sends empty `ACK` (default port `80`); unsolicited `RST` proves host is alive | Designed to bypass stateless packet filters blocking inbound `SYN` packets. |
| **UDP Ping** | `-PU<port>` | L4 (UDP) | Sends empty UDP datagram to an unlikely closed port (default `40125`); expects `ICMP Type 3 Code 3` | Useful against strict TCP-only firewalls; closed ports paradoxically prove host liveness. |
| **SCTP INIT Ping** | `-PY<port>` | L4 (SCTP) | Sends SCTP `INIT` chunk (default port `80`); expects `INIT-ACK` or `ABORT` | Used in telecom, VoIP, and SIGTRAN environments. |
| **No Ping (Treat Alive)** | `-Pn` | Skip Discovery | Bypasses host discovery and scans ports on every target IP directly | Essential when targets block all ICMP, TCP, and UDP ping probes. |

> [!NOTE]
> When running privileged Nmap scans across a **local subnet**, Nmap automatically uses **ARP Ping (`-PR`)**. Across **routed networks**, Nmap defaults to sending four probes: `ICMP Echo`, `TCP SYN` (443), `TCP ACK` (80), and `ICMP Timestamp`.

---

## 2. TCP Header Mechanics & The 6 Classic Flags

TCP operates at **Layer 4 (Transport Layer)**, delivering reliable, ordered, connection-oriented byte streams. The standard header is **20 bytes** (up to **60 bytes** with Options), and byte 13 carries the single-bit **Control Flags** that drive TCP state transitions and port scanning mechanics.

### TCP Header Layout

| Bit Offset (Row) | Bits 0–15 | Bits 16–31 | Security / Scanning Relevance |
| :--- | :--- | :--- | :--- |
| **0–31** | Source Port (16 bits) | Destination Port (16 bits) | Identifies endpoints; `--source-port 53` manipulates source port trust rules |
| **32–63** | Sequence Number (32 bits) | *(continued)* | Tracks byte order; initialized with pseudo-random ISN during `SYN` |
| **64–95** | Acknowledgment Number (32 bits) | *(continued)* | Confirms next expected byte (`ISN + 1` on handshake) |
| **96–127** | Data Offset (4) + Reserved (3) + NS/CWR/ECE + **URG ACK PSH RST SYN FIN** | Window Size (16 bits) | Control flags steer scan probes; Window Size aids OS fingerprinting & `-sW` scans |
| **128–159** | Checksum (16 bits) | Urgent Pointer (16 bits) | Integrity check over header + payload + pseudo-header; Urgent Pointer active if `URG=1` |
| **160+** | Options & Padding (0–40 bytes, e.g., MSS, Window Scale, SACK, Timestamps) | *(variable)* | Option ordering strongly distinguishes OS TCP/IP stacks |

### The 6 Classic Control Flags

| Flag | Full Name | Hex Bit | Core Purpose | CEH Module 03 Scanning Role |
| :---: | :--- | :---: | :--- | :--- |
| **URG** | Urgent | `0x20` | Marks out-of-band priority data referenced by the Urgent Pointer | Combined with `FIN` and `PSH` in the **Xmas Scan (`-sX`)** |
| **ACK** | Acknowledgment | `0x10` | Confirms received bytes; set on every packet after the initial `SYN` | Used in **ACK Scan (`-sA`)**, **Window Scan (`-sW`)**, and **Maimon Scan (`-sM`)** |
| **PSH** | Push | `0x08` | Flushes buffered bytes straight to the application without waiting for MSS fill | Combined with `FIN` and `URG` in the **Xmas Scan (`-sX`)** |
| **RST** | Reset | `0x04` | Aborts an invalid, unexpected, or refused session immediately | Signals **closed** port on `SYN`/inverse scans, **unfiltered** on `ACK` scans, or aborts `-sS` |
| **SYN** | Synchronize | `0x02` | Initiates a connection and synchronizes Initial Sequence Numbers (ISN) | Foundation of the 3-way handshake, **SYN Scan (`-sS`)**, and **Connect Scan (`-sT`)** |
| **FIN** | Finish | `0x01` | Signals sender has no more data; requests graceful teardown | Used in **FIN (`-sF`)**, **Xmas (`-sX`)**, and **Maimon (`-sM`)** scans |

> [!NOTE]
> RFC 3168 adds two congestion flags — **ECE (`0x40`)** and **CWR (`0x80`)** — plus RFC 3540 introduced experimental **NS** (later deprecated). For CEH 312-50, focus on the **6 classic control flags: `URG`, `ACK`, `PSH`, `RST`, `SYN`, `FIN`**.

### Flag Combinations vs. Individual Flags

> [!IMPORTANT]
> **Exam Clarification:** Labels such as `SYN-ACK`, `RST-ACK`, and `FIN-ACK` are **not** single flags. They indicate **multiple bits asserted simultaneously** in byte 13:
> - `SYN+ACK` = `0x02 | 0x10` = **`0x12`** (server accepts connection request on open port)
> - `RST+ACK` = `0x04 | 0x10` = **`0x14`** (host refuses connection on closed port)
> - `FIN+ACK` = `0x01 | 0x10` = **`0x11`** (graceful close ack, or Maimon `-sM` probe)
> - `FIN+PSH+URG` = `0x01 | 0x08 | 0x20` = **`0x29`** (Xmas Tree `-sX` probe)

### TCP 3-Way Handshake, Graceful Teardown & Abrupt Reset

Establishing a full-duplex TCP session requires synchronizing both sides' sequence numbers through the **3-way handshake** (`SYN → SYN+ACK → ACK`). Closing a session gracefully requires a **4-way teardown** (`FIN → ACK → FIN → ACK`) because each half of the duplex pipe closes independently, whereas `RST` kills the connection immediately and discards buffered data.

```mermaid
sequenceDiagram
    autonumber
    participant C as Client / Scanner
    participant S as Target Server (Port 443)

    Note over C,S: Phase A - 3-Way Handshake (Establish)
    C->>S: SYN (Seq=X)
    S->>C: SYN+ACK (Seq=Y, Ack=X+1)
    C->>S: ACK (Seq=X+1, Ack=Y+1)
    Note over C,S: Session ESTABLISHED (Full-Duplex Data)

    Note over C,S: Phase B - 4-Way Graceful Teardown (FIN)
    C->>S: FIN (Seq=U, Ack=V)
    S->>C: ACK (Seq=V, Ack=U+1)
    S->>C: FIN (Seq=W, Ack=U+1)
    C->>S: ACK (Seq=U+1, Ack=W+1)
    Note over C,S: Connection CLOSED Cleanly
```

| Dimension | `FIN` (Finish) | `RST` (Reset) |
| :--- | :--- | :--- |
| **Behavior** | Polite, cooperative half-close | Immediate, non-negotiable abort or refusal |
| **Buffered Data** | Flushed and delivered before closing | Discarded immediately |
| **Packet Count** | 4-packet exchange (`FIN / ACK / FIN / ACK`) | Single one-way packet |
| **Scanning Meaning** | Sent as an inverse probe (`-sF`) | Indicates closed port, unfiltered ACL, or `-sS` teardown |

---

## 3. All 6 Nmap Port States & Response Interpretation

Nmap does **not** report only "open" or "closed." It classifies every scanned port into one of **6 exact states** depending on what packet (or silence) comes back:

| # | Nmap Port State | Precise Meaning | Typical Trigger / Scan Type |
| :-: | :--- | :--- | :--- |
| **1** | **`open`** | An application is actively accepting TCP, UDP, or SCTP connections on this port | `SYN+ACK` (`-sS`/`-sT`), valid app reply (`-sU`), `INIT-ACK` (`-sY`), or `ΔIPID = +2` (`-sI`) |
| **2** | **`closed`** | Port is reachable (host is up), but **no** application is listening | `RST` / `RST+ACK` on TCP SYN/inverse scans, `ICMP Type 3 Code 3` on UDP (`-sU`), `ABORT` on SCTP |
| **3** | **`filtered`** | Packet filter, firewall, or network obstacle prevents Nmap from confirming open/closed | Silent timeout drop, or `ICMP Type 3` (Codes 0, 1, 2, 9, 10, 13) |
| **4** | **`unfiltered`** | Port is reachable, **but** Nmap cannot tell whether it is open or closed | `RST` returned in response to an **ACK (`-sA`)** probe (no stateful drop) |
| **5** | **`open\|filtered`** | Ambiguous: Nmap cannot distinguish open from firewall-dropped silence | No response on UDP (`-sU`), IP Protocol (`-sO`), FIN (`-sF`), NULL (`-sN`), or Xmas (`-sX`) scans |
| **6** | **`closed\|filtered`** | Ambiguous: Nmap cannot distinguish closed from filtered | Seen **exclusively in the IP ID Idle / Zombie Scan (`-sI`)** when `ΔIPID = +1` |

### Stimulus-Response Decision Logic

```mermaid
flowchart TD
    Probe["Send TCP SYN Probe"] --> Resp{"Response Received?"}
    Resp -- "SYN+ACK (0x12)" --> Open["OPEN (Service Listening)"]
    Resp -- "RST or RST+ACK (0x04 / 0x14)" --> Closed["CLOSED (Reachable, Nothing Listening)"]
    Resp -- "Timeout Drop or ICMP Type 3 (non-Code 3)" --> Filt["FILTERED (Firewall or ACL Blocking)"]

    style Probe fill:#0f172a,stroke:#3b82f6,color:#fff
    style Resp fill:#1e293b,stroke:#a855f7,color:#fff
    style Open fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#fff
    style Closed fill:#7f1d1d,stroke:#ef4444,stroke-width:2px,color:#fff
    style Filt fill:#78350f,stroke:#f59e0b,stroke-width:2px,color:#fff
```

### ICMP Type 3 Unreachable Codes

| ICMP Type / Code | Official Name | Nmap Interpretation |
| :---: | :--- | :--- |
| **Type 3, Code 0** | Net Unreachable | **`filtered`** |
| **Type 3, Code 1** | Host Unreachable | **`filtered`** |
| **Type 3, Code 2** | Protocol Unreachable | **`filtered`** (or `closed` on `-sO`) |
| **Type 3, Code 3** | **Port Unreachable** | **`closed`** (classic UDP `-sU` closed-port signal) |
| **Type 3, Code 9** | Destination Network Administratively Prohibited | **`filtered`** |
| **Type 3, Code 10** | Destination Host Administratively Prohibited | **`filtered`** |
| **Type 3, Code 13** | Communication Administratively Prohibited | **`filtered`** |

---

## 4. Complete Port Scan Comparison Matrix

| Scan Type | Nmap Flag | Probe Flags Sent | Root / Admin? | Open Port Reply | Closed Port Reply | Filtered Reply | Primary Purpose & Key Caveat |
| :--- | :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| **TCP Connect** | `-sT` | Full 3-way (`SYN → ACK`) | No | `SYN+ACK` (completes `ACK`) | `RST+ACK` | No reply / ICMP | Default unprivileged scan; reliable, slow, logged by apps |
| **TCP SYN (Half-Open)** | `-sS` | `SYN` (`0x02`) | Yes | `SYN+ACK` (scanner sends `RST`) | `RST+ACK` | No reply / ICMP | Default privileged scan; fast, avoids full app handshake |
| **ACK Scan** | `-sA` | `ACK` (`0x10`) | Yes | `RST` → **`unfiltered`** | `RST` → **`unfiltered`** | No reply / ICMP | **Maps stateful vs. stateless firewalls**; never detects `open` |
| **Window Scan** | `-sW` | `ACK` (`0x10`) | Yes | `RST` w/ non-zero window* | `RST` w/ zero window* | No reply / ICMP | *Only reliable on older OS quirks; most modern hosts report `closed` |
| **Maimon Scan** | `-sM` | `FIN+ACK` (`0x11`) | Yes | No reply (`open\|filtered`) | `RST` | ICMP Type 3 | Discovered by Uriel Maimon; relies on legacy BSD drop quirk |
| **FIN Scan** | `-sF` | `FIN` (`0x01`) | Yes | No reply (`open\|filtered`) | `RST` | ICMP Type 3 | Inverse RFC 793 scan; **fails on Windows / Cisco** |
| **NULL Scan** | `-sN` | None (`0x00`) | Yes | No reply (`open\|filtered`) | `RST` | ICMP Type 3 | Zero flags set; **fails on Windows / Cisco** |
| **Xmas Scan** | `-sX` | `FIN+PSH+URG` (`0x29`) | Yes | No reply (`open\|filtered`) | `RST` | ICMP Type 3 | Lit up like a Christmas tree; **fails on Windows / Cisco** |
| **UDP Scan** | `-sU` | Empty / proto payload | Yes | App reply (`open`) or none (`open\|filtered`) | `ICMP T3 C3` | Other ICMP T3 | Finds DNS (53), DHCP (67), NTP (123), SNMP (161); very slow |
| **Idle / Zombie Scan** | `-sI` | Spoofed `SYN` via Zombie | Yes | Zombie `ΔIPID = +2` | Zombie `ΔIPID = +1` (`closed\|filtered`) | Zombie `ΔIPID = +1` | Blind scan; target logs only Zombie IP; needs sequential IP ID |
| **SCTP INIT** | `-sY` | `INIT` chunk | Yes | `INIT-ACK` (`open`) | `ABORT` (`closed`) | No reply / ICMP | Telecom/SIGTRAN equivalent of TCP `-sS` |
| **SCTP COOKIE-ECHO** | `-sZ` | `COOKIE-ECHO` chunk | Yes | No reply (`open\|filtered`) | `ABORT` (`closed`) | ICMP Type 3 | Stealthier SCTP scan; bypasses some non-stateful filters |

### TCP Connect (`-sT`) vs. SYN Stealth (`-sS`)

```mermaid
sequenceDiagram
    autonumber
    participant N as Nmap Scanner (-sS)
    participant T as Target Host (Port 80)

    N->>T: SYN (raw socket)
    T-->>N: SYN+ACK (Port is OPEN)
    Note over N: Record port as OPEN
    N->>T: RST (Abort before ESTABLISHED)
    Note over T: Handshake incomplete - legacy app logs miss connection
```

| Comparison Factor | TCP SYN Scan (`-sS`) | TCP Connect Scan (`-sT`) |
| :--- | :--- | :--- |
| **Socket Mechanism** | Raw sockets (requires `root` / Admin) | OS `connect()` syscall (any user) |
| **Handshake** | Half-open (`SYN → SYN+ACK → RST`) | Full 3-way (`SYN → SYN+ACK → ACK → RST/FIN`) |
| **Speed & Stealth** | Faster; stealthier against simple app logs | Slower; always recorded by services & modern IDS |
| **Detection Reality** | **Still detected** by modern stateful firewalls & IDS/IPS | Trivially detected by firewalls, IDS, and app logs |

### Inverse TCP Scans (`-sF`, `-sN`, `-sX`), Maimon (`-sM`) & Windows Exception

Under **RFC 793**, a **closed** port receiving a segment without `RST` must reply with `RST`, while an **open** port receiving an unexpected packet lacking `SYN`, `RST`, or `ACK` must **silently drop** it. Scanners exploit this asymmetry to slip past simple stateless packet filters that only inspect `SYN` packets.

> [!WARNING]
> **Windows & Cisco RFC 793 Non-Compliance Trap:** Microsoft Windows, Cisco IOS, IBM OS/400, HP-UX, and MVS violate RFC 793 by replying with **`RST`** to `FIN`, `NULL`, `Xmas`, and `Maimon` probes **even when the port is open**. If an inverse scan marks *every* port `closed` on a host known to serve HTTP/SMB, you are likely scanning a **Windows** stack — confirm with `-sS` or `-sT`.

### ACK (`-sA`), Window (`-sW`), UDP (`-sU`) & SCTP (`-sY`, `-sZ`)

- **ACK Scan (`-sA`):** Sends an unsolicited `ACK` to test firewall statefulness. A **stateful** firewall notices no matching session exists and drops the packet (`filtered`). A **stateless** router (or no firewall) passes it through to the target, which replies `RST` (`unfiltered`). Note that `-sA` **never** distinguishes `open` from `closed`.
- **Window Scan (`-sW`):** Uses the same `ACK` probe as `-sA`, but inspects the 16-bit TCP Window field inside returning `RST` packets. On certain older systems, open ports returned a positive window size while closed ports returned zero; on modern stacks this is rare.
- **UDP Scan (`-sU`):** Because UDP is connectionless, an open port often stays silent (yielding `open|filtered`) unless Nmap sends a protocol-specific payload (e.g., DNS query on `53`, SNMP query on `161`). Closed ports return **`ICMP Type 3, Code 3`**. **RFC 1812** mandates ICMP error rate-limiting (e.g., Linux caps it at ~1 packet/second), making full 65,535-port UDP scans take hours unless scoped to top ports (`--top-ports 100`).
- **SCTP (`-sY` / `-sZ`):** Stream Control Transmission Protocol (used by SS7/Diameter/VoIP core networks) replaces TCP's 3-way handshake with a 4-way `INIT → INIT-ACK → COOKIE-ECHO → COOKIE-ACK` handshake. `-sY` mirrors SYN stealth (`INIT-ACK` = open, `ABORT` = closed); `-sZ` sends `COOKIE-ECHO` directly for quieter probing.

---

## 5. Idle / Zombie Scan (`-sI`) & IP ID Mechanics

Pioneered by Salvatore Sanfilippo (*Antirez*), the **Idle (Zombie) Scan (`-sI`)** is a blind side-channel scan in which the scanner **never sends a single packet from its own IP to the target**.

To qualify as a **Zombie**, an intermediary host must satisfy two strict requirements:
1. **Idle network profile:** Minimal or zero background traffic during the scan window.
2. **Predictable, globally incrementing IPv4 Identification (`IP ID`) field:** Every packet the Zombie sends increments its 16-bit `IP ID` (range `0–65,535`) by `+1`.

### Open vs. Closed/Filtered Target Scenarios

```mermaid
sequenceDiagram
    autonumber
    participant A as Attacker
    participant Z as Zombie (Idle Host)
    participant T as Target (Port OPEN)

    A->>Z: 1. Unsolicited SYN+ACK
    Z-->>A: 2. RST (IP ID = 31337)
    A->>T: 3. Spoofed SYN (Src IP = Zombie)
    T->>Z: 4. SYN+ACK (Port is OPEN)
    Z->>T: 5. Unsolicited SYN+ACK -> sends RST (IP ID = 31338)
    A->>Z: 6. Follow-up SYN+ACK
    Z-->>A: 7. RST (IP ID = 31339)
    Note over A: Delta = 31339 - 31337 = +2 -> Target Port is OPEN
```

```mermaid
sequenceDiagram
    autonumber
    participant A as Attacker
    participant Z as Zombie (Idle Host)
    participant T as Target (Port CLOSED or FILTERED)

    A->>Z: 1. Unsolicited SYN+ACK
    Z-->>A: 2. RST (IP ID = 31337)
    A->>T: 3. Spoofed SYN (Src IP = Zombie)
    T-->>Z: 4. RST (if closed) or Drop (if filtered) - Zombie ignores RST
    A->>Z: 5. Follow-up SYN+ACK
    Z-->>A: 6. RST (IP ID = 31338)
    Note over A: Delta = 31338 - 31337 = +1 -> CLOSED or FILTERED
```

| Observed Zombie `ΔIPID` | Deduced Port State | Why It Happened |
| :---: | :---: | :--- |
| **`+2`** | **`open`** | Target sent `SYN+ACK` to Zombie → Zombie emitted `RST` (`+1`), then replied to Attacker's check probe (`+1`) |
| **`+1`** | **`closed\|filtered`** | Target dropped packet or sent `RST` (ignored by Zombie); Zombie only replied to Attacker's check probe (`+1`) |
| **`> +2`** | **Inconclusive / Noisy** | Zombie generated unrelated traffic during the scan; pick a quieter Zombie |

### Modern Limitations

- **Randomized / Per-Host IP IDs:** Modern Windows, Linux, and macOS kernels randomize or hash `IP ID` values (**RFC 7739**), defeating delta prediction (older printers, legacy appliances, or embedded IoT gear sometimes remain vulnerable).
- **Egress Filtering (BCP 38 / RFC 2827):** Enterprise firewalls and ISPs drop outbound packets whose spoofed source IP does not belong to the sender's subnet.

---

## 6. Nmap Timing Templates, Checksums & Lab Syntax

### Timing Templates (`-T0` to `-T5`)

| Template | Name | Inter-Probe Delay / Pace | Exam & Lab Use Case |
| :---: | :--- | :--- | :--- |
| **`-T0`** | **Paranoid** | ~5 minutes (serial) | Ultra-slow IDS evasion; takes days for large scans |
| **`-T1`** | **Sneaky** | ~15 seconds (serial) | Low-and-slow threshold evasion against basic IDS |
| **`-T2`** | **Polite** | ~0.4 seconds (serial) | Reduces bandwidth & crash risk on fragile OT/legacy systems |
| **`-T3`** | **Normal** | Dynamic (default) | Balanced adaptive timing when no `-T` flag is specified |
| **`-T4`** | **Aggressive** | Fast (max TCP timeout 1.25s) | Standard for reliable LANs and authorized CTF/CEH labs |
| **`-T5`** | **Insane** | Very fast (max RTT cap 0.3s) | Extreme speed; risks missed ports on congested links |

### TCP Checksum Validation & `--badsum` IDS Detection

The TCP checksum is a **16-bit one's complement sum** calculated over the TCP header, payload, and a **12-byte IP Pseudo-Header** to confirm the segment reached the correct destination address:

| Pseudo-Header Field | Size | Purpose |
| :--- | :---: | :--- |
| **Source IPv4 Address** | 32 bits | Prevents misrouted packet acceptance |
| **Destination IPv4 Address** | 32 bits | Ensures delivery to intended host |
| **Zero (Reserved)** | 8 bits | Padding (`0x00`) for word alignment |
| **Protocol Number** | 8 bits | `6` for TCP (`17` for UDP) |
| **TCP Segment Length** | 16 bits | Combined TCP header + payload length in bytes |

```mermaid
flowchart LR
    P["Crafted Packet (--badsum)"] --> FW["Inline IDS / IPS / WAF"]
    FW --> H["Target OS Kernel"]
    H -- "Invalid Checksum" --> Drop["Target Silently Drops Packet"]
    FW -- "No Checksum Verification" --> Alert["Proxy / IDS Replies or Alerts"]

    style P fill:#0f172a,stroke:#3b82f6,color:#fff
    style FW fill:#78350f,stroke:#f59e0b,color:#fff
    style H fill:#1e293b,stroke:#a855f7,color:#fff
    style Drop fill:#064e3b,stroke:#10b981,color:#fff
    style Alert fill:#7f1d1d,stroke:#ef4444,color:#fff
```

Because real OS kernels **silently drop** packets with corrupt checksums, receiving any response or RST to `nmap --badsum` indicates an **inline firewall, IDS/IPS, or WAF** that failed to validate Layer-4 checksum integrity.

### Safe Lab CLI Reference

*Examples below use RFC 5737 documentation addresses (`192.0.2.0/24`) for authorized lab learning. For complete flag coverage, see the [Nmap Masterclass](../../tools/Nmap/README.md).*

```bash
# Host discovery only (ARP on local LAN, multi-probe across routed hops)
nmap -sn 192.0.2.0/24

# Fast privileged SYN scan with service version, OS detection, and default NSE scripts
nmap -sS -sV -O -sC -T4 192.0.2.10

# Firewall statefulness check (ACK scan) and focused UDP service check
nmap -sA -p 22,80,443 192.0.2.10
nmap -sU --top-ports 25 192.0.2.10

# Checksum integrity test for inline security device discovery
nmap --badsum -p 80,443 192.0.2.10
```

---

## 7. Hping3 & Scanning Tools Ecosystem

**Hping3** is a raw TCP/IP packet-crafting utility giving bit-level control over IP, TCP, UDP, and ICMP headers. It is used to test firewall rules, verify individual port responses, perform custom traceroutes, and validate IDS signatures in authorized labs.

| Hping3 Option | Function | Protocol Layer |
| :---: | :--- | :--- |
| `-1` / `-2` | ICMP mode / UDP mode (default is TCP) | L3 / L4 |
| `-S`, `-A`, `-F`, `-R`, `-P`, `-U` | Assert `SYN`, `ACK`, `FIN`, `RST`, `PSH`, `URG` flags individually or combined | TCP |
| `-p <port>` / `-c <count>` | Target port and fixed probe count | TCP/UDP |
| `-t <ttl>` / `-a <ip>` | Custom TTL value / spoofed source IP (requires raw socket & no BCP 38 block) | IPv4 |
| `-b` | Intentionally send bad checksum | L4 |
| `--traceroute` | Hop-by-hop path tracing using TCP/UDP/ICMP probes | L3 / L4 |
| `--rand-source` / flood options | High-rate stress-testing flags (strictly authorized DoS labs only; see Module 10) | L3 / L4 |

```bash
# Authorized lab check: send 3 SYN probes to TCP port 80 (flags=SA means open; RA means closed)
hping3 -S -p 80 -c 3 192.0.2.10

# Test whether a firewall drops unsolicited ACK packets on port 22
hping3 -A -p 22 -c 1 192.0.2.10

# Send a single Xmas-style probe (FIN+PSH+URG) to inspect RFC 793 response
hping3 -F -P -U -p 80 -c 1 192.0.2.10
```

| Tool Category | Representative Tools | CEH Exam Recognition |
| :--- | :--- | :--- |
| **CLI Scanners** | Nmap, Masscan, ZMap, Unicornscan, Hping3 | High-speed internet sweeps (Masscan/ZMap) vs. deep auditing (Nmap) |
| **Windows GUI Scanners** | NetScanTools Pro, Angry IP Scanner, MegaPing, SolarWinds | All-in-one GUI ping sweep, port scan, Whois, and traceroute suites |
| **Mobile Scanners** | Fing, Network Analyzer | Quick Wi-Fi LAN device & MAC vendor discovery |
| **Banner Grabbers** | `nc` (Netcat), `curl -I`, `telnet` (legacy), Nmap `-sV` | Manual and automated service header inspection |

---

## 8. OS Fingerprinting & Banner Grabbing

### Active vs. Passive OS Fingerprinting

| Approach | How It Works | Typical Tools | Stealth & Accuracy |
| :--- | :--- | :--- | :--- |
| **Active OS Fingerprinting** | Sends crafted TCP/UDP/ICMP probes and compares replies (ISN generation, TCP options order, Window, DF bit, TTL, ICMP quirks) against signature DB | `nmap -O`, Xprobe2, SinFP | High accuracy; noisy and easily logged by IDS/IPS |
| **Passive OS Fingerprinting** | Sniffs existing network traffic (no probes sent) and inspects `SYN` packet headers from live sessions | **p0f**, Wireshark, NetworkMiner, Zeek | Completely stealthy (zero packets sent); depends on observing live traffic |

### Default TTL, Window Size & DF Bit Reference

Because every Layer-3 router hop **decrements the IPv4 TTL by 1**, subtract the observed TTL from the nearest higher default (`64`, `128`, or `255`) to estimate both the **target OS family** and **hop distance** (e.g., `TTL=119` implies a Windows host ~`9` hops away).

| OS Family | Default Initial TTL | Common Initial TCP Window Sizes | DF (Don't Fragment) Bit |
| :--- | :---: | :--- | :---: |
| **Linux / Android / Modern macOS** | **`64`** | `5840`, `14600`, `29200`, `64240`, `65535` | Typically **`1`** (set) |
| **Microsoft Windows (Server / 10 / 11)** | **`128`** | `8192`, `64240`, `65535` | Typically **`1`** (set) |
| **Cisco IOS / Solaris / Network Appliances** | **`254` / `255`** | `4128` (Cisco), `8760`–`49640` (Solaris) | Varies (`0` or `1`) |

> [!TIP]
> **Exam Shortcut:** TTL values are almost always powers of two minus zero/one: **`64`** (Linux/Unix/macOS), **`128`** (Windows), **`255`** (Cisco IOS / Solaris / BSD network gear; some legacy devices report **`254`**). Window size and TCP options break ties when intermediate NAT or firewalls alter TTL.

### Active vs. Passive Banner Grabbing

- **Active Banner Grabbing:** Directly connects to an open port and reads its greeting or response header (e.g., `nmap -sV`, `curl -I https://example.com`, `nc -nv 192.0.2.10 22`, or legacy `telnet` to check SMTP/HTTP headers). Reveals exact software names and versions (e.g., `OpenSSH_9.6p1`, `Apache/2.4.58`) for CVE lookup in Module 05.
- **Passive Banner Grabbing:** Avoids touching the target directly by querying **Shodan**, **Censys**, **Netcraft**, analyzing archived error pages, or inspecting passively captured traffic.

---

## 9. Firewall/IDS Evasion, Proxy Chains & Network Diagramming

### Scan Evasion & Spoofing Concepts

Authorized red-team assessments evaluate whether perimeter controls catch evasive reconnaissance. Understanding these concepts is equally critical for blue-team tuning:

| Technique | Nmap Flag / Concept | Mechanism | Defensive Consideration |
| :--- | :---: | :--- | :--- |
| **Packet Fragmentation** | `-f` / `-ff` | Splits IP/TCP headers across tiny 8-byte or 16-byte fragments to obscure flags from stateless sensors | Modern IDS engines perform **stream/fragment reassembly** before matching |
| **Custom MTU** | `--mtu <val>` | Sets custom fragment size (must be a **multiple of 8**, e.g., `--mtu 24`) | Normalize/reassemble fragments at perimeter NGFW/IPS |
| **Decoy Scanning** | `-D d1,d2,ME` / `-D RND:10` | Mixes real probes with forged source IPs to bury the true scanner inside noise | Correlate across flow telemetry, MAC/switch ports, and ingress rules |
| **Source Port Spoofing** | `--source-port 53` / `-g 53` | Sets source port to trusted services (`53` DNS, `80`/`443` web, `20` FTP-data) to slip past misconfigured stateless ACLs | Enforce **stateful inspection**; never trust source port alone |
| **Timing Slowdown** | `-T0`, `-T1`, `--scan-delay` | Spaces probes over seconds/minutes to stay beneath rate-based alert thresholds | Use sliding-window behavioral correlation over hours/days |
| **Payload Padding** | `--data-length <n>` | Appends random bytes so probes stop looking like default 0-byte signatures | Alert on anomalous flags and connection ratios, not fixed sizes |
| **Randomized Targets / MAC** | `--randomize-hosts`, `--spoof-mac` | Breaks sequential `.1, .2, .3` sweep patterns; changes L2 OUI on local LAN | Track distinct `(src, dst_port)` entropy per subnet |
| **IP Source Routing** | LSR / SSR (IPv4 Option) | Attempts to force packets through attacker-chosen router hops | Disabled by default on modern routers (`no ip source-route`) |

### Routing Manipulation & Source Routing

- **Loose Source Routing (LSR):** Lists mandatory hops a packet must visit while permitting unlisted intermediate routers.
- **Strict Source Routing (SSR):** Forces an exact, unbroken hop sequence; packet drops if any hop is unreachable.
- **Related Path Threats:** Forged **`ICMP Type 5` Redirect** messages on LANs (redirecting hosts to a rogue gateway), internal OSPF/RIP route poisoning, and external **BGP hijacking** concepts (mitigated by RPKI and route filters).

### Proxy Chains, VPNs & Network Diagramming

To protect tester infrastructure or simulate remote adversaries during authorized engagements, traffic can traverse chained intermediaries:

```mermaid
flowchart LR
    Scanner["Authorized Scanner"] --> VPN["VPN Tunnel (Encrypted)"]
    VPN --> P1["Proxy 1 (SOCKS5)"]
    P1 --> P2["Proxy 2 (HTTP / SOCKS5)"]
    P2 --> Target["Target Perimeter (Sees Only Proxy 2 IP)"]

    style Scanner fill:#0f172a,stroke:#3b82f6,color:#fff
    style VPN fill:#1e293b,stroke:#06b6d4,color:#fff
    style P1 fill:#1e293b,stroke:#a855f7,color:#fff
    style P2 fill:#1e293b,stroke:#f59e0b,color:#fff
    style Target fill:#064e3b,stroke:#10b981,color:#fff
```

- **Proxy Chain Trade-offs:** Tools like `proxychains` or Tor typically support **TCP Connect (`-sT`)** only — raw socket scans (`-sS`, `-sU`, `-O`, `-sI`) cannot traverse standard SOCKS/HTTP proxies cleanly, and latency rises with each hop.
- **Network Diagramming:** Converting raw scan XML/outputs into visual topologies (using **Zenmap Topology**, **SolarWinds Network Topology Mapper**, **LanState**, or **Microsoft Visio**) exposes flat subnets, unintended DMZ bridges, shadow IT servers, and single points of failure.

---

## 10. Master CEH Scanning Decision Flowchart

```mermaid
flowchart TD
    Start["Target IP Range Known"] --> Disc{"Same Local LAN?"}
    Disc -- "Yes" --> ARP["ARP Ping (-PR) - Fastest & Most Reliable"]
    Disc -- "No" --> Multi["ICMP Echo/TS + TCP SYN/ACK Ping (-PE/-PP/-PS/-PA)"]
    ARP --> Live["Live Hosts Identified"]
    Multi --> Live
    Live --> Priv{"Have Root / Admin?"}
    Priv -- "No" --> Conn["TCP Connect (-sT) - Full 3-Way, Logged"]
    Priv -- "Yes" --> Goal{"Primary Objective?"}
    Goal -- "Fast Port Discovery" --> Syn["SYN Stealth (-sS) - Half-Open"]
    Goal -- "Firewall Statefulness" --> Ack["ACK Scan (-sA) - Unfiltered vs Filtered"]
    Goal -- "Stateless Filter Bypass (Non-Windows)" --> Inv["FIN / NULL / Xmas (-sF / -sN / -sX)"]
    Goal -- "Blind Third-Party Stealth" --> Idle["Idle / Zombie Scan (-sI) - IP ID Delta"]
    Goal -- "Connectionless Services" --> Udp["UDP Scan (-sU) - Expect ICMP T3 C3 if Closed"]
    Syn --> Enum["Banner Grab (-sV) & OS (-O) -> Module 04"]
    Conn --> Enum
    Inv --> Enum
    Idle --> Enum
    Udp --> Enum

    style Start fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style Live fill:#1e293b,stroke:#06b6d4,color:#fff
    style Syn fill:#064e3b,stroke:#10b981,color:#fff
    style Conn fill:#1e293b,stroke:#38bdf8,color:#fff
    style Ack fill:#1e293b,stroke:#a855f7,color:#fff
    style Inv fill:#78350f,stroke:#f59e0b,color:#fff
    style Idle fill:#450a0a,stroke:#ef4444,color:#fff
    style Udp fill:#1e293b,stroke:#10b981,color:#fff
    style Enum fill:#064e3b,stroke:#22c55e,stroke-width:2px,color:#fff
```

---

## CEH v13 AI Perspective

In **CEH v13**, AI transforms both offensive scan efficiency and defensive scan visibility:

- **AI-Enhanced Discovery & Prioritization:** Instead of blasting every host across all 65,535 ports, ML-assisted workflows combine passive OSINT (Module 02), ASN context, and early probe responses to predict high-value ports and dynamically adjust scan pacing to reduce network disruption.
- **LLM-Assisted Triage & Scripting:** Security engineers use AI copilots (such as ShellGPT/`sgpt` or local LLMs on sanitized XML output) to generate safe Nmap/NSE command templates, parse massive `-oX` scan files into Markdown asset tables, flag exposed legacy services, and draft remediation summaries.
- **Defensive AI & Behavioral Detection:** Modern NDR/SIEM platforms deploy anomaly detection to catch **low-and-slow (`-T0`/`-T1`) scans**, **decoy bursts (`-D`)**, and **distributed botnet sweeps** that slip beneath static single-IP rate limits by correlating fan-out entropy, session completion ratios, and historical baselines.

---

## Defense, Hardening & Detection Engineering

```mermaid
flowchart TD
    Def["Layered Scanning Defense"] --> FW["Stateful NGFW (Drop Unsolicited Packets & Normalize Fragments)"]
    Def --> IDS["IDS / IPS & NDR (Flag Flag Anomalies & Slow Fan-Out)"]
    Def --> RL["ICMP Rate Limiting & Egress Filtering (BCP 38)"]
    Def --> Hard["Hardening (Disable Source Routing, Strip Banners, Micro-Segment)"]
    Def --> Dec["Deception (Honeypots, LaBrea Tarpits, Port Knocking)"]

    style Def fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style FW fill:#1e293b,stroke:#10b981,color:#fff
    style IDS fill:#1e293b,stroke:#ef4444,color:#fff
    style RL fill:#1e293b,stroke:#06b6d4,color:#fff
    style Hard fill:#1e293b,stroke:#a855f7,color:#fff
    style Dec fill:#1e293b,stroke:#f59e0b,color:#fff
```

| Control Layer | Actionable Hardening Measure | Attack / Scan Mitigated |
| :--- | :--- | :--- |
| **Perimeter Firewall** | Enforce stateful inspection; deny inbound unsolicited traffic; disable trust based on source port `53`/`20` | `-sA`, `-sF`/`-sN`/`-sX`, `--source-port 53` |
| **Packet Normalization** | Reassemble IP fragments inline and drop overlapping/tiny anomalous fragments | `-f`, `--mtu` evasion |
| **Network Routers / ISP** | Enforce **BCP 38 / RFC 2827** egress filtering and disable source routing (`no ip source-route`) | `-sI` Idle Scan spoofing, `-D` decoys, LSR/SSR |
| **Host OS Stack** | Keep randomized IP ID generation enabled; rate-limit ICMP Type 3 (RFC 1812); block unneeded Type 8/13/17 inbound | Idle Scan (`-sI`), ICMP discovery, fast UDP sweeps |
| **Service Exposure** | Strip or generalize HTTP/SSH/SMTP version banners; restrict management ports (`22`, `3389`, `161`) to VPN/bastion; micro-segment | Banner grabbing, OS/service version profiling |
| **Deception & Friction** | Deploy **port knocking** (SPA) for sensitive services, **honeypots**, and **tarpits** (e.g., LaBrea zero-window TCP stalls) | Automated worm/scanner sweeps |

**Illustrative Defensive IDS Signatures (Suricata / Snort Documentation Examples):**

```text
# Detect TCP Xmas scan (FIN + PSH + URG set)
alert tcp any any -> $HOME_NET any (msg:"SCAN TCP Xmas Probe Detected"; flags:FPU; threshold:type threshold, track by_src, count 5, seconds 60; sid:1000301; rev:1;)

# Detect TCP NULL scan (zero control flags set)
alert tcp any any -> $HOME_NET any (msg:"SCAN TCP NULL Probe Detected"; flags:0; threshold:type threshold, track by_src, count 5, seconds 60; sid:1000302; rev:1;)

# Detect invalid TCP checksum probes (--badsum telemetry)
alert tcp any any -> $HOME_NET any (msg:"SCAN Invalid TCP Checksum Probe"; csum:invalid; sid:1000303; rev:1;)
```

**High-Value SIEM Detection Indicators:**
- Single source IP contacting **20+ distinct destination ports** within 60 seconds with near-zero completed handshakes (`SYN` ratio ≫ `ACK`).
- Spike in outbound **`ICMP Type 3, Code 3`** errors from internal hosts (indicates active UDP scanning).
- Inbound `TCP` packets bearing `FIN+PSH+URG`, `0x00`, or `FIN+ACK` without an established session in firewall state tables.

---

## High-Yield Exam Traps & Quick Distinctions

| Exam Topic / Question Pattern | Exact Answer to Pick | Common Trap (Distractor) |
| :--- | :--- | :--- |
| **Fastest & most reliable local LAN discovery** | **ARP Ping (`-PR`)** | ICMP Echo (`-PE`) — often blocked by host firewalls |
| **Which port state appears ONLY in Idle Scan (`-sI`)?** | **`closed\|filtered`** | `open\|filtered` (appears in UDP, FIN, NULL, Xmas) |
| **SYN Scan (`-sS`) teardown packet after `SYN+ACK`** | Scanner sends **`RST`** (half-open) | Scanner sends `ACK` (that's `-sT` full Connect!) |
| **Unprivileged user Nmap default scan** | **TCP Connect (`-sT`)** | `-sS` (requires raw socket / root privileges) |
| **Flags set in Xmas (`-sX`) / Maimon (`-sM`) / NULL (`-sN`)** | Xmas `FIN+PSH+URG` / Maimon `FIN+ACK` / NULL `none` | Thinking Xmas sets *all* 6 flags (wrong — only `FPU`!) |
| **All ports report `closed` on FIN/NULL/Xmas scan** | Target is **Windows** (or Cisco IOS / OS/400) | Thinking the host genuinely has zero open services |
| **Purpose of ACK Scan (`-sA`)** | **Map stateful vs. stateless firewall rules** (`filtered` vs `unfiltered`) | Claiming `-sA` discovers `open` ports |
| **Closed port reply during UDP Scan (`-sU`)** | **`ICMP Type 3, Code 3`** (Port Unreachable) | `RST+ACK` (TCP only!) |
| **Zombie `IP ID` delta for OPEN vs CLOSED/FILTERED** | **`+2` = OPEN**; **`+1` = CLOSED/FILTERED** | Reversing `+1` and `+2` or ignoring random IP IDs |
| **Default TTL: Linux vs Windows vs Cisco/Solaris** | Linux **`64`**, Windows **`128`**, Cisco/Solaris **`255`/`254`** | Mixing up `64` and `128`, or forgetting hop decrement |
| **Nmap `--badsum` returns a response** | **Inline IDS/IPS/WAF** is likely present | Target OS accepting corrupt TCP packets (OS drops them) |
| **Custom `--mtu` size rule** | Must be a **multiple of 8 bytes** (e.g., `8`, `16`, `24`) | Setting an arbitrary value like `--mtu 25` |
| **Why `--source-port 53` works on weak ACLs** | Stateless rules blindly trust **DNS reply** source port `53` | Claiming port `53` encrypts scan traffic |
| **Slowest / default / aggressive timing templates** | **`-T0`** Paranoid / **`-T3`** Normal (default) / **`-T4`** Aggressive | Assuming `-T1` is default or `-T5` is stealthy |

---

## Practice Check (3 Original 312-50-Style Questions)

**Q1.** A penetration tester runs `nmap -sX 192.0.2.50` against a corporate server previously confirmed to host HTTPS (`443`) and RDP (`3389`). Nmap reports every single port as `closed`. What is the most accurate conclusion?

<details>
<summary>Show Answer & Rationale</summary>

**Answer:** The target is running **Microsoft Windows** (or another non-RFC-793-compliant stack such as Cisco IOS).  
**Rationale:** Under RFC 793, open ports silently drop unexpected `FIN+PSH+URG` (Xmas) segments, producing `open|filtered`. Windows replies with `RST` to any invalid probe regardless of whether the port is open or closed, causing Nmap to falsely report every port as `closed`. Confirm with `-sS` or `-sT`.

</details>

**Q2.** During an authorized Idle Scan (`-sI`), the tester probes an idle legacy printer (Zombie) and records `IP ID = 41200`. After sending a spoofed `SYN` to port `8080` on the target server, a second probe to the Zombie returns `IP ID = 41202`. What does this indicate?

<details>
<summary>Show Answer & Rationale</summary>

**Answer:** Port `8080` on the target server is **`open`**.  
**Rationale:** The delta is `41202 - 41200 = +2`. One increment came from the Zombie sending an unsolicited `RST` back to the target after receiving the target's `SYN+ACK` (open port), and the second increment occurred when the Zombie replied to the tester's follow-up probe. A delta of `+1` would indicate `closed|filtered`.

</details>

**Q3.** A network administrator notices an analyst receiving `RST` responses to `nmap -sA -p 22,80,443 192.0.2.15`. Which port state does Nmap assign to those ports, and what does it reveal about the firewall?

<details>
<summary>Show Answer & Rationale</summary>

**Answer:** **`unfiltered`** — there is **no stateful firewall** blocking unsolicited `ACK` packets to those ports (either traffic is unfiltered or protected only by a stateless packet filter).  
**Rationale:** ACK scans (`-sA`) cannot tell `open` from `closed`. An `RST` reply only confirms the probe reached the target host and bounced back cleanly; a stateful firewall would silently drop the out-of-state `ACK` and produce `filtered`.

</details>

---

## Related Repository Resources

- [Nmap Masterclass](../../tools/Nmap/README.md) — deep-dive command cookbook, NSE scripts, and real-world scan outputs
- [Module 02 — Footprinting and Reconnaissance](../Module%2002/README.md) — gathering target ranges and passive OSINT before scanning
- [Module 04 — Enumeration](../Module%2004/README.md) — interrogating the open services discovered in this module
- [Module 05 — Vulnerability Analysis](../Module%2005/README.md) — mapping discovered banners and versions to CVEs/CVSS scores
- [CEH Exam Pattern & Practice Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) — full 312-50 blueprint and exam readiness drills

---

<div align="center">

[⬅️ Previous: Module 02 — Footprinting](../Module%2002/README.md) | [📖 CEH Hub](../README.md) | [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) | [Next: Module 04 — Enumeration ➡️](../Module%2004/README.md)

*Cyber-Blog • Educational Cybersecurity Reference*

</div>
