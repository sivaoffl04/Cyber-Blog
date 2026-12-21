<div align="center">

![CEH v13 Exam Blueprint v5.0 & Pattern](./images/diagrams/cehv13_exam_blueprint.png)

# 🎯 CEH v13 Exam Pattern, Blueprint v5.0 & Practice Questions
### Official Structure (312-50 & CEH Practical) • Domain Weightages • High-Yield Study Strategy • 50 Original Practice Questions

[![Exam Code](https://img.shields.io/badge/Exam%20Code-312--50%20(v13)-ef4444?style=for-the-badge&logo=target)](https://www.eccouncil.org/programs/certified-ethical-hacker-ceh/)
[![Blueprint](https://img.shields.io/badge/Blueprint-v5.0%20Official-06b6d4?style=for-the-badge)](https://www.eccouncil.org/)
[![Practical](https://img.shields.io/badge/CEH%20Practical-20%20Challenges%20%7C%206%20Hrs-10b981?style=for-the-badge)](https://www.eccouncil.org/)
[![Questions](https://img.shields.io/badge/Original%20Practice-50%20MCQs%20%2B%205%20Labs-6366f1?style=for-the-badge)](#practice-questions-50-original-312-50-style-mcqs)

[🏠 CEH v13 Hub](./README.md) • [📊 Blueprint Breakdown](#2-official-exam-blueprint-v50-domain-weightage) • [🧪 CEH Practical Pattern](#3-ceh-v13-practical-exam-pattern) • [📝 50 Practice Questions](#5-practice-questions-50-original-312-50-style-mcqs) • [🗺️ Cyber-Blog Root](../README.md)

</div>

---

> [!IMPORTANT]
> **Original Educational Practice Material Only:** Every question below is **100% originally authored** to mirror the style, reasoning depth, and official topic weightage of EC-Council's **CEH Exam Blueprint v5.0**. No leaked or copyrighted exam items are reproduced here.

---

## 📋 Table of Contents

- [1. CEH v13 Knowledge Exam (312-50) Pattern](#1-ceh-v13-knowledge-exam-312-50-pattern)
- [2. Official Exam Blueprint v5.0 Domain Weightage](#2-official-exam-blueprint-v50-domain-weightage)
- [3. CEH v13 Practical Exam Pattern](#3-ceh-v13-practical-exam-pattern)
- [4. Proven Exam-Day Strategy & Time Management](#4-proven-exam-day-strategy--time-management)
- [5. Practice Questions: 50 Original 312-50-Style MCQs](#5-practice-questions-50-original-312-50-style-mcqs)
  - [Domain 1: InfoSec & Ethical Hacking Overview (Q1–Q3)](#domain-1-infosec--ethical-hacking-overview-q1q3)
  - [Domain 2: Reconnaissance Techniques (Q4–Q11)](#domain-2-reconnaissance-techniques-q4q11)
  - [Domain 3: System Hacking Phases & Attack Techniques (Q12–Q19)](#domain-3-system-hacking-phases--attack-techniques-q12q19)
  - [Domain 4: Network & Perimeter Hacking (Q20–Q31)](#domain-4-network--perimeter-hacking-q20q31)
  - [Domain 5: Web Application Hacking (Q32–Q38)](#domain-5-web-application-hacking-q32q38)
  - [Domain 6: Wireless Network Hacking (Q39–Q41)](#domain-6-wireless-network-hacking-q39q41)
  - [Domain 7: Mobile Platform, IoT & OT Hacking (Q42–Q45)](#domain-7-mobile-platform-iot--ot-hacking-q42q45)
  - [Domain 8: Cloud Computing (Q46–Q48)](#domain-8-cloud-computing-q46q48)
  - [Domain 9: Cryptography (Q49–Q50)](#domain-9-cryptography-q49q50)
- [6. CEH Practical Style Lab Scenarios (5 Hands-On Drills)](#6-ceh-practical-style-lab-scenarios-5-hands-on-drills)
- [7. Master Last-Day Quick-Recall Sheet](#7-master-last-day-quick-recall-sheet)

---

## 1. CEH v13 Knowledge Exam (312-50) Pattern

| Attribute | Official Specification |
| :--- | :--- |
| **Exam Title** | Certified Ethical Hacker (CEH v13) — ANSI 17024 Accredited |
| **Exam Code** | `312-50` (`312-50v13`) |
| **Question Count** | **125 Multiple-Choice Questions (MCQs)** |
| **Exam Duration** | **4 Hours (240 Minutes)** (~115 seconds per question) |
| **Passing Score** | **60% to 85%** — EC-Council adjusts the exact cut score per exam form using psychometric difficulty balancing |
| **Negative Marking** | **None** — never leave a question unanswered |
| **Delivery Format** | Pearson VUE test center or EC-Council Remote Proctoring Solution (RPS) |
| **Question Styles** | Scenario diagnosis, command/flag interpretation, log/packet analysis, best primary countermeasure, protocol/port matching, and AI-assisted security concepts |
| **CEH v13 AI Theme** | AI/ML is **woven across existing domains** (OSINT automation, smart scanning, LLM phishing/deepfakes, EDR evasion, AI API security, and defensive UEBA) rather than forming a separate domain |

---

## 2. Official Exam Blueprint v5.0 Domain Weightage

The 20 official CEH v13 courseware modules map onto **9 Blueprint v5.0 exam domains**:

| Blueprint Domain | Nominal Weight* | Exact Questions (of 125) | Mapped Modules | High-Yield Focus |
| :--- | :---: | :---: | :--- | :--- |
| **D1. InfoSec & Ethical Hacking Overview** | 6% | **7** | [Module 01](./Module%2001/README.md) | CIA/AAA, kill chains, risk formula, ethics, team roles |
| **D2. Reconnaissance Techniques** | 17% | **21** | [M02](./Module%2002/README.md), [M03](./Module%2003/README.md), [M04](./Module%2004/README.md) | OSINT, DNS, Nmap flags, TCP states, SMB/SNMP/LDAP enum |
| **D3. System Hacking Phases & Attack Techniques** | 15% | **19** | [M05](./Module%2005/README.md), [M06](./Module%2006/README.md), [M07](./Module%2007/README.md) | CVSS, cracking, priv-esc, malware taxonomy, analysis |
| **D4. Network & Perimeter Hacking** | **24%** | **30** | [M08](./Module%2008/README.md), [M09](./Module%2009/README.md), [M10](./Module%2010/README.md), [M11](./Module%2011/README.md), [M12](./Module%2012/README.md) | ARP/DHCP, phishing, DoS/DDoS, session hijacking, IDS/IPS |
| **D5. Web Application Hacking** | 14% | **18** | [M13](./Module%2013/README.md), [M14](./Module%2014/README.md), [M15](./Module%2015/README.md) | Web servers, OWASP Top 10, XSS/CSRF/SSRF, SQLi defense |
| **D6. Wireless Network Hacking** | 5% | **6** | [Module 16](./Module%2016/README.md) | 802.11, WPA2/WPA3 SAE, Evil Twin, PMF, Bluetooth |
| **D7. Mobile Platform, IoT & OT Hacking** | 10% | **12** | [M17](./Module%2017/README.md), [M18](./Module%2018/README.md) | OWASP Mobile, Android/iOS, MQTT/Zigbee, SCADA/Modbus |
| **D8. Cloud Computing** | 5% | **6** | [Module 19](./Module%2019/README.md) | Shared responsibility, IAM, S3, Docker/K8s, serverless |
| **D9. Cryptography** | 5% | **6** | [Module 20](./Module%2020/README.md) | AES/RSA/ECC, hashing, PKI/X.509, TLS, digital signatures |
| **Total** | **101%*** | **125** | **Modules 01–20** | **D2–D5 = 70% (~88 questions!)** |

*\*Individual domain percentages are rounded independently by EC-Council.*

```mermaid
flowchart LR
    D4["D4: Network & Perimeter\n24% (30 Qs)"] --> Study["Top 4 Priority Domains\n= 88 of 125 Questions (70%)"]
    D2["D2: Reconnaissance\n17% (21 Qs)"] --> Study
    D3["D3: System Hacking\n15% (19 Qs)"] --> Study
    D5["D5: Web App Hacking\n14% (18 Qs)"] --> Study
    Study --> Rest["D7 (12) + D1 (7) + D6 (6) + D8 (6) + D9 (6)\n= 37 Quick-Win Questions (30%)"]
    style Study fill:#1e1b4b,stroke:#6366f1,stroke-width:2px,color:#fff
    style Rest fill:#064e3b,stroke:#10b981,color:#fff
```

---

## 3. CEH v13 Practical Exam Pattern

Passing both `312-50` and **CEH Practical** earns the **CEH Master** credential.

| Attribute | Official Specification |
| :--- | :--- |
| **Format** | Live virtual cyber range (hands-on browser/VM lab environment) |
| **Challenges** | **20 practical challenges** |
| **Duration** | **6 Hours** (~18 minutes per challenge) |
| **Passing Score** | **70% — minimum 14 of 20 challenges solved correctly** |
| **Resources** | Open-note friendly (personal notes/cheat sheets allowed; check latest proctor rules) |
| **Core Toolset** | Nmap, Wireshark, Metasploit, Burp Suite, SQLMap, John/Hashcat, Hydra, Aircrack-ng, ADB/JADX |

### Practical Domain Distribution
| Domain | Weight | Approx. Challenges |
| :--- | :---: | :---: |
| Network & Perimeter Hacking | **25%** | ~5 |
| Reconnaissance Techniques | 15% | ~3 |
| System Hacking Phases & Attacks | 15% | ~3 |
| Web Application Hacking | 15% | ~3 |
| Mobile, IoT & OT Hacking | 10% | ~2 |
| InfoSec Overview / Wireless / Cloud / Crypto | 5% each | ~1 each |

---

## 4. Proven Exam-Day Strategy & Time Management

1. **Follow the 88-Question Rule First:** Domains 2, 3, 4, and 5 account for **70%** of the knowledge exam. Nail ports, protocols, Nmap scan mechanics, attack-to-layer mappings, and primary remediations.
2. **Decode Question Stem Keywords:**
   - *"FIRST step"* → Usually **passive recon / scope verification / containment / evidence preservation**.
   - *"BEST primary fix"* → Root-cause engineering fix (e.g., **Parameterized Queries** beats WAF for SQLi; **DAI + DHCP Snooping** beats static MAC tables for ARP spoofing).
   - *"MOST passive"* → Choose the technique sending **zero packets** to the target (WHOIS, crt.sh, Shodan, DNS cache lookups).
3. **Two-Pass Pacing Plan:**
   - **Pass 1 (Minutes 0–130):** Answer every clear question (~60 sec each). Flag uncertain items—do not stall over 2 minutes.
   - **Pass 2 (Minutes 130–200):** Deeply evaluate flagged scenario questions by eliminating two wrong distractors first.
   - **Pass 3 (Minutes 200–240):** Sanity-check zero blanks and re-read *"EXCEPT / NOT / LEAST"* wording.
4. **Module-Level Quizzes:** In addition to the 50 questions below, every single module README contains **3 targeted module-level MCQs** (60 more = **110 total practice questions** across this repository!).

---

## 5. Practice Questions: 50 Original 312-50-Style MCQs

> [!TIP]
> Attempt each question **before** opening the answer toggle. Check the explanation even when you guess right—exam distractors often test *why* a similar option is wrong.

### Domain 1: InfoSec & Ethical Hacking Overview (Q1–Q3)

**Q1.** A bank hires a security team under a signed Statement of Work to test external APIs between 9 PM and 5 AM. The testers discover an internal HR payroll server reachable through a VPN link that is **not** listed in the contract. What should they do FIRST?
- A) Immediately exploit the HR server to prove maximum business impact
- B) Stop touching the HR server and report the boundary issue to the project sponsor in writing
- C) Run a quiet Nmap SYN scan to document open ports without exploiting anything
- D) Publish the finding anonymously to responsible disclosure forums
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Testing any out-of-scope system violates the signed Rules of Engagement (RoE) and legal authorization. Stop immediately and request written scope clarification before sending even "quiet" scans.
</details>

**Q2.** Which security property ensures a customer **cannot falsely deny** authorizing a wire transfer after digitally signing the request?
- A) Availability
- B) Confidentiality
- C) Non-repudiation
- D) Authorization
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — **Non-repudiation** binds an identity to an action via cryptographic digital signatures and immutable logs so the sender cannot later deny sending or signing it.
</details>

**Q3.** A Red Team emulates an attacker while the Blue Team actively monitors SIEM alerts, and both collaborate live in a shared room to tune detection rules. What team model is this?
- A) Black-Box Testing
- B) White-Hat Compliance Audit
- C) Purple Team Exercise
- D) Shadow IT Assessment
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — **Purple Teaming** unites Red (offensive emulation) and Blue (detection/response) into an interactive feedback loop to close telemetry gaps rapidly.
</details>

---

### Domain 2: Reconnaissance Techniques (Q4–Q11)

**Q4.** An analyst queries certificate transparency logs (`crt.sh`) and public search engines to collect target subdomains without sending a single packet to the organization's servers. Which type of reconnaissance is this?
- A) Active footprinting
- B) Passive footprinting
- C) Banner grabbing
- D) Service enumeration
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Querying third-party public records leaves no packets in the target's firewall or web logs, making it strictly **passive footprinting**.
</details>

**Q5.** Which Google Dork operator restricts search results exclusively to files with a `.pdf` extension hosted under `example.com`?
- A) `link:example.com type:pdf`
- B) `site:example.com filetype:pdf`
- C) `inurl:example.com ext:doc`
- D) `domain:example.com file:pdf`
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — `site:` restricts the domain and `filetype:` filters file extensions.
</details>

**Q6.** A DNS record mapping an IP address back to a hostname during reverse lookup is stored in which record type?
- A) MX
- B) SRV
- C) PTR
- D) SOA
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — **PTR** (Pointer) records live under `in-addr.arpa` / `ip6.arpa` zones for reverse IP-to-hostname lookups.
</details>

**Q7.** During an Nmap FIN scan (`-sF`) against a Linux host compliant with RFC 793, port 80 returns **no response** and port 81 returns an **RST**. How does Nmap classify both ports?
- A) 80 closed, 81 open
- B) 80 open|filtered, 81 closed
- C) 80 filtered, 81 open
- D) Both open
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Under RFC 793, closed ports reply with `RST` to unexpected FIN/NULL/XMAS probes; open ports (and packet-dropping firewalls) send nothing, yielding `open|filtered`.
</details>

