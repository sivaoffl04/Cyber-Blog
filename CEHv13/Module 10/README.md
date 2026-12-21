<div align="center">

![CEH v13 Module 10 Banner](../images/banners/module_10_banner.jpg)

# 🛡️ CEH v13 — Module 10: Denial-of-Service
### Phase 2 (Network & Host Hacking) • Blueprint Domain 4 (24% | ~30 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-10%20of%2020-06b6d4?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-2%20%7C%20Network%20%26%20Host-6366f1?style=for-the-badge)](../README.md#3-master-architecture--operational-lifecycle)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%204-f59e0b?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

**A plain-English, exam-ready guide to how attackers knock services offline — covering DoS, DDoS, DRDoS, botnet C2 models, volumetric floods, state exhaustion, amplification factors, Layer-7 low-and-slow attacks, PDoS, and Ransom DoS.**
**Learn how defenders protect availability using BGP Anycast scrubbing, SYN Cookies, BCP 38/uRPF anti-spoofing, rate limiting, RTBH, flow telemetry (sFlow/NetFlow), WAF challenges, and autoscaling playbooks.**

[📚 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📄 Module 10 PDF](./CEHv13%20-%20Module%2010%20-%20Denial-of-Service.pdf) • [🏠 Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 10 Is Really About**
> Picture a popular pizza shop that serves real customers all day. A **Denial-of-Service (DoS)** attack finds a way to block real customers without breaking into the kitchen: a **Volumetric** attack clogs the street outside with thousands of fake trucks (measured in `Gbps`/`Tbps`); a **Protocol** attack fills every order pad with fake half-finished phone calls (measured in `pps` — stopped by **SYN Cookies**); and an **Application-Layer** attack walks up to the counter and speaks *one word every ten seconds* so workers stay stuck waiting forever (measured in `rps` — like **Slowloris** and **RUDY**). Everything in this module targets the **Availability** pillar of the CIA triad.

---

## Exam Blueprint Snapshot

| Attribute | Value |
| :--- | :--- |
| **Blueprint v5.0 Domain** | **Domain 4 — Network & Perimeter Hacking** |
| **Domain Weight & Question Share** | **24% \| ~30 Questions** *(biggest domain on the 125-question `312-50` exam)* |
| **Sibling Modules in Domain 4** | Module 08 (Sniffing), Module 09 (Social Engineering), Module 11 (Session Hijacking), Module 12 (Evading IDS/Firewalls/Honeypots) |
| **Exam Priority Focus** | DoS vs. DDoS vs. DRDoS, botnet C2 models, Smurf vs. Fraggle, Ping of Death vs. Teardrop vs. Land, amplification protocols, Slowloris/RUDY, SYN Cookies, and BCP 38 |
| **CEH Practical Relevance** | Spotting anomalous traffic patterns in packet captures and flow logs (`SYN` spikes, fragmented offsets, reflected UDP ports, or slow HTTP headers) |

---

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. DoS vs. DDoS vs. DRDoS & Botnet Architecture](#1-dos-vs-ddos-vs-drdos--botnet-architecture)
  - [Impact on the Availability Pillar](#impact-on-the-availability-pillar)
  - [Comparing DoS, DDoS, and DRDoS](#comparing-dos-ddos-and-drdos)
  - [Botnet Architecture & C2 Models: IRC, HTTP & P2P](#botnet-architecture--c2-models-irc-http--p2p)
- [2. The 3 Core Attack Categories](#2-the-3-core-attack-categories)
- [3. Key Attacks Matrix & Protocol Mechanics](#3-key-attacks-matrix--protocol-mechanics)
  - [Master Key Attacks Matrix](#master-key-attacks-matrix)
  - [TCP SYN Flood & TCB Starvation](#tcp-syn-flood--tcb-starvation)
  - [Smurf, Fraggle, Land, Ping of Death & Teardrop](#smurf-fraggle-land-ping-of-death--teardrop)
  - [Amplification & Reflection Vectors: DNS, NTP, SSDP, Memcached & Chargen](#amplification--reflection-vectors-dns-ntp-ssdp-memcached--chargen)
  - [Application-Layer (L7) & Low-and-Slow Attacks](#application-layer-l7--low-and-slow-attacks)
- [4. Permanent DoS (PDoS) & Ransom DoS (RDoS)](#4-permanent-dos-pdos--ransom-dos-rdos)
  - [Permanent DoS (PDoS / Bricking / Phlashing)](#permanent-dos-pdos--bricking--phlashing)
  - [Ransom DoS (RDoS)](#ransom-dos-rdos)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
  - [AI-Enhanced Floods & Evasion](#ai-enhanced-floods--evasion)
  - [AI-Driven Telemetry & Automated Mitigation](#ai-driven-telemetry--automated-mitigation)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
  - [Layered DDoS Mitigation Architecture](#layered-ddos-mitigation-architecture)
  - [SYN Cookies, BCP 38 / uRPF & BGP Controls](#syn-cookies-bcp-38--urpf--bgp-controls)
  - [Rate Limiting, Geo-Blocking, WAF Challenges & Autoscaling](#rate-limiting-geo-blocking-waf-challenges--autoscaling)
  - [Flow Telemetry (sFlow / NetFlow) & Incident Response Playbook](#flow-telemetry-sflow--netflow--incident-response-playbook)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

---

![CEH v13 Module 10 Quick-Revision Card](../images/cards/module_10_card.png)

---

## 1. DoS vs. DDoS vs. DRDoS & Botnet Architecture

### Impact on the Availability Pillar

A **Denial-of-Service (DoS)** attack prevents legitimate users from accessing a network, host, or application by exhausting bandwidth, CPU, memory, state tables, or worker threads — directly attacking **Availability** in the CIA triad. Because attackers often blend multiple vectors simultaneously (*multi-vector DDoS*), defenders must distinguish single-source floods from distributed and reflected architectures.

### Comparing DoS, DDoS, and DRDoS

```mermaid
flowchart TD
    subgraph DOS["DoS (One-to-One)"]
        A1["Single Attacker"] --> V1["Victim Server"]
    end

    subgraph DDOS["DDoS (Many-to-One)"]
        BM["Botmaster / C2"] --> Z1["Zombie 1"]
        BM --> Z2["Zombie 2"]
        BM --> Z3["Zombie 3"]
        Z1 --> V2["Victim Server"]
        Z2 --> V2
        Z3 --> V2
    end

    subgraph DRDOS["DRDoS (Reflected + Amplified)"]
        A3["Attacker (Spoofs Victim IP)"] --> R1["Open DNS / NTP / Memcached"]
        R1 -->|"Large Reflected Reply"| V3["Victim Server"]
    end

    style DOS fill:#0f172a,stroke:#3b82f6,color:#ffffff
    style DDOS fill:#1e1b4b,stroke:#a855f7,color:#ffffff
    style DRDOS fill:#450a0a,stroke:#ef4444,color:#ffffff
```

| Model | Traffic Path | Source IP Spoofing Required? | Ease of Blocking |
| :--- | :--- | :--- | :--- |
| **DoS** | Single host floods victim directly | Optional (often unspoofed) | **Easiest** — block single source IP/prefix at edge ACL |
| **DDoS** | Compromised botnet hosts flood victim simultaneously | Optional (bots hold real IPs) | **Hard** — thousands to millions of distributed IPs |
| **DRDoS** *(Distributed Reflective DoS)* | Spoofed small requests sent to innocent public servers (reflectors) that bounce **larger** replies to the victim | **Yes** — attacker must spoof victim's IP | **Hardest** — floods arrive from legitimate servers (DNS, NTP, SSDP, Memcached) |

### Botnet Architecture & C2 Models: IRC, HTTP & P2P

A **botnet** is a network of compromised hosts (PCs, servers, routers, IoT devices) controlled remotely to launch coordinated floods:

- **Botmaster (Attacker):** Issues attack instructions (target, protocol, duration, intensity).
- **Command & Control (C2) Server / Handlers:** Intermediary coordination servers (*handlers* or *clients* in classic CEH multi-tier diagrams) that relay commands to hide the botmaster's real IP.
- **Zombies / Bots (Agents):** Infected devices executing the actual traffic flood — often unnoticed by their owners.

```mermaid
flowchart LR
    BM["Botmaster"] --> C2["Handlers / C2 Infrastructure"]
    C2 --> B1["Zombie / Agent 1 (IoT)"]
    C2 --> B2["Zombie / Agent 2 (PC)"]
    C2 --> B3["Zombie / Agent 3 (Server)"]
    B1 --> T["Target Victim"]
    B2 --> T
    B3 --> T

    style BM fill:#7f1d1d,stroke:#ef4444,color:#ffffff
    style C2 fill:#1e1b4b,stroke:#a855f7,color:#ffffff
    style T fill:#082f49,stroke:#06b6d4,color:#ffffff
```

| C2 Model | Protocol / Structure | Strengths for Attacker | Weakness / Takedown Point |
| :--- | :--- | :--- | :--- |
| **IRC (Centralized)** | Bots join a shared IRC channel and wait for operator commands | Very simple, low-latency, instant broadcast | Single point of failure; easy to detect via non-standard ports/signatures & sinkhole |
| **HTTP / HTTPS (Centralized)** | Bots periodically poll a web server (pull model) over ports 80/443 | Blends with normal web traffic; encrypted with TLS | Central domain/IP can still be seized or sinkholed (mitigated by DGA/Fast-Flux) |
| **P2P (Decentralized Mesh)** | Every bot acts as both client and peer relay with no central server | **No single point of failure**; very resilient against takedowns | Slower command propagation and harder to upgrade or coordinate tightly |

---

## 2. The 3 Core Attack Categories

CEH organizes every DoS/DDoS vector into **three layers** based on *what resource runs out first* and *how traffic is measured*:

| Category | OSI Layer | Primary Metric | Resource Exhausted | Representative Attacks |
| :--- | :---: | :---: | :--- | :--- |
| **1. Volumetric** | L3 / L4 | **`Gbps` / `Tbps`** *(bits/sec)* | Upstream ISP transit pipe & link bandwidth | UDP Flood, ICMP Flood, DNS/NTP/SSDP/Memcached Amplification |
| **2. Protocol / State-Exhaustion** | L3 / L4 | **`pps`** *(packets/sec)* | OS TCP backlogs, firewall/NAT state tables, load-balancer tables | SYN Flood, Ping of Death, Teardrop, Land, Smurf, Fraggle |
| **3. Application-Layer (L7)** | L7 | **`rps`** *(requests/sec)* | Web worker threads, CPU cycles, RAM, database connection pools | HTTP GET/POST Flood, Slowloris, Slow HTTP POST (RUDY) |

> [!NOTE]
> **Exam tip:** Volumetric floods choke the *highway* (`bps`). Protocol attacks choke the *tollbooth state table* (`pps`). Application-layer attacks choke the *workers inside the building* (`rps`) — often using surprisingly little bandwidth!

---

## 3. Key Attacks Matrix & Protocol Mechanics

### Master Key Attacks Matrix

| Attack | Category | Protocol / Port | Core Mechanism | Signature / Clue | Best Primary Defense |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SYN Flood** | Protocol | TCP (any open port) | Sends spoofed `SYN`s, never sends final `ACK`; fills half-open TCB backlog | Surge of `SYN-RECEIVED` states, high `pps` | **SYN Cookies** + backlog tuning |
| **ICMP Flood** | Volumetric | ICMP (Type 8 Echo) | Overwhelms target CPU/bandwidth with continuous Echo Requests | High ICMP volume with mismatched sources | Rate limiting / ISP scrubbing |
| **UDP Flood** | Volumetric | UDP (random ports) | Sends massive UDP streams to random ports; host wastes CPU replying ICMP Port Unreachable | Huge stateless UDP ingress | Anycast scrubbing, UDP rate limiting |
| **Smurf** | Volumetric / Amplified | ICMP (Directed Broadcast) | Spoofs victim IP, sends ICMP Echo to third-party broadcast address | Flood of **ICMP Echo Replies** from many innocent hosts | Disable IP directed broadcasts (`no ip directed-broadcast`) + BCP 38 |
| **Fraggle** | Volumetric / Amplified | UDP `7` (Echo) / `19` (Chargen) | Broadcast reflection variant of Smurf using **UDP** instead of ICMP | Storm of UDP replies from broadcast subnet | Disable directed broadcast + block UDP 7/19 + BCP 38 |
| **Ping of Death** | Protocol | ICMP / IPv4 | Fragmented ICMP packet reassembles to **> 65,535 bytes**, overflowing legacy buffers | Reassembled IP packet exceeds 65,535 bytes | Patch OS/network stack + strict fragment checks |
| **Teardrop** | Protocol | IPv4 Fragmentation | Sends **overlapping/malformed fragment offset** values to crash reassembly code | Overlapping fragment offsets in PCAP | Patch OS/stack + firewall fragment reassembly |
| **Land Attack** | Protocol | TCP | Spoofs **source IP = destination IP** (and often matching port), causing self-response loop | Packet where `src_ip == dst_ip` | Drop packets matching own IP at perimeter + patch OS |
| **Slowloris** | Application (L7) | HTTP (TCP `80`/`443`) | Opens many TCP sockets, sends **incomplete headers** slowly, never ends with `\r\n\r\n` | Many long-lived connections, tiny bandwidth | Reverse proxy, short header timeouts, connection caps |
| **Slow HTTP POST (RUDY)** | Application (L7) | HTTP (TCP `80`/`443`) | Declares huge `Content-Length`, drip-feeds **1 byte** at a time over slow POST body | Long open POST requests with minimal byte rate | Reverse proxy, minimum body-rate limits, WAF |
| **HTTP Flood** | Application (L7) | HTTP/HTTPS | Valid-looking `GET`/`POST` bursts aimed at uncached search, login, or DB queries | Spike in `rps`, healthy L4 handshake, DB CPU 100% | CDN caching, WAF bot challenges, rate limiting |

### TCP SYN Flood & TCB Starvation

During a normal TCP 3-way handshake, receiving a `SYN` causes the server to reserve a **Transmission Control Block (TCB)** in memory, reply with `SYN-ACK`, and wait in the **`SYN-RECEIVED`** state. In a SYN flood, spoofed `SYN` packets arrive continuously without ever completing the final `ACK`, saturating the backlog queue so real users are dropped:

```mermaid
sequenceDiagram
    participant Att as "Attacker (Spoofed IPs)"
    participant Srv as "Victim Server (TCB Queue)"
    participant Leg as "Legitimate Client"

    Att->>Srv: "SYN (Spoofed Source IP #1)"
    Srv->>Srv: "Allocates TCB #1 (SYN-RECEIVED)"
    Att->>Srv: "SYN (Spoofed Source IP #2)"
    Srv->>Srv: "Allocates TCB #2 (SYN-RECEIVED)"
    Att->>Srv: "Thousands more spoofed SYNs..."
    Srv->>Srv: "SYN Backlog Full (100% Capacity)"
    Leg->>Srv: "Valid SYN Request"
    Srv--xLeg: "DROPPED (Service Unavailable)"
```

### Smurf, Fraggle, Land, Ping of Death & Teardrop

Quick mental anchors keep these five classic CEH exam favorites straight:

- **Smurf vs. Fraggle:** Both target an intermediary network's **broadcast address** with the victim's spoofed source IP. **Smurf = ICMP**; **Fraggle = UDP** (ports `7` Echo and `19` Chargen).
- **Ping of Death vs. Teardrop:** Both abuse IPv4 fragmentation. **Ping of Death = oversized total packet (`> 65,535 bytes`)**; **Teardrop = overlapping fragment offsets** that confuse reassembly math.
- **Land Attack:** Sets **`Source IP == Destination IP`** (and typically identical port), causing vulnerable legacy stacks to enter an infinite reply loop against themselves.

### Amplification & Reflection Vectors: DNS, NTP, SSDP, Memcached & Chargen

UDP amplification works because connectionless UDP does not verify the sender's IP, letting a tiny spoofed query trigger a huge reflected reply:

```text
Amplification Factor  =  Response Payload Size  /  Request Payload Size
```

| Protocol / Service | UDP Port | Typical Amplification Factor* | Abused Mechanism | Primary Hardening |
| :--- | :---: | :---: | :--- | :--- |
| **Memcached** | `11211` | **~10,000x – 51,000x** | Unauthenticated key-fetch replies return massive cached blobs from a tiny query | Disable UDP support, bind to localhost/VPC, block `11211` externally |
| **NTP (`monlist`)** | `123` | **~200x – 556x** | Legacy `monlist` command returns up to the last 600 client IPs per query | Upgrade NTP / disable `monlist` (`noquery` / `disable monitor`) |
| **Chargen** | `19` | **~358x** | Character Generator Protocol returns continuous ASCII character streams | Disable legacy Chargen service completely; filter port `19` |
| **DNS (EDNS0 / `ANY`)** | `53` | **~28x – 70x** | Open recursive resolvers reflect large `ANY`/DNSSEC records to spoofed IP | Restrict recursion to internal clients; Response Rate Limiting (RRL) |
| **SSDP** | `1900` | **~30x** | Exposed UPnP/IoT devices respond to discovery probes with verbose XML info | Disable UPnP/SSDP on WAN interfaces; egress/ingress ACLs |

*\*Approximate real-world amplification ranges vary by payload and server configuration — remember **Memcached** is by far the largest (~50,000x), followed by **NTP `monlist`** (~500x) and **Chargen** (~358x).*

### Application-Layer (L7) & Low-and-Slow Attacks

Unlike giant volumetric blasts, **low-and-slow** attacks quietly starve web servers (especially thread-per-connection architectures) with tiny bandwidth:

- **Slowloris:** Opens hundreds or thousands of valid TCP connections, sends partial HTTP request headers, drip-feeds dummy headers before timeout expiry, and **never sends the terminating blank line (`\r\n\r\n`)** — tying up worker threads until new users are rejected.
- **Slow HTTP POST (RUDY — "R-U-Dead-Yet"):** Targets form/POST endpoints by declaring a huge `Content-Length` header and then transmitting the request body **one byte at a time** at slow intervals, holding server threads open indefinitely.
- **HTTP Flood (GET/POST):** Triggers thousands of legitimate-looking requests per second against expensive, uncached pages (search queries, login endpoints, report exports) to exhaust backend application workers and database pools.

```mermaid
flowchart LR
    C["Slowloris Client"] --> H1["Opens Valid TCP Port 80/443"]
    H1 --> H2["Sends Partial Headers Only (No Blank Line End)"]
    H2 --> H3["Sends Keep-Alive Dummy Header Periodically"]
    H3 --> H4["Server Worker Pool Hits Max Capacity"]
    H4 --> U["Legitimate Users Wait or Time Out"]

    style C fill:#7f1d1d,stroke:#ef4444,color:#ffffff
    style H4 fill:#1e1b4b,stroke:#f59e0b,color:#ffffff
    style U fill:#0f172a,stroke:#64748b,color:#ffffff
```

---

## 4. Permanent DoS (PDoS) & Ransom DoS (RDoS)

### Permanent DoS (PDoS / Bricking / Phlashing)

Unlike normal DoS attacks that end when the flood stops, **Permanent DoS (PDoS)** — also called **bricking** or **phlashing** — physically damages hardware or corrupts device firmware (routers, printers, IP cameras, PLCs, IoT gear) so severely that the device **cannot boot again** and must be replaced or manually reflashed.

- **Common Causes:** Pushing corrupted/malicious firmware updates over exposed management interfaces using default credentials, or abusing hardware thermal/flash-write limits.
- **Key Defense:** Signed firmware verification, removing default passwords, isolating management planes (VLAN/VPN), and disabling remote firmware upgrades over the public Internet.

### Ransom DoS (RDoS)

**Ransom DoS (RDoS)** is an extortion campaign where threat actors threaten to launch — or briefly trigger a demonstration wave of — a DDoS attack unless the organization pays a cryptocurrency ransom.

- **How Defenders Respond:** Law enforcement and CISA advise **never paying** (payment does not guarantee immunity and marks the victim as willing to pay). Immediately notify your ISP/scrubbing provider, pre-position Anycast mitigation, preserve extortion emails as evidence, and follow your incident response playbook.

---

## CEH v13 AI Perspective

Modern DoS warfare pits automated, adaptive botnets against ML-driven edge defenses that react in milliseconds rather than waiting for manual firewall rules.

### AI-Enhanced Floods & Evasion

- **Adaptive Multi-Vector Orchestration:** Automated agents monitor target response latency and HTTP status codes in real time, shifting smoothly between UDP spikes, TLS handshakes, and targeted API queries the instant one vector gets blocked.
- **Human-Like L7 Bot Traffic:** AI-assisted HTTP floods vary User-Agents, mouse/timing cadence, session navigation paths, and geographic proxies to blend seamlessly with real shoppers and bypass static rate-limit thresholds.
- **Target Reconnaissance:** Automated discovery identifies uncached API routes, GraphQL depth limits, or expensive database search parameters so fewer requests produce maximum CPU strain.

### AI-Driven Telemetry & Automated Mitigation

- **Baseline & Anomaly Detection:** ML models continuously learn normal hourly/seasonal baselines across `bps`, `pps`, `rps`, TCP flag ratios, and ASN mixes — surfacing subtle volumetric ramps or low-and-slow thread creep early.
- **Dynamic Rule Synthesis:** Modern scrubbing platforms and WAFs automatically generate temporary rate-limiting rules, TLS/JA3+ fingerprint blocks, or BGP Flowspec filters during an active event.
- **Predictive Autoscaling:** Cloud telemetry distinguishes real marketing traffic surges from abusive floods so autoscalers serve real buyers without bankrupting the organization on runaway compute bills.

---

## Defense, Hardening & Detection Engineering

No single firewall blocks a terabit DDoS. Production availability relies on **pushing traffic absorption outward** toward the largest pipes while hardening every host against cheap state and L7 exhaustion.

### Layered DDoS Mitigation Architecture

```mermaid
flowchart LR
    T["Mixed Traffic (Clean + DDoS)"] --> A["Anycast CDN / Scrubbing Center"]
    A -->|"Drop Volumetric & Bad L3/L4"| B["ISP Edge (BCP 38 / RTBH / Flowspec)"]
    B --> C["WAF & Rate Limiter (L7 Bot Challenges)"]
    C --> D["Reverse Proxy & Load Balancer (Short Timeouts)"]
    D --> E["Origin Servers (SYN Cookies + Autoscaling)"]

    style T fill:#7f1d1d,stroke:#ef4444,color:#ffffff
    style A fill:#1e1b4b,stroke:#a855f7,color:#ffffff
    style B fill:#082f49,stroke:#06b6d4,color:#ffffff
    style C fill:#0f172a,stroke:#3b82f6,color:#ffffff
    style E fill:#064e3b,stroke:#22c55e,color:#ffffff
```

### SYN Cookies, BCP 38 / uRPF & BGP Controls

- **SYN Cookies (`RFC 4987`):** Defeats TCP SYN flood TCB starvation. Instead of allocating RAM on every incoming `SYN`, the server cryptographically hashes connection details (IPs, ports, timestamp, secret key) into the **32-bit Initial Sequence Number (ISN)** of its `SYN-ACK`. Only when a real client replies with `ACK` (`ISN + 1`) does the server validate the cookie and allocate a TCB — spoofed `SYN`s cost **zero backlog memory**.
- **BCP 38 (`RFC 2827`) & uRPF (`RFC 3704`):** *Ingress/Egress Anti-Spoofing*. ISPs and edge routers verify that packets arriving from a customer interface use a source IP genuinely assigned to that network (via **Unicast Reverse Path Forwarding** — strict or feasible-path mode). Eliminating spoofing breaks Smurf, Fraggle, Land, and UDP reflection attacks at the source.
- **Anycast CDN / Scrubbing Centers:** Advertise the same IP prefix globally across dozens of Points of Presence (PoPs). Huge floods hit the nearest scrubbing center instead of overwhelming one datacenter; clean traffic returns over protected tunnels (e.g., GRE).
- **BGP Blackholing / RTBH (Remotely Triggered Black Hole):** Last-resort "save the neighborhood" move that instructs upstream ISP routers to drop *all* traffic to a single flooded IP into `Null0`. Protects collateral infrastructure at the cost of temporarily blacking out that victim IP (use **BGP Flowspec** for finer surgical filters when supported).

### Rate Limiting, Geo-Blocking, WAF Challenges & Autoscaling

- **Rate Limiting:** Enforces token-bucket / sliding-window caps per IP, subnet, session, or API key — protecting login, search, and expensive POST routes from bursts.
- **Geo-Blocking:** Temporarily blocks traffic from countries or ASNs outside your legitimate customer footprint during an active regional surge (use carefully to avoid blocking traveling users or VPNs).
- **WAF L7 Challenges:** Deploys lightweight JavaScript/browser integrity checks, TLS fingerprinting, managed bot scores, and CAPTCHAs only when traffic looks anomalous — separating headless bots from real browsers.
- **Reverse Proxy & Autoscaling:** Event-driven proxies (e.g., Nginx-style async I/O) with tight header/body timeouts and minimum upload rates defeat Slowloris and RUDY cheaply; **autoscaling** adds elastic capacity for legitimate surges once upstream scrubbing filters abusive traffic.

### Flow Telemetry (sFlow / NetFlow) & Incident Response Playbook

Defenders cannot mitigate blindly without fast, lightweight visibility across links carrying hundreds of gigabits per second:

- **NetFlow / IPFIX & sFlow:** Packet-sampling and flow-export telemetry sent from routers/switches to collectors without copying full packet payloads. Instant alerts highlight sudden spikes in `UDP` ports `53`/`123`/`1900`/`11211`, abnormal `SYN:ACK` ratios, single-destination saturation, or top-talker ASNs.
- **Compact DDoS Incident Playbook:**
  1. **Prepare:** Baseline normal traffic, sign always-on/on-demand scrubbing SLAs, keep emergency ISP NOC contacts & BGP RTBH communities ready, and run tabletop drills.
  2. **Detect & Classify:** Confirm availability impact vs. outage/bug; check `sFlow`/`NetFlow`, firewall state tables, and L7 proxy logs to tag **Volumetric vs. Protocol vs. L7**.
  3. **Mitigate & Absorb:** Activate Anycast scrubbing / WAF challenges / rate limits / SYN Cookies / temporary geo-blocking; escalate to RTBH *only* if collateral infrastructure faces collapse.
  4. **Communicate:** Update status pages, leadership, and customers transparently; preserve extortion messages for law enforcement in RDoS cases.
  5. **Recover & Tune:** De-escalate temporary blocks carefully, document IOCs and bottlenecks, tighten timeouts/caching/ACLs, and patch exposed reflectors.

---

## High-Yield Exam Traps & Quick Distinctions

| Concept / Question Stem | Correct Exam Answer | Common Trap (Distractor) |
| :--- | :--- | :--- |
| **Smurf** vs. **Fraggle** attack | **Smurf = ICMP**; **Fraggle = UDP** (`7`/`19`) | Swapping ICMP and UDP |
| Oversized packet `> 65,535 bytes` vs. overlapping offsets | **Ping of Death** (`> 65,535`) vs. **Teardrop** (overlapping offsets) | Treating both as identical attacks |
| Spoofed packet where **Source IP == Destination IP** | **Land Attack** | Teardrop or Smurf |
| How **SYN Cookies** stop SYN floods | Encodes state in the **ISN**; allocates **no TCB RAM** until valid `ACK` | "Drops all incoming SYN packets" |
| Official **anti-spoofing** standard | **BCP 38** (`RFC 2827`) / **uRPF** (`RFC 3704`) | RFC 1918 (private IP addressing) |
| Largest classic **UDP amplification** protocol | **Memcached** (`UDP 11211`, up to ~50,000x) | DNS (~70x) or NTP (~500x) |
| Legacy NTP amplification command | **`monlist`** (`UDP 123`) | `ntpq` version ping |
| **Slowloris** vs. **RUDY** | Slowloris = **incomplete HTTP headers**; RUDY = **slow POST body** (`1 byte` drips) | Calling Slowloris a volumetric UDP flood |
| Most resilient **botnet C2** against takedown | **P2P** (decentralized mesh, no single point of failure) | IRC centralized server |
| Sacrifice one flooded IP to save the ISP/datacenter | **BGP Blackholing / RTBH** (`Null0`) | Sinkholing (redirects traffic for analysis) |
| Attack that **permanently bricks** firmware/hardware | **Permanent DoS (PDoS / Phlashing)** | Temporary Ransom DoS (RDoS) |

---

## Practice Check (3 Original 312-50-Style Questions)

**Q1.** A web server running a thread-per-connection model suddenly stops serving legitimate users, yet ISP edge graphs show **normal, very low bandwidth** and normal CPU. Packet inspection reveals hundreds of established TCP connections sending partial HTTP headers every 10 seconds without completing the request headers. Which attack is occurring, and what is the **best** primary mitigation?
- A. UDP Memcached amplification; enable BCP 38 on the server NIC
- B. Slowloris; place an event-driven reverse proxy in front of the server with strict header timeouts and per-IP connection limits
- C. Ping of Death; drop all fragmented ICMP packets
- D. Smurf attack; enable kernel SYN Cookies

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: B**
Very low bandwidth plus hundreds of open TCP connections stalling on incomplete headers is the textbook signature of **Slowloris** (Layer-7 low-and-slow thread exhaustion). Because handshakes complete cleanly, SYN Cookies do nothing, and BCP 38 only filters spoofed egress. An event-driven **reverse proxy** (with short header timeouts, minimum data-rate checks, and connection caps) frees origin worker threads immediately.

</details>

---

**Q2.** Network analysts review `sFlow` telemetry during a massive inbound surge hitting their public web VIP and observe thousands of huge **UDP replies coming from port `11211`** across unrelated third-party IPs on the Internet. Which attack vector is this, and what prevents attackers from launching such spoofing attacks from an ISP's own customer edge?
- A. Fraggle attack; disabling ICMP Echo on the web server
- B. Land attack; enabling TLS 1.3
- C. Memcached DRDoS amplification; deploying BCP 38 / uRPF egress anti-spoofing filtering at ISPs (and scrubbing upstream)
- D. RUDY slow POST; increasing the TCP SYN backlog table

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: C**
**UDP port `11211`** is **Memcached**, infamous for amplification factors reaching ~10,000x–51,000x when left exposed with UDP enabled. Because reflection requires spoofing the victim's source IP, **BCP 38 (`RFC 2827`) / uRPF** egress filtering prevents spoofed packets from ever leaving attacker networks, while Anycast scrubbing absorbs floods targeting the victim.

</details>

---

**Q3.** During a multi-gigabit TCP SYN flood against a payment API, an administrator notices the Linux server's `SYN-RECEIVED` queue is 100% full and legitimate clients cannot connect. Which countermeasure allows valid clients to complete handshakes **without** exhausting server TCB memory on spoofed `SYN` packets?
- A. Enable **SYN Cookies** (`RFC 4987`) so connection state is encoded cryptographically inside the `SYN-ACK` Initial Sequence Number
- B. Change the HTTP `Content-Length` maximum to 1 KB
- C. Configure BGP RTBH to null-route the payment API IP immediately
- D. Disable `monlist` in the server's NTP configuration

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: A**
**SYN Cookies** eliminate half-open TCB RAM exhaustion by encoding handshake metadata inside the `SYN-ACK` **ISN** and waiting to allocate memory until the client returns a valid `ACK` (`ISN + 1`). RTBH (`Null0`) would take the payment API completely offline for legitimate buyers — making it a last resort, not the first defense against a manageable SYN flood.

</details>

---

## Related Repository Resources

- [SOC & Incident Response](../../SOC/README.md) — Triage workflows, NIST 800-61 lifecycle, and detection engineering playbooks.
- [CEH v13 Master Hub](../README.md) — Full 20-module roadmap, visual cards, and phase overviews.
- [CEH v13 Exam Pattern & 50 Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) — Official Blueprint v5.0 weights, study strategy, and mixed drills.
- [Module 10 Official PDF](./CEHv13%20-%20Module%2010%20-%20Denial-of-Service.pdf) — Full slide deck reference inside this folder.

---

<div align="center">

[⬅️ Previous: Module 09 — Social Engineering](../Module%2009/README.md) | [📚 CEH Hub](../README.md) | [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) | [Next: Module 11 — Session Hijacking ➡️](../Module%2011/README.md)

</div>
