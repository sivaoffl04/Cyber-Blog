# CEH v13 — Module 03 Important & Commonly Tested Questions: Scanning Networks

[Module Notes](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH Hub](../README.md) • [Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

> **Honest Blueprint v5.0 Framing:** All items below are originally written study concepts mapped to official EC-Council Certified Ethical Hacker (`CEH`) v13 (`312-50`) Blueprint v5.0 competencies — never verbatim leaked exam questions. **Module 03 (Scanning Networks)** sits inside **Domain 2: Reconnaissance Techniques — `21 / 125 questions (16.8% / ~17% rounded)` | HIGH Priority** (shared across Modules 02–04).

---

## 1. High-Yield Facts & Definitions Table

| Concept / Standard | High-Yield Definition & Role | Primary Defensive Control |
| :--- | :--- | :--- |
| **Host Discovery (`-sn` / `-PR`)** | Identifies live endpoints before port scanning; Address Resolution Protocol (`ARP`) Ping works best on local subnets. | Network segmentation and port security. |
| **Transmission Control Protocol (`TCP`) Handshake** | 3-way setup (`SYN`, `SYN+ACK`, `ACK`); 4-way close (`FIN`/`ACK`); immediate abort (`RST`). | Stateful firewall session tracking. |
| **Half-Open Scan (`-sS`)** | Privileged raw-socket scan sending `SYN` and aborting open replies with `RST`. | Intrusion Detection/Prevention System (`IDS`/`IPS`) correlation. |
| **TCP Connect (`-sT`)** | Unprivileged default scan completing the full OS `connect()` handshake. | Centralized connection logging and rate limits. |
| **Inverse Scans (`-sF`, `-sN`, `-sX`, `-sM`)** | Exploit Request for Comments (`RFC`) 793 silence on open ports; fail on Windows/Cisco stacks. | Stateful inspection dropping out-of-state packets. |
| **ACK & Window Scans (`-sA`, `-sW`)** | Map stateful vs. stateless packet filters (`filtered` vs. `unfiltered`). | Enforce strict stateful default-deny rules. |
| **UDP Scan (`-sU`)** | Connectionless probing; closed ports return Internet Control Message Protocol (`ICMP`) Type 3, Code 3. | Restrict exposed UDP services and rate-limit errors (RFC 1812). |
| **Idle / Zombie Scan (`-sI`)** | Blind scan inferring port state from an intermediary's IPv4 Identification (`IP ID`) delta (`+2` vs. `+1`). | Randomized `IP ID` (RFC 7739) and Best Current Practice (`BCP`) 38 egress filtering. |
| **Checksum Check (`--badsum`)** | Corrupt transport checksum dropped by OS kernels; replies reveal inline devices. | Ensure inline devices validate Layer 4 checksums. |
| **OS Fingerprinting** | Active probing vs. passive sniffing of Time to Live (`TTL`), TCP Window Size, and options. | Normalize egress packets and minimize banner disclosure. |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

**1. Why is ARP Ping (`-PR`) preferred over ICMP Echo (`-PE`) on local Ethernet segments?**
Local Layer 2 resolution does not depend on routable ICMP messages, which host firewalls commonly suppress. Because Ethernet requires ARP for frame delivery, live hosts normally respond regardless of Layer 3 ICMP policy.

**2. What distinguishes a TCP SYN scan (`-sS`) from a TCP Connect scan (`-sT`)?**
SYN scanning uses raw sockets (requiring elevated privileges) and aborts open handshakes with `RST` before completion, reducing application-layer session records. Connect scanning relies on standard OS `connect()` calls, requires no elevated privileges, and always completes the handshake.

**3. Why do FIN, NULL, Xmas, and Maimon scans misreport open ports on Windows hosts?**
Under RFC 793, open ports drop unexpected non-`SYN`/`RST`/`ACK` segments silently, while closed ports return `RST`. Non-compliant stacks (including Windows and Cisco IOS) respond with `RST` for both open and closed ports, causing false closed classifications.

**4. What exact question does an ACK scan (`-sA`) answer about a target perimeter?**
It distinguishes stateful filtering from stateless pass-through rather than identifying open applications. Dropped unsolicited `ACK` probes indicate stateful inspection (`filtered`), while returning `RST` packets indicate reachability (`unfiltered`).

**5. Why is the `closed|filtered` state unique to the Idle / Zombie scan (`-sI`)?**
The scanner measures side-channel `IP ID` changes on a third-party host rather than receiving replies directly from the target. Both silent firewall drops and target-side resets prevent an extra Zombie packet, making the two states indistinguishable.

**6. What two modern controls neutralize Idle (Zombie) scanning?**
Operating systems randomize or isolate IPv4 `IP ID` generation per connection (RFC 7739), eliminating predictable global counters. Simultaneously, network ingress/egress filtering (BCP 38 / RFC 2827) drops outbound packets bearing spoofed source addresses.

**7. Why are full 65,535-port UDP scans dramatically slower than TCP scans?**
Connectionless UDP ports frequently remain silent when open, forcing scanners to rely on timeouts and ICMP Port Unreachable errors (`Type 3, Code 3`) for closed ports. RFC 1812 rate-limits ICMP error generation, capping how fast negative confirmations arrive.

**8. How can a corrupt TCP checksum (`--badsum`) reveal an inline security appliance?**
Standard OS TCP/IP stacks validate the 16-bit checksum (covering header, payload, and pseudo-header) and silently drop invalid segments. Receiving any response therefore signals an inline IDS/IPS, firewall, or proxy responding without proper checksum validation.

**9. How does observed IPv4 TTL assist OS fingerprinting and hop estimation?**
Each router hop decrements TTL by one from the sender's starting default (`64` Linux/macOS, `128` Windows, `254`/`255` Cisco IOS/Solaris). Subtracting the observed value from the next higher default yields approximate hop distance alongside other stack signals.

**10. What operational rule governs custom fragment sizing with `--mtu`?**
IPv4 fragment offsets count in 8-byte blocks, so custom maximum transmission unit (`MTU`) sizes must be multiples of 8 bytes. Inline fragmentation reassembly and packet normalization neutralize attempts to hide control flags across tiny fragments.

**11. Why do source-port trust rules (e.g., permitting source port `53`) fail defensively?**
Stateless packet filters cannot verify whether an inbound segment corresponds to an authentic outbound query. Stateful inspection tracks full session tuples and rejects unsolicited packets claiming trusted service ports.

**12. How do high-level CEH v13 defensive tools catch low-and-slow (`-T0`/`-T1`) or decoy (`-D`) scans?**
Static per-source rate limits miss spaced probes and spoofed decoys, so modern network detection platforms analyze long-window fan-out entropy and failed handshake ratios. Correlating flow telemetry with authentication and stateful firewall logs surfaces distributed reconnaissance.

---

## 3. Top 5 Common Exam Traps

1. **Xmas Flag Count:** Xmas (`-sX`) asserts `FIN+PSH+URG` (`0x29`), not all six TCP flags.
2. **ACK Scan Purpose:** `-sA` maps firewall statefulness (`filtered` vs. `unfiltered`) and never identifies `open` ports.
3. **`open|filtered` vs. `closed|filtered`:** `open|filtered` occurs across UDP and inverse scans; `closed|filtered` appears solely in Idle scans (`-sI`).
4. **UDP Closed Reply:** Closed UDP ports emit `ICMP Type 3, Code 3` — never TCP `RST+ACK`.
5. **Default Timing & Unprivileged Scan:** Nmap defaults to `-T3` (Normal), and unprivileged users default to `-sT` rather than `-sS`.

---

## 4. Must-Memorize Quick Checklist

### Key Nmap Flags & Timing Templates
- `-sn` (host discovery only) | `-Pn` (skip discovery) | `-PR` (ARP) | `-PE`/`-PP`/`-PM` (ICMP Echo/Timestamp/Mask)
- `-sT` (Connect) | `-sS` (SYN) | `-sA` (ACK) | `-sW` (Window) | `-sM` (Maimon) | `-sF`/`-sN`/`-sX` (FIN/NULL/Xmas) | `-sU` (UDP) | `-sI` (Idle) | `-sY`/`-sZ` (SCTP)
- `-T0` Paranoid | `-T1` Sneaky | `-T2` Polite | `-T3` Normal (default) | `-T4` Aggressive | `-T5` Insane
- Evasion concepts: `-f` / `--mtu` (multiple of 8), `-D` (decoys), `--source-port 53`, `--badsum`, `--data-length`

### RFC 793 & Scan Reply Matrix
| Scan Type | Flags Sent | Open Reply | Closed Reply | Filtered Reply |
| :--- | :---: | :--- | :--- | :--- |
| **`-sT` / `-sS`** | `SYN` (`0x02`) | `SYN+ACK` | `RST+ACK` | Drop / ICMP T3 |
| **`-sA`** | `ACK` (`0x10`) | `RST` (`unfiltered`) | `RST` (`unfiltered`) | Drop / ICMP T3 |
| **`-sF` / `-sN` / `-sX`** | `FIN` / none / `FPU` | Silent (`open\|filtered`) | `RST` *(all on Win!)* | ICMP T3 |
| **`-sM`** | `FIN+ACK` (`0x11`) | Silent (`open\|filtered`) | `RST` | ICMP T3 |
| **`-sU`** | UDP payload | App reply / silent | `ICMP T3 C3` | Other ICMP T3 |
| **`-sI`** | Spoofed `SYN` | Zombie `ΔIPID = +2` | `ΔIPID = +1` (`closed\|filtered`) | `ΔIPID = +1` |

### Default Initial IPv4 TTL Values
- **`64`** — Linux, Android, modern macOS
- **`128`** — Microsoft Windows (client and server)
- **`254` / `255`** — Cisco IOS, Solaris, legacy network appliances

### Core Defensive Priorities (Reconnaissance / Discovery)
- Enforce stateful perimeter filtering, inline fragment reassembly, and BCP 38 egress filtering.
- Disable IP source routing (`no ip source-route`), keep `IP ID` randomization enabled, and strip unneeded service banners.

---

<div align="center">

[Module Notes](./README.md) | [Practice Exam](./PRACTICE_EXAM.md) | [Prev: Module 02 Important Qs](../Module%2002/IMPORTANT_AND_COMMON_QUESTIONS.md) | [Next: Module 04 Important Qs](../Module%2004/IMPORTANT_AND_COMMON_QUESTIONS.md)

</div>