**Q8.** Why is an Nmap **Idle (Zombie) Scan (`-sI`)** considered one of the stealthiest TCP scanning techniques?
- A) It encrypts all probes inside TLS 1.3
- B) It bounces probes through a low-traffic host so the target sees the zombie's IP and inspects IP ID increments
- C) It fragments every ICMP Echo Request into 4-byte frames
- D) It queries DNS TXT caches instead of TCP ports
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — The target only communicates with the zombie host; the attacker infers open vs closed ports by watching the zombie's predictable IP Identification (`IPID`) sequence number rise by +2 (open) or +1 (closed).
</details>

**Q9.** Which Nmap flag combination performs **no ping discovery**, **SYN scan**, **service version detection**, and **fast timing T4**?
- A) `nmap -sT -sC -O -T1`
- B) `nmap -Pn -sS -sV -T4`
- C) `nmap -sn -sU -A -T0`
- D) `nmap -sA -sN -p- -T5`
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — `-Pn` treats hosts as online, `-sS` runs half-open SYN scan, `-sV` probes service versions, and `-T4` selects aggressive timing.
</details>

**Q10.** Which protocol and port combination is primarily abused when an attacker retrieves a full device interface tree and system descriptions using a weak `public` community string?
- A) NTP on UDP 123
- B) SNMP on UDP 161
- C) LDAP on TCP 389
- D) SMTP on TCP 25
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **SNMP (UDP 161)** uses community strings in v1/v2c (`public`/`private`). Upgrading to **SNMPv3** with `authPriv` (authentication + encryption) fixes this.
</details>

