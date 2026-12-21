# CEH v13 — Module 10: Denial-of-Service — Important & Common Questions

[Module 10 Guide](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH v13 Hub](../README.md) • [Master Exam Pattern](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

## Blueprint v5.0 Honest Framing

- **Domain:** **Domain 4 — Network and Perimeter Hacking**
- **Official Weight:** **`30 / 125 questions (24.0% / 24%)`** — **HIGH #1 Priority** *(largest domain on the `312-50` exam, shared across Modules 08–12)*
- **Scope Note:** Official EC-Council questions are confidential. Items below reflect publicly mapped Blueprint v5.0 concepts, original exam-style wording, and high-yield defensive distinctions.

---

## High-Yield Facts Table

| Concept | Core Mechanism / Exam Anchor | Primary Control |
| :--- | :--- | :--- |
| **DoS / DDoS / DRDoS** | Single host / botnet / spoofed reflection amplifiers | ACL / scrubbing / BCP 38 (`RFC 2827`) |
| **Botnet C2 Models** | IRC (centralized), HTTP/HTTPS (polling), P2P (no SPOF) | Sinkholing, egress monitoring, takedowns |
| **3 Attack Layers** | Volumetric (`Gbps`/`Tbps`), Protocol (`pps`), Layer-7 (`rps`) | Anycast, SYN Cookies, WAF/reverse proxy |
| **TCP SYN Flood** | Uncompleted handshakes exhaust `SYN-RECEIVED` TCB queue | **SYN Cookies** (`RFC 4987`) |
| **Smurf vs. Fraggle** | Directed broadcast reflection: **ICMP** vs. **UDP** (`7`/`19`) | Disable directed broadcast + BCP 38 |
| **Ping of Death / Teardrop / Land** | `> 65,535` bytes / overlapping offsets / `src_ip == dst_ip` | OS patching, fragment checks, edge filters |
| **Slowloris vs. RUDY** | Incomplete HTTP headers vs. slow 1-byte POST body | Async reverse proxy, strict timeouts |
| **Amplification Ports** | Memcached `11211`, NTP `123` (`monlist`), Chargen `19`, DNS `53`, SSDP `1900` | Disable UDP/legacy cmds, RRL, restrict WAN |
| **PDoS vs. RDoS** | Permanent firmware bricking / crypto extortion threats | Signed firmware, VLAN isolation / never pay |
| **Anycast / BCP 38 / RTBH** | Distributed scrubbing / anti-spoofing (uRPF) / `Null0` drop | Tiered ISP + edge DDoS playbook |

---

## 12 Important & Commonly Tested Questions

**1. How do DoS, DDoS, and DRDoS differ?**
DoS originates from one host, DDoS coordinates many compromised bots simultaneously, and DRDoS spoofs the victim's source IP so innocent public servers reflect amplified replies back to the target.

**2. Which botnet Command and Control (C2) topology is hardest to take down, and why?**
Peer-to-Peer (P2P) C2 has no central server or single point of failure, unlike centralized IRC or HTTP/HTTPS polling models.

**3. How are volumetric, protocol, and application-layer (L7) attacks measured?**
Volumetric floods saturate bandwidth (`Gbps`/`Tbps`), protocol attacks exhaust state tables (`pps`), and L7 attacks starve web workers or databases (`rps`).

**4. How do SYN Cookies stop TCP SYN floods?**
The server hashes handshake details into the `SYN-ACK` Initial Sequence Number (ISN) and allocates zero TCB memory until the client returns a valid acknowledgment.

**5. What distinguishes Smurf from Fraggle?**
Both abuse third-party directed broadcasts with a spoofed source IP; Smurf sends **ICMP** Echo requests, while Fraggle sends **UDP** traffic to ports `7` (Echo) and `19` (Chargen).

**6. How do Ping of Death, Teardrop, and Land differ?**
Ping of Death exceeds the 65,535-byte IPv4 limit after reassembly, Teardrop supplies overlapping fragment offsets, and Land sets source IP equal to destination IP.

**7. How do Slowloris and RUDY exhaust servers using low bandwidth?**
Slowloris keeps sockets open by sending incomplete HTTP headers, while RUDY ("R-U-Dead-Yet") declares a huge `Content-Length` and drips POST body bytes slowly to hold worker threads.

**8. Which UDP amplification ports are most critical to memorize?**
Memcached (`11211`, largest factor ~10,000x–51,000x), NTP `monlist` (`123`, ~200x–556x), Chargen (`19`, ~358x), DNS (`53`, ~28x–70x), and SSDP (`1900`, ~30x).

**9. What separates Permanent DoS (PDoS) from Ransom DoS (RDoS)?**
PDoS (phlashing/bricking) damages firmware or hardware so devices cannot boot; RDoS threatens or sends DDoS waves to extort cryptocurrency (response: do not pay, preserve evidence, engage scrubbing).

**10. How does BGP Anycast scrubbing mitigate terabit-scale floods?**
It advertises the same IP prefix from globally distributed PoPs so floods hit the nearest scrubbing center, returning only clean traffic to the origin.

**11. What do BCP 38 (`RFC 2827`) and uRPF (`RFC 3704`) prevent?**
They block IP source spoofing at ISP/edge interfaces by verifying incoming packets match legitimate customer routes, stopping reflection attacks at the source.

**12. When should defenders invoke BGP Remotely Triggered Black Hole (RTBH)?**
Only as a last resort when a massive flood targeting one IP threatens to take down shared upstream infrastructure; it drops all traffic to that IP into `Null0`.

---

## Top 5 Common Exam Traps

1. **Swapping Smurf and Fraggle:** Smurf = **ICMP**; Fraggle = **UDP** (`7`/`19`).
2. **Thinking SYN Cookies drop all SYN packets:** They encode state in the **ISN** and keep valid clients connecting.
3. **Confusing RFC 1918 with BCP 38:** RFC 1918 defines private IP ranges; **BCP 38 (`RFC 2827`)** is ingress/egress anti-spoofing.
4. **Treating Slowloris as volumetric:** Low bandwidth + stalled partial headers = **L7 low-and-slow**, stopped by async reverse proxy timeouts.
5. **Confusing RTBH with sinkholing:** **RTBH** drops victim traffic (`Null0`) to save collateral networks; **sinkholing** redirects malicious traffic for observation.

---

## Must-Memorize Quick Checklist

- [ ] Map **Volumetric (`Gbps`)**, **Protocol (`pps`)**, **L7 (`rps`)**
- [ ] Compare **DoS** vs. **DDoS** vs. **DRDoS** and **IRC / HTTP / P2P** C2
- [ ] Know **SYN Cookies (`RFC 4987`)** encode state in the ISN
- [ ] Recall **Smurf (ICMP)** vs. **Fraggle (UDP 7/19)**
- [ ] Recall **Ping of Death (`> 65,535`)**, **Teardrop (overlap)**, **Land (`src == dst`)**
- [ ] Recall **Slowloris (headers)** vs. **RUDY (slow POST body)**
- [ ] Memorize UDP ports: **11211**, **123 (`monlist`)**, **19**, **53**, **1900**
- [ ] Distinguish **PDoS**, **RDoS**, **Anycast**, **BCP 38/uRPF**, and **BGP RTBH**

---

<div align="center">

[Module 10 Guide](./README.md) | [Practice Exam](./PRACTICE_EXAM.md) | [Prev: Module 09 Important Qs](../Module%2009/IMPORTANT_AND_COMMON_QUESTIONS.md) | [Next: Module 11 Important Qs](../Module%2011/IMPORTANT_AND_COMMON_QUESTIONS.md)

</div>
