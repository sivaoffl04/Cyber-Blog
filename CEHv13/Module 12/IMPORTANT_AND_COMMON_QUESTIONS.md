<div align="center">

# ⭐ CEH v13 — Module 12: Important & Commonly Tested Questions
### Evading IDS, Firewalls & Honeypots • High-Yield Blueprint Concepts • Exam Traps

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 4 — Network and Perimeter Hacking (`30 / 125 questions` • `24.0%` • HIGH #1 Priority)**, shared across Modules 08–12. Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **IDS vs. IPS** | **IDS** = passive SPAN/TAP, alerts only • **IPS** = inline, actively drops/blocks |
| **Signature vs. Anomaly** | Signature = low FP, misses zero-days • Anomaly = catches novel behavior, higher FP |
| **Stateful Protocol Analysis** | Validates traffic strictly against RFC protocol state machines |
| **Alert Matrix** | **TP** real catch • **TN** quiet normal • **FP** false alarm • **FN** *missed real attack (worst!)* |
| **Firewall Generations** | Packet Filter → Circuit Gateway (SOCKS) → Proxy → Stateful → **NGFW** (L7/IPS/TLS) |
| **Screened Subnet (DMZ)** | Strongest standard perimeter buffering public servers from internal LAN |
| **Honeypot Types** | Low (safe simulation), Medium, High (real OS, highest insight & escape risk) |
| **Canarytoken** | Lightweight decoy file/link/credential alerting immediately on access |
| **Insertion vs. Evasion** | Insertion confuses sensor with extra ignored packets; Evasion slips past sensor undetected |
| **Protocol Normalization** | Reassembling fragments & standardizing syntax before IDS inspection |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **Why is an IPS placed inline while an IDS uses SPAN/TAP?**  
   Inline placement lets an IPS drop malicious packets immediately; SPAN/TAP lets an IDS observe safely without risking downtime.
2. **Which alert-matrix error poses the highest security risk?**  
   **False Negative (FN)** — a real attack passes silently with zero alert.
3. **Why should teams run a new IPS in alert-only mode first?**  
   To tune out false positives before turning on inline blocking that could disrupt legitimate business apps.
4. **Why is a Screened Subnet (DMZ) preferred over placing web servers on the LAN?**  
   If a public server is compromised, the inner firewall isolates it from internal workstations and databases.
5. **What separates a Stateful firewall from a stateless Packet Filter?**  
   Stateful firewalls track active connection tables, verifying return traffic matches legitimate sessions.
6. **When is a hardware TAP preferred over a switch SPAN port?**  
   Under heavy line-rate loads where SPAN ports can drop mirrored packets or spike switch CPU.
7. **How does a signature-based IDS fail against new zero-day threats?**  
   It matches known patterns only; unseen attacks pass until updated signatures arrive.
8. **How do defenders stop fragmentation evasion conceptually?**  
   Full stateful IP/TCP stream reassembly and **protocol normalization** before running detection logic.
9. **What is the core defense against unauthorized DNS/ICMP/HTTPS tunneling?**  
   Strict **egress allowlisting**, behavioral NDR monitoring, and authorized deep TLS inspection.
10. **Why do IPv6 dual-stack networks create hidden bypass risks?**  
    Rules configured only for IPv4 leave permissive IPv6 paths unmonitored.
11. **What defines a production honeypot vs. a research honeypot?**  
    Production decoys provide early internal intrusion warnings; research honeypots study global adversary TTPs.
12. **What stops a compromised high-interaction honeypot from harming production?**  
    Strict isolated VLAN placement, tight outbound blocks, and zero real credentials or production trust links.

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Saying an IDS drops malicious packets inline | **IPS** drops inline; **IDS** detects and alerts passively |
| Treating False Positives as worse than False Negatives | **False Negative (FN)** is most dangerous (blind breach) |
| Assuming honeypots replace patching/firewalls | Honeypots only add **early warning & decoy intelligence** |
| Ignoring IPv6 when hardening firewalls | Apply **parity controls** across IPv4 and IPv6 |
| Relying on WAFs for broken business logic | WAFs inspect HTTP patterns; secure code fixes authorization |

---

## 4. Must-Memorize Quick Checklist

- [ ] **Controls:** Firewall (L3–L7) • WAF (HTTP L7) • IDS (passive alert) • IPS (inline block) • Honeypot (decoy)
- [ ] **Topologies:** Dual-Homed • Screened Host • **Screened Subnet (DMZ)**
- [ ] **Evasion defenses:** Reassembly/normalization • Egress allowlist • IPv6 parity • Tuned anomaly + signature hybrid

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