**Q11.** An administrator wants to stop unauthorized attackers from downloading the entire internal DNS zone (`AXFR`) from a secondary nameserver. Which control is MOST effective?
- A) Enable reverse PTR lookups globally
- B) Restrict zone transfers (`allow-transfer`) strictly to authorized secondary nameserver IPs and use TSIG
- C) Disable TCP port 443 on the nameserver
- D) Change the MX preference value from 10 to 20
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — DNS zone transfers (`AXFR`) run over TCP 53. Restricting transfers to trusted secondary IPs signed with TSIG prevents dumping all internal records.
</details>

---

### Domain 3: System Hacking Phases & Attack Techniques (Q12–Q19)

**Q12.** A vulnerability team runs **unauthenticated** network scans from outside the office and misses 14 outdated packages inside Linux servers. Which change BEST eliminates those false negatives?
- A) Switch scan timing from `-T3` to `-T5`
- B) Enable **credentialed (authenticated)** scanning so the scanner can inspect local package versions
- C) Scan only UDP ports
- D) Remove the firewall entirely
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Authenticated/credentialed scans log in with a dedicated read-only service account to read exact installed package/patch levels, dramatically reducing false negatives.
</details>

**Q13.** Which CVSS metric group captures severity characteristics that **never change over time or across environments**, such as Attack Vector and Confidentiality Impact?
- A) Temporal Metrics
- B) Environmental Metrics
- C) Base Metrics
- D) Supplemental Asset Tags
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — **Base Metrics** describe intrinsic technical properties of the flaw itself (constant across time and organizations).
</details>

