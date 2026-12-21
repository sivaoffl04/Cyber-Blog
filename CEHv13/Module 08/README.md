<div align="center">

![CEH v13 Module 08 Banner](../images/banners/module_08_banner.jpg)

# 🛡️ CEH v13 — Module 08: Sniffing
### Hub vs. Switch • Cleartext Protocols • Layer-2 & DNS Attacks • SPAN vs. TAP • Wireshark, tcpdump, tshark & Zeek • Switch Hardening

[![Module](https://img.shields.io/badge/Module-08%20of%2020-6366f1?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-2%20%7C%20Network%20%26%20Host-06b6d4?style=for-the-badge)](../README.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-D4%20%7C%2024%25%20(~30%20Qs)-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>A beginner-friendly, exam-ready guide to CEH v13 Module 08: Sniffing — explaining how network traffic is observed, why cleartext protocols expose secrets, and how Layer-2 attacks like MAC flooding, DHCP hijacking, ARP poisoning, and DNS spoofing work. It also covers legitimate traffic visibility with SPAN/TAPs, defensive packet analysis using Wireshark, tcpdump, tshark, and Zeek, AI-assisted NDR, and enterprise switch hardening.</b>
</p>

[📖 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Reference](./CEHv13%20-%20Module%2008%20-%20Sniffing.pdf) • [🏠 Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 08 Is Really About**
>
> **Sniffing** is simply listening to data frames moving across a network — like overhearing postcards mailed without envelopes. On the CEH 312-50 exam (and in real SOC work), four core ideas unlock almost every question:
> - **Hub (Passive) vs. Switch (Active):** A **hub** shouts every message to every port, so anyone can listen quietly. A **switch** sends messages only to the intended port, so an attacker must *actively trick* the network (or a defender must use SPAN/TAP) to see other people's traffic.
> - **MAC Flooding:** Overloading a switch's memory table (**CAM table**) with fake MAC addresses so it *fails open* and behaves like a noisy hub.
> - **ARP Poisoning (MitM):** Exploiting trust in ARP by convincing the victim *"I'm the router"* and convincing the router *"I'm the victim"* so traffic detours through the middle.
> - **Switch Defense Trio:** **Port Security** caps MAC addresses per port, **DHCP Snooping** blocks fake DHCP servers and builds a trusted lease table, and **Dynamic ARP Inspection (DAI)** rejects forged ARP packets using that table!

---

## Exam Blueprint Snapshot

| Blueprint Attribute | Official Detail |
| :--- | :--- |
| **Domain** | D4 — Network & Perimeter Hacking *(largest exam domain!)* |
| **Exam Weight** | **24%** (~30 of 125 questions across Modules 08–12) |
| **Sibling Modules** | [Module 09 — Social Engineering](../Module%2009/README.md) • Module 10 (DoS) • Module 11 (Session Hijacking) • Module 12 (Evading IDS/Firewalls) |
| **High-Yield Themes** | Hub vs. switch, promiscuous mode, passive vs. active sniffing, cleartext ports, CAM flooding, DHCP starvation vs. rogue server, ARP poisoning, DNS spoofing, Wireshark filters, sniffer detection |
| **Defensive Focus** | Port Security, DHCP Snooping, DAI, IP Source Guard, DNSSEC, 802.1X, TLS 1.3/SSH migration, AI-assisted NDR |
| **Study Companion** | [PCAP Analysis With Zeek](../../INE%20lab/PCAP%20Analysis%20With%20Zeek/README.md) |

---

## Table of Contents

- [1. Network Sniffing Fundamentals: Hub vs. Switch & Promiscuous Mode](#1-network-sniffing-fundamentals-hub-vs-switch--promiscuous-mode)
  - [Standard Mode vs. Promiscuous Mode](#standard-mode-vs-promiscuous-mode)
  - [Hub vs. Switch Forwarding Behavior](#hub-vs-switch-forwarding-behavior)
  - [Collision Domains vs. Broadcast Domains](#collision-domains-vs-broadcast-domains)
- [2. Sniffing Types: Hardware vs. Software & Passive vs. Active](#2-sniffing-types-hardware-vs-software--passive-vs-active)
- [3. Protocols Vulnerable in Cleartext](#3-protocols-vulnerable-in-cleartext)
- [4. Layer-2 & Naming Attacks](#4-layer-2--naming-attacks)
  - [MAC Attacks: MAC Flooding (CAM Overflow) & MAC Spoofing](#mac-attacks-mac-flooding-cam-overflow--mac-spoofing)
  - [DHCP Attacks: Starvation vs. Rogue DHCP Server](#dhcp-attacks-starvation-vs-rogue-dhcp-server)
  - [ARP Poisoning (Spoofing) & Man-in-the-Middle Mechanics](#arp-poisoning-spoofing--man-in-the-middle-mechanics)
  - [DNS Spoofing & Cache Poisoning Concepts](#dns-spoofing--cache-poisoning-concepts)
- [5. Legitimate Traffic Capture: SPAN / Port Mirroring vs. Network TAPs](#5-legitimate-traffic-capture-span--port-mirroring-vs-network-taps)
- [6. Defensive Packet Analysis: Wireshark, tcpdump, tshark & Zeek](#6-defensive-packet-analysis-wireshark-tcpdump-tshark--zeek)
  - [Tool Comparison](#tool-comparison)
  - [Essential Display & Defensive Capture Filter Logic](#essential-display--defensive-capture-filter-logic)
  - [Detecting Active Sniffers on the LAN](#detecting-active-sniffers-on-the-lan)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
  - [Switch Hardening Suite Architecture](#switch-hardening-suite-architecture)
  - [Defensive Switch Configuration Templates](#defensive-switch-configuration-templates)
  - [Encryption, Identity & SOC Detection Signals](#encryption-identity--soc-detection-signals)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

---

![CEH v13 Module 08 Quick-Revision Card](../images/cards/module_08_card.png)

---

## 1. Network Sniffing Fundamentals: Hub vs. Switch & Promiscuous Mode

A **packet sniffer** (network protocol analyzer) captures and decodes frames traveling across a wired or wireless segment. Defenders use sniffers for troubleshooting and threat hunting; attackers abuse them to steal unencrypted credentials, session identifiers, and metadata.

### Standard Mode vs. Promiscuous Mode

| NIC Mode | What the Hardware Accepts | Typical Use |
| :--- | :--- | :--- |
| **Standard (Non-Promiscuous)** | Frames addressed to its own burned-in MAC, broadcast (`FF:FF:FF:FF:FF:FF`), or joined multicast addresses | Normal workstation traffic |
| **Promiscuous Mode (Wired)** | **All frames reaching the interface**, ignoring destination MAC filtering | Troubleshooting, IDS/NDR sensors, packet sniffing |
| **Monitor Mode (Wireless)** | Raw 802.11 radio frames across channels even without associating to an AP | Wi-Fi auditing and wireless IDS (covered deeper in Module 16) |

### Hub vs. Switch Forwarding Behavior

```mermaid
flowchart LR
    subgraph HubLAN["Legacy Hub (Layer 1 - Passive Sniffing)"]
        HA["Host A"] --> HUB["Hub (repeats to all ports)"]
        HUB --> HB["Host B"]
        HUB --> HS["Observer (hears everything passively)"]
    end

    subgraph SwitchLAN["Modern Switch (Layer 2 - Active Needed)"]
        SA["Host A"] --> SW["Switch (CAM table unicast)"]
        SW --> SB["Host B (intended target)"]
        SW -. "Isolated" .-> SS["Other Port (sees unicast? No)"]
    end
```

### Collision Domains vs. Broadcast Domains

| Device | OSI Layer | Collision Domains | Broadcast Domains | Sniffing Impact |
| :--- | :---: | :--- | :--- | :--- |
| **Hub / Repeater** | Layer 1 | **1** shared domain | **1** domain | **Passive sniffing works** — every port receives every frame |
| **Switch** | Layer 2 | **1 per port** (isolated) | **1 per VLAN** | **Active sniffing** (or SPAN/TAP) required to see others' unicast traffic |
| **Router** | Layer 3 | **1 per interface** | **1 per interface** | Stops Layer-2 broadcasts from crossing subnets |

---

## 2. Sniffing Types: Hardware vs. Software & Passive vs. Active

```mermaid
flowchart TD
    Q{"Connected to a Hub, SPAN port, or TAP?"}
    Q -- "Yes" --> Passive["Passive Sniffing (listen only, zero injected frames)"]
    Q -- "No (ordinary switch port)" --> Active["Active Sniffing (must manipulate L2 traffic flow)"]
```

| Comparison | Option A | Option B |
| :--- | :--- | :--- |
| **Capture Medium** | **Hardware Sniffer:** Dedicated inline appliance/card capturing at line rate with minimal packet drops; ideal for high-speed core links and forensics, higher cost | **Software Sniffer:** Programs like Wireshark, `tcpdump`, `tshark`, or Zeek running on general-purpose OS hardware; flexible and free, may drop packets under heavy load |
| **Network Footprint** | **Passive Sniffing:** Only *receives* traffic (hubs, SPAN mirrors, TAPs); generates no attack frames, very hard to detect on the wire | **Active Sniffing:** *Injects* crafted frames/queries on switched networks (CAM flooding, ARP/DHCP/DNS spoofing); much easier for NDR/DAI/IDS to catch |

> [!NOTE]
> Even on a modern switch, passive listeners can still see **broadcast** frames (like ARP requests, DHCP discovers, LLMNR/mDNS) and **multicast** traffic belonging to their VLAN — just not private unicast flows between two other hosts unless forwarding is redirected.

---

## 3. Protocols Vulnerable in Cleartext

Encryption makes sniffing far less rewarding. Legacy protocols send usernames, passwords, community strings, or queries in **readable plaintext**, which any authorized or rogue observer on the path can reconstruct instantly.

| Cleartext Protocol | Default Port | Exposed Content | Secure Encrypted Replacement |
| :--- | :---: | :--- | :--- |
| **HTTP** | TCP 80 | Form logins, cookies, API payloads, web content | **HTTPS (TLS 1.3)** — TCP 443 |
| **FTP** | TCP 20 / 21 | Credentials and transferred files in plaintext | **SFTP** (SSH, TCP 22) or **FTPS** (TLS) |
| **Telnet** | TCP 23 | Interactive admin keystrokes and passwords | **SSHv2** — TCP 22 |
| **SMTP** | TCP 25 | Email headers, bodies, and legacy auth if unencrypted | **SMTPS / STARTTLS** — TCP 465 / 587 |
| **POP3** | TCP 110 | Credentials and downloaded email messages | **POP3S (TLS)** — TCP 995 |
| **IMAP** | TCP 143 | Credentials, mailbox folders, and messages | **IMAPS (TLS)** — TCP 993 |
| **SNMPv1 / v2c** | UDP 161 / 162 | Plaintext read/write community strings & device telemetry | **SNMPv3 (`authPriv`)** — encrypted & authenticated |
| **LDAP** | TCP 389 | Directory bind credentials and AD/user queries | **LDAPS (TLS)** — TCP 636 or StartTLS |

*Honorable mentions on the exam:* **DNS (UDP/TCP 53)** reveals visited hostnames unless protected by **DoT/DoH**, and legacy Unix tools (**`rlogin`/`rsh`**) transmit session data unencrypted.

---

## 4. Layer-2 & Naming Attacks

Because Layer-2 protocols were designed decades ago for speed and trust rather than authentication, switched LANs require explicit hardening against active interception.

### MAC Attacks: MAC Flooding (CAM Overflow) & MAC Spoofing

Switches map learned source MAC addresses to physical ports inside a finite hardware memory bank called the **CAM (Content Addressable Memory) table**.

```mermaid
flowchart TD
    M1["Flood of forged source MACs sent to switch port"] --> M2["CAM table reaches hardware capacity"]
    M2 --> M3["Switch enters fail-open behavior"]
    M3 --> M4["Unknown unicast frames are flooded out all VLAN ports"]
    M4 --> M5["Observer port captures traffic like a legacy hub"]
```

| Attack Variant | Mechanism | Goal | Classic Concept Tooling |
| :--- | :--- | :--- | :--- |
| **MAC Flooding (CAM Overflow)** | Rapidly sends thousands of frames with randomized source MACs to fill the CAM table | Force switch to **fail open** (flood traffic like a hub) or cause instability | `macof` (from the `dsniff` suite) |
| **MAC Spoofing** | Sets a device's source MAC to match another legitimate device's MAC | Bypass basic MAC filtering/NAC lists, hijack switch-port bindings, or impersonate a host | OS NIC configuration / spoofing utilities |

> [!WARNING]
> **Exam Trap:** A CAM table overflow does **not** normally shut down the entire switch — classic switches **fail open** and flood traffic out all ports on the VLAN (just like a hub).

### DHCP Attacks: Starvation vs. Rogue DHCP Server

Normal IP assignment uses the 4-step **DORA** handshake: **`D`iscover → `O`ffer → `R`equest → `A`cknowledge**.

| Attack | How It Works | Primary Impact | Classic Concept Tooling |
| :--- | :--- | :--- | :--- |
| **DHCP Starvation** | Floods the LAN with spoofed DHCP Discover messages using fake MACs until every IP lease in the legitimate server's pool is exhausted | **Denial of Service** — legitimate new clients cannot obtain IPs | `yersinia`, lease-exhaustion tools |
| **Rogue DHCP Server** | Unauthorized DHCP server races (often *after* starvation) to reply first with crafted Offer/Ack settings | **Man-in-the-Middle** — assigns attacker IP as **Default Gateway** and/or **DNS server** | Unauthorized DHCP daemon |

### ARP Poisoning (Spoofing) & Man-in-the-Middle Mechanics

**ARP (Address Resolution Protocol)** resolves an IPv4 address to a Layer-2 MAC address. Because ARP is **stateless and unauthenticated**, many endpoints accept unsolicited **Gratuitous ARP** updates and overwrite their cache silently.

```mermaid
sequenceDiagram
    participant Victim as "Victim Host"
    participant Interceptor as "Interceptor (IP Forwarding On)"
    participant Gateway as "Default Gateway"
    Interceptor-->>Victim: "Forged ARP: Gateway IP maps to Interceptor MAC"
    Interceptor-->>Gateway: "Forged ARP: Victim IP maps to Interceptor MAC"
    Victim->>Interceptor: "Outbound traffic meant for Gateway"
    Interceptor->>Gateway: "Forwards packet so connection stays alive"
    Gateway->>Interceptor: "Return traffic meant for Victim"
    Interceptor->>Victim: "Forwards reply (stealth MitM path)"
```

- **Why forwarding matters:** Without IP forwarding enabled on the intercepting host, packets arrive and drop — causing an obvious outage (DoS) instead of silent interception.
- **Conceptual tool families tested on CEH:** `arpspoof` (`dsniff`), **Ettercap**, and **Bettercap** automate ARP poisoning and protocol inspection. (On IPv6 LANs, **NDP Spoofing** plays the analogous role.)
- **Related Layer-2 awareness:** Attackers on unhardened switches also abuse **VLAN Hopping** (double-tagging or DTP trunk negotiation) and **STP Root Bridge manipulation** to redirect traffic — blocked by disabling unused ports/DTP and enabling BPDU Guard/Root Guard.

### DNS Spoofing & Cache Poisoning Concepts

Once a name lookup is tampered with, victims silently navigate to spoofed servers even if they type the correct domain name.

| Variant | Attacker Position | How It Works | Key Mitigation |
| :--- | :--- | :--- | :--- |
| **On-Path DNS Spoofing** | Already in MitM position (e.g., via ARP/rogue DHCP) | Intercepts client DNS query and races back a forged IP answer before the real resolver replies | Fix Layer-2 trust (DAI/Snooping) + DoT/DoH/DNSSEC |
| **DNS Cache Poisoning** | Can be off-path (targeting recursive resolver) | Tricks a DNS server into caching a bogus record (historically exploiting predictable Transaction IDs / ports — Kaminsky concept) | Source-port randomization + **DNSSEC** cryptographic validation |
| **LLMNR / NBT-NS / mDNS Poisoning** | Same broadcast domain | Answers failed local name lookups when DNS cannot resolve (links directly to [Module 06](../Module%2006/README.md)) | Disable LLMNR and NetBIOS over TCP/IP via GPO |

---

## 5. Legitimate Traffic Capture: SPAN / Port Mirroring vs. Network TAPs

Security teams and network engineers legally mirror traffic to feed IDS/NDR sensors, Zeek monitors, and troubleshooting tools.

```mermaid
flowchart LR
    subgraph SPAN["SPAN / Port Mirroring"]
        S1["Active Switch Ports"] --> SWM["Switch ASIC (copies frames)"]
        SWM --> MON1["Monitoring Port (IDS / Zeek)"]
    end

    subgraph TAP["Inline Network TAP"]
        T1["Router / Core Link"] --> SPL["Passive Optical or Copper TAP"]
        SPL --> T2["Core Switch"]
        SPL --> MON2["Rx and Tx Split (Zero Switch Load)"]
    end
```

| Criterion | SPAN / Port Mirroring (incl. RSPAN/ERSPAN) | Hardware Network TAP |
| :--- | :--- | :--- |
| **Deployment** | Software config on an existing managed switch | Dedicated physical splitter inserted inline on the link |
| **Full-Duplex Saturation** | Can drop packets when combined Rx+Tx exceeds 1 mirror port's speed | Captures **both directions** separately at full line rate |
| **Error / Runt Frames** | Often drops malformed Layer-1/2 frames before mirroring | Passes **every** frame (including corrupted/error frames) |
| **Switch Resource Impact** | Uses switch CPU/backplane buffers (lower priority under load) | **Zero** impact on switch CPU or routing |
| **Stealth & Security** | One-way mirror config possible; switch compromise could disable it | Passive optical TAPs cannot transmit back (true data diode) |
| **Cost & Flexibility** | Free and quick to reconfigure remotely (ERSPAN spans L3) | Higher hardware cost; requires brief physical cabling window |

---

## 6. Defensive Packet Analysis: Wireshark, tcpdump, tshark & Zeek

### Tool Comparison

| Tool | Interface | Best Defensive Use Case |
| :--- | :--- | :--- |
| **Wireshark** | Rich GUI | Interactive deep-dive protocol dissection, Follow TCP/TLS Stream, visual anomaly inspection |
| **`tcpdump`** | Lightweight CLI | Fast headless capture on Linux servers/sensors using compact BPF capture filters |
| **`tshark`** | Scriptable CLI | Same dissectors as Wireshark, ideal for automated field extraction and CSV/JSON statistics |
| **Zeek** | Network Security Monitor | Converts raw PCAP or live links into structured security logs (`conn.log`, `dns.log`, `http.log`, `ssl.log`, `weird.log`) |

> [!TIP]
> **Capture Filter vs. Display Filter (Classic Exam Distinction):**  
> A **capture filter** (BPF syntax like `port 53`) decides *what gets saved to disk* before buffering. A **display filter** (Wireshark syntax like `dns.flags.response == 1`) only *hides/shows* packets already captured — nothing is permanently discarded.

### Essential Display & Defensive Capture Filter Logic

| Defensive Investigation Goal | Wireshark Display Filter |
| :--- | :--- |
| **Focus on one host IP** | `ip.addr == 192.168.10.25` |
| **Focus on a subnet** | `ip.addr == 192.168.10.0/24` |
| **Spot TCP SYN scan probes (SYN only)** | `tcp.flags.syn == 1 and tcp.flags.ack == 0` |
| **Inspect DNS lookups & potential anomalies** | `dns.qry.name contains "example.org"` |
| **Spot duplicate / gratuitous ARP warnings** | `arp.duplicate-address-detected or arp.opcode == 2` |
| **Audit legacy unencrypted HTTP POSTs** | `http.request.method == "POST"` |
| **Review TLS handshake metadata (SNI/versions)** | `tls.handshake.type == 1` |
| **Hunt for cleartext management traffic** | `telnet or ftp or (snmp and snmp.version < 3)` |

*Safe, read-only defensive CLI examples (for inspecting authorized captures):*

```bash
# Capture DNS metadata defensively on a lab interface using a BPF capture filter
tcpdump -i eth0 -nn -s 0 -c 500 -w lab_dns.pcap port 53

# Inspect an existing PCAP file with Zeek-style summary fields using tshark
tshark -r lab_dns.pcap -T fields -e frame.time_relative -e ip.src -e dns.qry.name -e dns.a

# Check duplicate ARP replies inside an authorized capture
tshark -r lab_capture.pcap -Y "arp.opcode == 2"
```

### Detecting Active Sniffers on the LAN

Because a passive receiver tries to stay silent, defenders test for **promiscuous-mode side effects** on authorized subnets:

| Detection Technique | How It Works | What Gives the Sniffer Away |
| :--- | :--- | :--- |
| **Ping Method (Bogus MAC)** | Send an ICMP Echo Request to the suspect's **real IP** paired with a **fake/non-existent destination MAC** | A normal NIC drops the frame in hardware. A promiscuous NIC passes it to the OS kernel, which recognizes its IP and **sends an ICMP Reply**! |
| **ARP Cache Anomaly Test** | Send an ARP request to a near-broadcast/invalid MAC (e.g., `FF:FF:FF:FF:FF:FE` instead of true broadcast `FF:FF:FF:FF:FF:FF`) | Standard hosts ignore it; some promiscuous stacks process and answer it |
| **DNS Reverse-Lookup Test** | Inject traffic toward fake, unused IP addresses and watch the internal DNS server | Sniffers with automatic reverse-DNS name resolution enabled suddenly query PTR records for those fake IPs |
| **Latency / Timing Test** | Measure response time jitter under crafted broadcast bursts | Software packet processing on an overloaded host in promiscuous mode can respond noticeably slower |

---

## CEH v13 AI Perspective

Modern enterprise networks encrypt **85%+ of traffic with TLS 1.3**, which means traditional cleartext sniffing yields far less — so **AI-assisted Network Detection & Response (NDR)** focuses on *behavioral metadata* instead of decrypting every payload.

| AI-Assisted NDR Capability | What It Analyzes | Security Payoff |
| :--- | :--- | :--- |
| **Baseline East-West Flow Modeling** | Normal internal host-to-host pairings, port habits, byte ratios | Flags sudden lateral scans, ARP/DHCP churn, or unexpected internal relays |
| **Encrypted Traffic Fingerprinting** | TLS ClientHello/ServerHello metadata (e.g., **JA3 / JA4** fingerprints, packet sizes, timing) | Spots C2 beacons and malicious clients *without* breaking TLS privacy |
| **DNS Anomaly Detection** | Entropy of subdomains, query frequency, nxdomain spikes, rare TLDs | Catches DNS tunneling, DGA domains, and spoofed-TTL anomalies |
| **Automated PCAP & Zeek Log Triage** | Summarizes large captures and correlates `conn.log` + `dns.log` + `ssl.log` | Cuts SOC investigation time from hours to minutes |

> [!IMPORTANT]
> **Reality Check:** AI NDR complements — never replaces — Layer-2 hardening. Stop ARP poisoning and rogue DHCP **at the switch port** with deterministic controls (DAI/Snooping), then let NDR catch subtle higher-layer anomalies.

---

## Defense, Hardening & Detection Engineering

### Switch Hardening Suite Architecture

Notice the **dependency chain**: **DHCP Snooping** builds the binding table of legal `(MAC, IP, VLAN, Port)` leases that **Dynamic ARP Inspection (DAI)** and **IP Source Guard (IPSG)** depend on!

```mermaid
flowchart LR
    PS["1. Port Security (blocks MAC flooding)"] --> DS["2. DHCP Snooping (blocks rogue DHCP + builds binding DB)"]
    DS --> DAI["3. Dynamic ARP Inspection (blocks ARP poisoning)"]
    DS --> IPSG["4. IP Source Guard (blocks IP spoofing)"]
    IPSG --> NAC["5. 802.1X + TLS 1.3 / SSH / DNSSEC"]
```

| Layer-2 / Protocol Control | Attack Mitigated | How It Works |
| :--- | :--- | :--- |
| **Port Security** | MAC flooding & rogue switch plugging | Caps maximum learned MAC addresses per access port (e.g., 1–2) and shuts down/restricts violators |
| **DHCP Snooping** | Rogue DHCP servers & starvation (with rate limiting) | Marks uplink ports **trusted** and user ports **untrusted** (drops rogue Offer/Ack); logs legitimate leases into a Binding Database |
| **Dynamic ARP Inspection (DAI)** | ARP poisoning / spoofing | Checks every ARP frame on untrusted ports against the DHCP Snooping Binding DB (or static ARP ACLs) and drops mismatches |
| **IP Source Guard (IPSG)** | IP address spoofing | Filters non-DHCP-assigned source IPs on untrusted access ports using the Snooping DB |
| **IEEE 802.1X (NAC)** | Unauthorized physical devices plugging into jacks | Forces port-based authentication (RADIUS + certificates) before granting VLAN access |
| **DNSSEC** | DNS cache poisoning / forged DNS replies | Cryptographically signs DNS records so resolvers reject tampered responses |

### Defensive Switch Configuration Templates

*Vendor-neutral educational Cisco IOS-style reference snippets illustrating the hardening triad on an untrusted access port:*

```text
! 1. Global enable: DHCP Snooping & Dynamic ARP Inspection on VLAN 10
ip dhcp snooping
ip dhcp snooping vlan 10
ip arp inspection vlan 10

! 2. Trusted uplink port facing the legitimate DHCP server
interface GigabitEthernet0/48
 ip dhcp snooping trust
 ip arp inspection trust

! 3. Untrusted user access port with Port Security, Snooping limit, and IPSG
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10
 switchport port-security
 switchport port-security maximum 2
 switchport port-security violation shutdown
 ip dhcp snooping limit rate 15
 ip verify source
```

### Encryption, Identity & SOC Detection Signals

- **Retire cleartext protocols immediately:** Enforce TLS 1.3, SSHv2, SFTP, SNMPv3 (`authPriv`), LDAPS, and DoT/DoH across internal and external segments.
- **High-signal SOC / NDR alerts to monitor:**
  - Switch syslog **Port Security violation traps** or sudden spikes in unique source MACs.
  - Multiple IPs claiming the same MAC (or one MAC claiming the gateway IP) — classic **ARP poisoning** indicator.
  - Unexpected **`DHCPOFFER` / `DHCPACK`** frames originating from non-uplink access ports or rapid lease-pool exhaustion.
  - DNS replies containing suspiciously low TTLs, conflicting IPs for internal domains, or high-entropy subdomain bursts.
  - Any remaining TCP 21/23/80/389 or UDP 161 (v1/v2c) cleartext authentication traffic in Zeek `conn.log` / firewall logs.

---

## High-Yield Exam Traps & Quick Distinctions

| Exam Concept / Trap | Right Answer | Common Wrong Distractor |
| :--- | :--- | :--- |
| **What happens when a CAM table fills up?** | Switch **fails open** and floods frames like a hub | "The switch permanently reboots or powers off" |
| **Tool associated with CAM table flooding** | **`macof`** (`dsniff` suite) | `arpspoof` or `nmap` |
| **Fix for ARP poisoning** | **Dynamic ARP Inspection (DAI)** | Port Security (only limits MAC count!) |
| **Fix for Rogue DHCP servers** | **DHCP Snooping** (trusted uplink vs. untrusted access) | VLAN trunking or simple ACLs alone |
| **Dependency of DAI & IP Source Guard** | Both rely on the **DHCP Snooping Binding Database** | Relying on DNSSEC or STP |
| **Ping method to detect a sniffer** | Correct **IP** + **bogus MAC**; a reply exposes promiscuous mode | Sending a standard broadcast ping |
| **Capture filter vs. Display filter** | Capture filter (BPF) limits *what gets saved*; display filter hides *already-captured* packets | Claiming display filters delete packets from RAM/disk |
| **Passive vs. Active sniffing** | Passive = hub/SPAN/TAP (listen only); Active = switch manipulation (injects traffic) | Calling ARP poisoning "passive" |
| **SPAN vs. Network TAP** | **TAP** captures full-duplex + error frames with zero switch CPU load; **SPAN** can drop under load | Assuming SPAN always captures malformed Layer-1 frames |
| **DHCP Starvation vs. Rogue DHCP** | Starvation exhausts IP leases (DoS); Rogue hands out fake gateway/DNS (MitM) | Treating both as purely DoS |
| **DNS Spoofing vs. Cache Poisoning** | On-path racing replies vs. corrupting a recursive resolver's cache (**DNSSEC** mitigates tampering) | Saying HTTPS alone fixes DNS resolution |

---

## Practice Check (3 Original 312-50-Style Questions)

### Question 1
A network switch's port-security logs are silent because Port Security was never configured. Suddenly, every workstation on VLAN 20 starts receiving unicast traffic destined for other hosts, and latency spikes. Which attack most likely occurred?

- A) DNS cache poisoning
- B) MAC flooding (CAM table overflow)
- C) DHCP starvation
- D) Ping sniffer detection

<details>
<summary><b>Show Answer & Rationale</b></summary>

**Correct Answer: B — MAC flooding (CAM table overflow)**  
Flooding thousands of forged source MACs fills the switch's fixed CAM table, causing it to **fail open** and flood frames out all ports on the VLAN like a legacy hub. Enabling **Port Security** with a low MAC maximum prevents this.
</details>

### Question 2
An administrator enables **DHCP Snooping** with trusted uplinks to stop rogue DHCP servers. Now management asks which complementary switch feature validates ARP frames against that snooping binding database to stop Man-in-the-Middle ARP poisoning. Which feature should be enabled?

- A) Spanning Tree PortFast
- B) Dynamic ARP Inspection (DAI)
- C) DNSSEC validation
- D) MAC address aging timers

<details>
<summary><b>Show Answer & Rationale</b></summary>

**Correct Answer: B — Dynamic ARP Inspection (DAI)**  
**DAI** intercepts ARP packets on untrusted switch ports and verifies the sender MAC-to-IP mapping against the **DHCP Snooping Binding Database** (or static ARP ACLs), dropping forged ARP replies before they can poison victim caches.
</details>

### Question 3
A SOC engineer needs to monitor a congested 10 Gbps full-duplex core link for an NDR sensor and must capture **100%** of packets — including malformed error frames — with zero switch CPU overhead and no possibility of the sensor transmitting onto the core link. Which visibility option fits best?

- A) Local SPAN port on the access switch
- B) Software sniffer on an analyst laptop
- C) Passive optical Network TAP
- D) Promiscuous-mode ping sweep

<details>
<summary><b>Show Answer & Rationale</b></summary>

**Correct Answer: C — Passive optical Network TAP**  
A **passive optical TAP** splits light cleanly into separate receive/transmit feeds toward the sensor, imposing zero load on switch ASICs/CPU, passing error/runt frames, handling full-duplex line rate, and physically preventing outbound transmission onto the monitored link.
</details>

---

## Related Repository Resources

- 🧪 **Hands-On Lab Notes:** [PCAP Analysis With Zeek](../../INE%20lab/PCAP%20Analysis%20With%20Zeek/README.md)
- 📚 **Official Courseware PDF:** [Module 08 — Sniffing](./CEHv13%20-%20Module%2008%20-%20Sniffing.pdf)
- 🎯 **Exam Prep:** [CEH Exam Pattern & Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
- 🔗 **Adjacent Modules:** [Module 07 — Malware Threats](../Module%2007/README.md) • [Module 09 — Social Engineering](../Module%2009/README.md)
- 🗺️ **Navigation Hubs:** [CEH v13 Hub](../README.md) • [Cyber-Blog Root](../../README.md)

---

<div align="center">

[⬅️ Previous: Module 07 — Malware Threats](../Module%2007/README.md) • [📖 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [Next: Module 09 — Social Engineering ➡️](../Module%2009/README.md)

</div>