**Q14.** An attacker cracks captured NTLM password hashes offline using precomputed tables that trade **disk storage for computation time**. What attack method is this?
- A) Pass-the-Ticket
- B) Rainbow Table Attack
- C) Credential Stuffing
- D) Session Fixation
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **Rainbow tables** store precomputed hash chains (time-memory trade-off). Unique per-user **cryptographic salts** defeat rainbow tables completely.
</details>

**Q15.** In Windows Active Directory, an attacker requests a Kerberos TGS ticket for a service account bearing a Service Principal Name (SPN) and cracks it offline. What attack is this?
- A) Golden Ticket
- B) Kerberoasting
- C) LLMNR Poisoning
- D) DLL Hijacking
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **Kerberoasting (MITRE T1558.003)** abuses TGS service tickets encrypted with the service account's hash. Mitigation: **gMSAs** (long auto-rotated passwords) + AES-256 enforcement.
</details>

**Q16.** Which defense prevents a classic **stack-based buffer overflow** from overwriting a function's saved return address without being noticed?
- A) Disabling DNSSEC
- B) Stack Canaries (combined with ASLR and DEP/NX)
- C) Setting file permissions to `0777`
- D) Enabling HTTP compression
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — A **stack canary** places a secret guard word before the return address; if overflowed, the corruption is caught and execution aborts before `RET`.
</details>

**Q17.** What is the defining difference between a **worm** and a **virus**?
- A) Worms only infect Linux; viruses only infect Windows
- B) A virus requires attaching to a host file and execution trigger, while a worm self-propagates across networks autonomously
- C) Worms always encrypt files for ransom; viruses never cause damage
- D) Viruses require kernel privileges; worms run only inside browsers
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Self-replication across network links without needing a host program or human click defines a **worm**.
</details>

**Q18.** Security analysts inspect a suspicious executable's PE headers, imported DLLs, entropy, and readable strings inside an isolated viewer **without running the file**. What technique is this?
- A) Dynamic Sandboxing
- B) Static Malware Analysis
- C) Fuzzing
- D) Memory Forensics
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Examining binary properties and code structure **without executing** the sample is **static analysis**.
</details>

**Q19.** Why is **fileless malware** especially difficult for legacy signature-based antivirus scanners to detect?
- A) It resides only on USB thumb drives
- B) It operates directly in RAM using legitimate built-in OS tools (LOLBins) and leaves minimal disk binaries
- C) It cannot execute on 64-bit CPUs
- D) It works exclusively over Bluetooth
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Living-off-the-Land binaries and in-memory execution evade file-hash AV, requiring **behavioral EDR**, script-block logging, and AMSI telemetry.
</details>

---

### Domain 4: Network & Perimeter Hacking (Q20–Q31)

**Q20.** An attacker floods a Layer-2 managed switch with thousands of frames carrying random source MAC addresses until its CAM table fills up, causing it to behave like a hub. What attack is this, and which switch feature stops it?
- A) ARP Poisoning — HSTS
- B) MAC Flooding — Port Security (`switchport port-security`)
- C) DHCP Starvation — DNSSEC
- D) VLAN Hopping — SYN Cookies
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **MAC flooding** overflows the Content Addressable Memory (CAM) table, forcing fail-open broadcasting. **Port Security** caps allowed MAC addresses per switch port.
</details>

**Q21.** To deploy **Dynamic ARP Inspection (DAI)** safely on an enterprise switch, which prerequisite feature MUST be enabled first to build the trusted IP-to-MAC binding table?
- A) Spanning Tree PortFast
- B) DHCP Snooping
- C) Telnet Management
- D) Proxy ARP
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **DAI** validates every ARP packet against the trusted IP-to-MAC-to-port binding database generated by **DHCP Snooping** (plus static entries for static hosts).
</details>

**Q22.** An attacker uses a forged caller ID claiming to be the IT Help Desk and asks an employee for a one-time SMS passcode to "unlock a payroll error." Which social engineering technique is this?
- A) Tailgating
- B) Vishing (Voice Phishing) combined with Pretexting
- C) Dumpster Diving
- D) Baiting
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Phone-based impersonation is **vishing**; fabricating a plausible urgent backstory ("payroll error") is **pretexting**.
</details>

**Q23.** An authorized badge-holding employee politely holds the secure server-room door open for a stranger carrying two heavy coffee trays without checking their badge. How does CEH classify this?
- A) Tailgating (without consent)
- B) Piggybacking (with the employee's unwitting consent)
- C) Shoulder Surfing
- D) Watering Hole
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **Piggybacking** involves an authorized user actively letting the attacker in (usually out of politeness). **Tailgating** occurs when the attacker slips in behind someone unaware.
</details>

**Q24.** Which email authentication record specifically instructs receiving mail servers to `reject` or `quarantine` messages failing SPF/DKIM alignment and defines reporting addresses?
- A) PTR
- B) DMARC
- C) CNAME
- D) CAA
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **DMARC** builds policy (`p=none/quarantine/reject`) and reporting on top of SPF and DKIM alignment.
</details>

**Q25.** Attackers use Generative AI to clone a CFO's voice and send a realistic urgent video call requesting an immediate wire transfer. Which defense is MOST resilient against deepfake BEC fraud?
- A) Checking the caller's email display name
- B) Out-of-band callback verification using a pre-approved directory number plus dual-approval finance workflow
- C) Installing a stronger Wi-Fi password
- D) Allowing larger email attachments
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — High-risk financial actions must require **independent out-of-band verification** via trusted known contacts and **two-person approval**, never voice/video appearance alone.
</details>

**Q26.** Which DoS attack keeps hundreds of HTTP connections open by slowly transmitting **incomplete partial HTTP request headers** at minimal bandwidth, exhausting the web server's worker pool?
- A) Smurf Attack
- B) Slowloris (Application-Layer / Layer 7)
- C) Fraggle Attack
- D) Ping of Death
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **Slowloris** is a low-bandwidth Layer-7 exhaustion attack. Reverse proxies (Nginx/Cloudflare) that buffer full headers and strict request timeouts defeat it.
</details>

**Q27.** An attacker sends small UDP queries with the **victim's spoofed source IP** to open NTP servers supporting `monlist`, causing massive responses to overwhelm the victim. Which mitigation stops IP spoofing at the **source ISP network**?
- A) Disabling TLS 1.2
- B) BCP 38 / uRPF (Ingress & Egress Filtering)
- C) Increasing DNS TTL to 7 days
- D) Running port security on end-user Wi-Fi
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **BCP 38** (Unicast Reverse Path Forwarding / egress filtering) prevents spoofed source IP packets from ever leaving customer networks.
</details>

**Q28.** Which set of HTTP cookie attributes BEST protects a session token against both **JavaScript theft (XSS)**, **plaintext interception**, and **cross-site request forgery (CSRF)**?
- A) `Domain=*`, `Max-Age=999999`
- B) `HttpOnly`, `Secure`, `SameSite=Lax` (or `Strict`)
- C) `Cache-Control: public`, `Access-Control-Allow-Origin: *`
- D) Base64 encoding the cookie value
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — `HttpOnly` blocks JS `document.cookie` access, `Secure` forces HTTPS-only transmission, and `SameSite` restricts automatic cross-site cookie attachment.
</details>

**Q29.** An attacker intercepts a user's link containing a pre-generated session ID (`?sid=ABCD`), tricks the user into logging in with it, and then uses `ABCD` as an authenticated session. What attack occurred, and what prevents it?
- A) Session Replay — Enable ICMP rate limiting
- B) Session Fixation — Regenerate a fresh session ID immediately after authentication
- C) Brute Force — Add CAPTCHA on logout
- D) HTTP Smuggling — Rotate SSH keys
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **Session fixation** succeeds when servers keep reusing a pre-login session ID post-authentication. Always issue a brand-new session token upon login and privilege changes.
</details>

**Q30.** How does an **IPS** differ fundamentally from a passive **IDS**?
- A) An IPS only inspects DNS; an IDS inspects all traffic
- B) An IPS sits **inline** in the traffic path and actively drops malicious packets; an IDS monitors a copy (SPAN/TAP) and alerts
- C) An IDS decrypts WPA3; an IPS cracks passwords
- D) An IPS cannot use signature detection
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Inline placement lets an **IPS** actively block threats in real time, whereas a passive **IDS** observes mirrored traffic and generates alerts.
</details>

**Q31.** A blue team deploys an isolated decoy server with tempting fake SMB shares and bogus SSH banners solely to capture attacker TTPs and trigger early alerts. What is this control?
- A) Reverse Proxy
- B) Bastion Jump Host
- C) Honeypot
- D) Load Balancer
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — A **honeypot** mimics valuable targets; since no legitimate business traffic should hit it, every connection is high-signal suspicious activity.
</details>

---

### Domain 5: Web Application Hacking (Q32–Q38)

**Q32.** An engineer finds an exposed `.bak` configuration backup and enabled directory indexing on an Apache host without touching application code. Is this primarily a **web server** issue or a **web application** logic flaw?
- A) Web server misconfiguration (Module 13)
- B) Cryptographic side-channel flaw (Module 20)
- C) Wireless rogue AP flaw (Module 16)
- D) Hardware JTAG exposure (Module 18)
<details><summary>Show Answer & Explanation</summary>

**Answer: A** — Hardening Apache/Nginx/IIS defaults, removing backup artifacts, and disabling auto-indexing belong to **web server security**.
</details>

**Q33.** Which OWASP Top 10 (2021) category covers changing an API URL parameter from `/invoices/1042` to `/invoices/1043` to view another customer's bill (**IDOR**)?
- A) A01: Broken Access Control
- B) A06: Vulnerable and Outdated Components
- C) A09: Security Logging and Monitoring Failures
- D) A02: Cryptographic Failures
<details><summary>Show Answer & Explanation</summary>

**Answer: A** — **IDOR** is a classic server-side authorization failure under **A01: Broken Access Control**.
</details>

**Q34.** Malicious JavaScript submitted in a product review comment is saved in the database and executes in the browser of **every shopper** who views that page. What type of XSS is this?
- A) Reflected XSS
- B) DOM-based XSS only
- C) Stored (Persistent) XSS
- D) Self-XSS
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — Because the untrusted script is persisted server-side and served to subsequent visitors, it is **Stored (Persistent) XSS**.
</details>

**Q35.** A web application on AWS fetches user-supplied profile image URLs server-side. An attacker supplies the internal link-local address `169.254.169.254` to steal IAM role credentials. What vulnerability is this, and which AWS control mitigates it?
- A) CSRF — Add a CSP header
- B) SSRF — Enforce **IMDSv2** (session-oriented token + hop limit) and strict outbound allowlists
- C) Clickjacking — Add `X-Frame-Options: DENY`
- D) Buffer Overflow — Enable DEP
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **SSRF (OWASP A10)** tricks the server into making internal requests. **IMDSv2** requires a custom HTTP `PUT` token header that simple GET-based SSRF requests cannot supply.
</details>

**Q36.** In **Burp Suite Intruder**, you have **two** payload positions (username and password) and want to test **every username with every password** combination. Which attack type should you select?
- A) Sniper
- B) Battering Ram
- C) Pitchfork
- D) Cluster Bomb
<details><summary>Show Answer & Explanation</summary>

**Answer: D** — **Cluster Bomb** iterates through the Cartesian product of multiple independent payload sets. (*Pitchfork* pairs them row-by-row; *Battering Ram* puts the same payload in all slots; *Sniper* tests one slot at a time.)
</details>

**Q37.** When testing a login form for SQL Injection, the application displays **no database errors** and **no extra rows**, yet responds in **5 seconds** instead of **0.2 seconds** only when a conditional delay expression evaluates true. Which class of SQLi is this?
- A) Error-based In-Band SQLi
- B) Time-Based Blind SQLi
- C) Out-of-Band DNS SQLi
- D) Second-Order Cached SQLi
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Inferring true/false logic exclusively from measurable response latency indicates **Time-Based Blind SQL Injection**.
</details>

**Q38.** What is the **single MOST effective, primary defense** against SQL Injection across any programming language?
- A) Blacklisting single quotes with a regex
- B) Displaying friendly custom 500 error pages
- C) Using **parameterized queries (prepared statements)** so input is strictly separated from SQL syntax
- D) Hiding database names inside JavaScript comments
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — **Prepared statements / parameterized queries** bind user input strictly as data literals at the driver/database protocol level, preventing input from ever altering query structure.
</details>

---

### Domain 6: Wireless Network Hacking (Q39–Q41)

**Q39.** Why was **WEP** fundamentally broken and retired even when administrators configured longer keys?
- A) It used a 512-bit RSA handshake
- B) It reused a tiny **24-bit Initialization Vector (IV)** in plaintext over RC4, letting attackers recover the key quickly from captured traffic
- C) It required certificate pinning on every phone
- D) It operated exclusively on 60 GHz millimeter wave
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — With only 24 bits, IVs repeat rapidly on busy networks, exposing RC4 keystream collisions that allow mathematical key recovery.
</details>

**Q40.** Which security improvement introduced in **WPA3-Personal** replaces the legacy PSK 4-way handshake to resist offline dictionary attacks?
- A) WEP Shared Key
- B) Simultaneous Authentication of Equals (**SAE / Dragonfly**) handshake
- C) TKIP per-packet mixing
- D) Open Wi-Fi captive portals
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **WPA3 SAE** provides forward secrecy and forces active online interaction per password guess, neutralizing passive capture + offline cracking.
</details>

**Q41.** Which IEEE 802.11 amendment protects wireless **deauthentication and disassociation management frames** against spoofing attacks?
- A) 802.11b
- B) 802.11w (Protected Management Frames / PMF)
- C) 802.3af
- D) 802.1Q
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **802.11w (PMF)** cryptographically protects unicast/broadcast management frames, stopping forged deauth storms.
</details>

---

### Domain 7: Mobile Platform, IoT & OT Hacking (Q42–Q45)

**Q42.** During an Android APK audit, a tester decompiles bytecode using `JADX-GUI` and finds an AWS secret key hardcoded inside `strings.xml`. Which mitigation aligns best with OWASP Mobile guidance?
- A) Rename `strings.xml` to `data.txt`
- B) Keep privileged API credentials strictly on a trusted backend server and authenticate mobile users with short-lived tokens
- C) Base64-encode the key inside the APK
- D) Require landscape orientation
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Anything shipped inside a client APK can be reverse-engineered regardless of encoding or obfuscation. Secrets belong server-side.
</details>

**Q43.** What is the primary security risk of **rooting (Android)** or **jailbreaking (iOS)** an enterprise-managed device?
- A) Screen brightness increases permanently
- B) It bypasses OS application sandboxing, code-signing enforcement, and hardware-backed security boundaries
- C) It disables Wi-Fi encryption globally
- D) It converts TCP connections into UDP
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Root/jailbreak breaks the OS trust model, letting malicious apps read other apps' private storage and tamper with MDM controls.
</details>

**Q44.** An engineer assesses a smart-home temperature sensor publishing telemetry over TCP port `1883` without TLS or authentication. Which IoT protocol is running on port `1883`?
- A) CoAP
- B) MQTT (plaintext default; TLS uses port `8883`)
- C) Modbus TCP
- D) SNMP
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **MQTT** defaults to TCP `1883` (unencrypted) and `8883` (MQTTS over TLS). Always enforce TLS + client authentication + topic ACLs.
</details>

**Q45.** Why do **OT / ICS (SCADA & PLC)** security teams prioritize **Availability and physical Safety** ahead of Confidentiality—unlike traditional corporate IT teams?
- A) Industrial networks never store sensitive designs
- B) Unplanned downtime or abrupt active scanning can crash fragile legacy PLCs, disrupt power/water, or cause physical harm
- C) Encryption is illegal on factory floors
- D) OT protocols cannot run on Ethernet
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — In cyber-physical environments (often modeled by the **Purdue Model** with **data diodes**), safety and uptime take precedence (`AIC` vs `CIA`). Passive monitoring replaces aggressive active scans.
</details>

---

### Domain 8: Cloud Computing (Q46–Q48)

**Q46.** Under the Cloud **Shared Responsibility Model**, who is responsible for configuring IAM least-privilege policies, encrypting customer databases, and securing application code in an **IaaS** virtual machine?
- A) Exclusively the cloud provider
- B) Exclusively the hardware manufacturer
- C) The **cloud customer**
- D) The public DNS registrar
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — The cloud provider secures security **OF** the cloud (physical facilities, hypervisors); the customer always owns security **IN** the cloud (data, IAM, OS patching in IaaS, app code).
</details>

**Q47.** A container running inside Kubernetes is configured with `privileged: true` and mounts the host root filesystem `/`. What major risk does this introduce?
- A) Slower DNS caching only
- B) Trivial **container escape** to full host node compromise
- C) Automatic TLS downgrade
- D) Loss of container logs only
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Privileged containers share dangerous Linux capabilities and host device access, enabling straightforward breakout to the underlying node. Use rootless, minimal images and Pod Security Standards (`restricted`).
</details>

**Q48.** Which cloud service category automatically scans multi-cloud configurations (AWS/Azure/GCP) to detect publicly readable storage buckets, open security groups, and overly permissive IAM roles?
- A) CDN
- B) CSPM (Cloud Security Posture Management)
- C) DHCP Relay
- D) HSM
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — **CSPM** continuously audits cloud control-plane posture against benchmarks (CIS, NIST) to catch misconfigurations before attackers do.
</details>

---

### Domain 9: Cryptography (Q49–Q50)

**Q49.** Alice wants to send Bob an **encrypted** contract that **only Bob can read**, AND Bob wants proof it truly came from Alice and wasn't tampered with. Which keys does Alice use?
- A) Encrypt with Alice's private key; sign with Bob's public key
- B) Encrypt with **Bob's public key** (or a random symmetric key wrapped with it); **sign the hash with Alice's private key**
- C) Encrypt with Base64; sign with MD5
- D) Encrypt with SHA-256; sign with AES-128
<details><summary>Show Answer & Explanation</summary>

**Answer: B** — Confidentiality = encrypt with receiver's **public** key. Authenticity + integrity + non-repudiation = sign digest with sender's **private** key.
</details>

**Q50.** Which algorithm family is the modern recommended standard for **storing user passwords** in a database because it is intentionally **slow and memory-hard** against GPU cracking?
- A) MD5
- B) SHA-1
- C) Argon2id (with per-user random salt)
- D) Unsalted CRC32
<details><summary>Show Answer & Explanation</summary>

**Answer: C** — Fast hashes (MD5, SHA-1, SHA-256) let GPUs test billions of guesses per second. **Argon2id** (or bcrypt/scrypt) adds memory hardness and random salts to defeat brute-force scaling.
</details>

---

## 6. CEH Practical Style Lab Scenarios (5 Hands-On Drills)

> Perform these strictly inside authorized local VMs, EC-Council iLabs, or dedicated practice platforms.

1. **Recon & Enumeration Drill:** Given an isolated subnet, identify all live hosts, detect running OS/service versions, and locate anonymous SMB/FTP shares or exposed SNMP community trees.
2. **Packet Forensics Drill (Wireshark):** Open a lab PCAP, extract cleartext credentials from legacy protocols (HTTP/FTP/Telnet), locate suspicious ARP spoofing duplicates, and compute the offending host's MAC address.
3. **Web App Audit Drill (Burp Suite / OWASP Juice Shop / DVWA):** Intercept a login or profile request, test authorization boundaries (`IDOR`), inspect cookie security flags (`HttpOnly`/`Secure`/`SameSite`), and verify parameterized query behavior.
4. **Hash & Crypto Drill:** Identify a sample hash format, crack a deliberately weak lab password using a standard wordlist, decode nested Base64/hex encodings, and inspect an X.509 TLS certificate expiration/SAN list with `openssl`.
5. **Defensive Validation Drill:** Review a host log snippet to flag a brute-force source IP, identify suspicious child-process spawning, and write one concise SIEM/Wazuh detection rule or firewall remediation action.

---

## 7. Master Last-Day Quick-Recall Sheet

| Concept / Port | Instant Exam Recall |
| :--- | :--- |
| **Ports to Memorize** | `20/21` FTP • `22` SSH • `23` Telnet • `25` SMTP • `53` DNS • `67/68` DHCP • `69` TFTP • `80/443` HTTP/S • `88` Kerberos • `110` POP3 • `123` NTP • `135` RPC • `137–139` NetBIOS • `143` IMAP • `161/162` SNMP • `389/636` LDAP/S • `445` SMB • `502` Modbus • `1433` MSSQL • `1883/8883` MQTT/S • `2049` NFS • `3306` MySQL • `3389` RDP • `5432` PostgreSQL |
| **Top Fix Map** | SQLi → **Prepared Statements** • XSS → **Output Encoding + CSP** • CSRF → **Anti-CSRF Token + SameSite** • SSRF → **Allowlist + IMDSv2** • ARP Spoof → **DAI + DHCP Snooping** • MAC Flood → **Port Security** • Password Cracking → **MFA + Argon2id** • Wi-Fi Deauth → **802.11w PMF** • WEP/WPA2 Weak PSK → **WPA3 SAE** |
| **Crypto One-Liner** | **Confidentiality** = Receiver's Public Key • **Digital Signature** = Sender's Private Key • **Hashing** = One-way Integrity • **AES-256-GCM** = Symmetric • **RSA / ECC** = Asymmetric • **TLS 1.3** = Transport |
| **Key Formulas** | **Risk** = Threat × Vulnerability × Impact (or Likelihood × Impact) • **SLE** = AV × EF • **ALE** = SLE × ARO |
| **AI in CEH v13** | Offensive AI (deepfakes, smart phishing, recon scaling) • Defensive AI (UEBA, EDR anomaly triage) • Securing AI (prompt injection, data poisoning, model leakage) |

---

<div align="center">

**[🏠 Back to CEH v13 Hub](./README.md) • [🚀 Start Module 01](./Module%2001/README.md) • [🗺️ Cyber-Blog Root](../README.md)**

</div>
