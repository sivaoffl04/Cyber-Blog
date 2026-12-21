<div align="center">

![CEH v13 Official Exam Blueprint v5.0 & Pattern](./images/diagrams/cehv13_exam_blueprint.png)

# 📘 CEH v13 — Complete Comprehensive Master Lesson (R&D Edition)
### Independent Self-Study Textbook • Weighted to Verified EC-Council Exam Transcript (125 Questions) • Easy English • Zero Unexplained Abbreviations

[![Total Questions](https://img.shields.io/badge/Exam%20Total-125%20Questions-ef4444?style=for-the-badge&logo=target)](#2-ceh-exam-weightage-breakdown)
[![Sections](https://img.shields.io/badge/Domains-9%20Official%20Sections-6366f1?style=for-the-badge)](#2-ceh-exam-weightage-breakdown)
[![Modules](https://img.shields.io/badge/Coverage-All%2020%20Modules-06b6d4?style=for-the-badge)](#1-module-introduction-and-learning-objectives)
[![Practice Exam](https://img.shields.io/badge/Final%20Exam-30%20Questions%20%2B%20Full%20Key-10b981?style=for-the-badge)](#11-practice-examination-questions)

[🏠 CEH v13 Hub](./README.md) • [🎯 Exam Pattern & 50 MCQs](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📚 Complete Glossary](#9-complete-abbreviation-and-terminology-glossary) • [📝 Practice Exam](#11-practice-examination-questions) • [🗺️ Repo Root](../README.md)

</div>

---

> [!IMPORTANT]
> **Source, Privacy & Educational Safety Notice:**
> - **Weightage Grounding:** Every question count in this lesson comes directly from the uploaded **EC-Council Certified Ethical Hacker (CEH) Exam Transcript** dated December 8, 2026 (Total Score: `125.00`, 9 sections summing to exactly `125`). Personal candidate identity fields from that transcript are intentionally **omitted** for privacy.
> - **No Guaranteed-Question Claims:** Exam weights show *how many questions come from each domain*, never guaranteed verbatim questions. Every practice item in Section 11 is **100% original** and educational.
> - **Authorized Lab Scope Only:** Every security technique, command, and workflow described here is strictly for **educational study, defensive engineering, and legally authorized security testing** with prior written permission. All IP addresses in examples use reserved documentation ranges from **RFC 5737** (Request for Comments 5737: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`).
> - **Missing/Unclear Transcript Items Flagged Honestly:** The transcript header reads `TestName :Certified Ethical Hacker` without printing the version label `"v13"` or exam code `"312-50"`, and it does **not** state the exact minimum passing cut score (it confirms only `122/125 = Passed`) or a standalone Artificial Intelligence (AI) domain. However, all 9 section names and exact counts (`30, 21, 19, 18, 12, 7, 6, 6, 6`) match **EC-Council CEH Exam Blueprint v5.0** used for CEH v13 (`312-50`).

---

## 📋 Table of Contents

1. [Module Introduction and Learning Objectives](#1-module-introduction-and-learning-objectives)
2. [CEH Exam Weightage Breakdown](#2-ceh-exam-weightage-breakdown)
3. [Detailed Explanations of Every Topic and Subtopic](#3-detailed-explanations-of-every-topic-and-subtopic)
   - [3A. HIGH PRIORITY — Network and Perimeter Hacking (30 Qs | 24.0% | Modules 08–12)](#3a-high-priority--network-and-perimeter-hacking-30-qs--240--modules-0812)
   - [3B. HIGH PRIORITY — Reconnaissance Techniques (21 Qs | 16.8% | Modules 02–04)](#3b-high-priority--reconnaissance-techniques-21-qs--168--modules-0204)
   - [3C. HIGH PRIORITY — System Hacking Phases and Attack Techniques (19 Qs | 15.2% | Modules 05–07)](#3c-high-priority--system-hacking-phases-and-attack-techniques-19-qs--152--modules-0507)
   - [3D. HIGH PRIORITY — Web Application Hacking (18 Qs | 14.4% | Modules 13–15)](#3d-high-priority--web-application-hacking-18-qs--144--modules-1315)
   - [3E. MEDIUM PRIORITY — Mobile Platform, IoT, and OT Hacking (12 Qs | 9.6% | Modules 17–18)](#3e-medium-priority--mobile-platform-iot-and-ot-hacking-12-qs--96--modules-1718)
   - [3F. COMPACT PRIORITY — InfoSec Overview, Wireless, Cloud, and Cryptography (25 Qs | 20.0% | Modules 01, 16, 19, 20)](#3f-compact-priority--infosec-overview-wireless-cloud-and-cryptography-25-qs--200--modules-01-16-19-20)
4. [Important Tools and Commands](#4-important-tools-and-commands)
5. [Important Protocols, Ports, and Technical Numbers](#5-important-protocols-ports-and-technical-numbers)
6. [Comparisons and Differences Between Related Concepts](#6-comparisons-and-differences-between-related-concepts)
7. [Real-World Cybersecurity Applications](#7-real-world-cybersecurity-applications)
8. [High-Priority Examination Notes](#8-high-priority-examination-notes)
9. [Complete Abbreviation and Terminology Glossary](#9-complete-abbreviation-and-terminology-glossary)
10. [Quick Revision Sheet](#10-quick-revision-sheet)
11. [Practice Examination Questions](#11-practice-examination-questions)
    - [Complete Answer Key and Detailed Option-by-Option Explanations](#complete-answer-key-and-detailed-option-by-option-explanations)

---

## 1. Module Introduction and Learning Objectives

### What Is This Master Lesson?

Think of preparing for the **Certified Ethical Hacker (CEH)** exam like training to become a **licensed building safety inspector**. A criminal breaks into a building to steal or damage property. An **ethical hacker** (also called a **white-hat hacker** or **penetration tester**) is hired with **written legal permission** to walk through the exact same thinking process—finding unlocked windows, weak doors, leaky pipes, and confusing alarm wiring—so the building owner can lock everything down *before* criminals arrive.

This document is a **complete, self-contained teaching lesson** uniting your repository's **20 CEH v13 module notes** with the **exact 9-domain question distribution** recorded on an official **EC-Council (International Council of E-Commerce Consultants)** CEH exam transcript. Every technical abbreviation is expanded the **first time it appears**, explained in plain English, paired with a real-world analogy, and connected directly to how defenders detect and stop the threat.

### Learning Objectives

By studying this lesson from start to finish, you will be able to:

1. **Explain the full ethical hacking lifecycle** from legal scoping and reconnaissance through exploitation, post-exploitation, reporting, and defensive retesting.
2. **Allocate study time intelligently** according to verified EC-Council exam weights rather than reading every topic blindly with equal time.
3. **Trace how core protocols, attacks, and defenses work step by step**—including Layer 2 switching attacks, Layer 3/4 scanning and flooding, Layer 7 web vulnerabilities, wireless handshakes, mobile/IoT/OT architectures, cloud shared responsibility, and modern cryptography.
4. **Distinguish easily confused concepts** under exam pressure (for example, *Intrusion Detection System (IDS)* vs. *Intrusion Prevention System (IPS)*, *Tailgating* vs. *Piggybacking*, *Cross-Site Scripting (XSS)* vs. *Cross-Site Request Forgery (CSRF)*, and *Encryption* vs. *Hashing* vs. *Digital Signatures*).
5. **Interpret defensive and auditing tool outputs** safely, mapping tool flags and port numbers to exact findings and remediation controls.
6. **Score confidently on scenario-based, fact-recall, and differentiation Multiple-Choice Questions (MCQs)** using the 30-question mock exam in Section 11.

### How to Read This Lesson (4-Color Exam Labels)

- **`[UNDERSTAND]`** — Core *why/how* mechanics. If you understand this, you can answer any reworded scenario question.
- **`[MEMORIZE]`** — Exact ports, acronyms, RFC numbers, scan flags, standards, and formulas you should recall quickly.
- **`[DIFFERENTIATE]`** — Pairs of similar terms that exams frequently swap as distractors.
- **`[APPLY]`** — Practical workflow judgment: reading outputs, picking the *first* safe step, or selecting the *best primary* fix.

---

## 2. CEH Exam Weightage Breakdown

### Verified Question Distribution (125 Total Questions)

The table below comes directly from the uploaded **EC-Council CEH Exam Transcript** (December 8, 2026) and maps each official section to the corresponding study modules in this repository (`CEHv13/Module 01`–`Module 20`).

| Priority Tier | Official Exam Section Name | Exact Qs (of 125) | Exact % | Rounded Blueprint % | Mapped Repository Modules | Recommended Study Time Share |
| :---: | :--- | :---: | :---: | :---: | :--- | :---: |
| **HIGH #1** | **Network and Perimeter Hacking** | **30** | **24.0%** | 24% | [M08](./Module%2008/README.md), [M09](./Module%2009/README.md), [M10](./Module%2010/README.md), [M11](./Module%2011/README.md), [M12](./Module%2012/README.md) | **~24%** |
| **HIGH #2** | **Reconnaissance Techniques** | **21** | **16.8%** | 17% | [M02](./Module%2002/README.md), [M03](./Module%2003/README.md), [M04](./Module%2004/README.md) | **~17%** |
| **HIGH #3** | **System Hacking Phases and Attack Techniques** | **19** | **15.2%** | 15% | [M05](./Module%2005/README.md), [M06](./Module%2006/README.md), [M07](./Module%2007/README.md) | **~15%** |
| **HIGH #4** | **Web Application Hacking** | **18** | **14.4%** | 14% | [M13](./Module%2013/README.md), [M14](./Module%2014/README.md), [M15](./Module%2015/README.md) | **~15%** |
| **MEDIUM** | **Mobile Platform, IoT, and OT Hacking** | **12** | **9.6%** | 10% | [M17](./Module%2017/README.md), [M18](./Module%2018/README.md) | **~10%** |
| **LOW / COMPACT** | **Information Security and Ethical Hacking Overview** | **7** | **5.6%** | 6% | [M01](./Module%2001/README.md) | **~5%** |
| **LOW / COMPACT** | **Cloud Computing** | **6** | **4.8%** | 5% | [M19](./Module%2019/README.md) | **~4.5%** |
| **LOW / COMPACT** | **Cryptography** | **6** | **4.8%** | 5% | [M20](./Module%2020/README.md) | **~4.5%** |
| **LOW / COMPACT** | **Wireless Network Hacking** | **6** | **4.8%** | 5% | [M16](./Module%2016/README.md) | **~4.5%** |
| **TOTAL** | **All 9 Official Exam Sections** | **125** | **100.0%** | **101%*** | **Modules 01–20** | **100%** |

*\*Factual Note & Correction:* Published CEH Blueprint summaries often display **`101%`** as the total because each percentage is independently rounded to the nearest integer (`24+17+15+14+10+6+5+5+5 = 101`). The actual transcript proves the exam contains **exactly 125 questions** summing to **100.0%**.

### Visual Priority Allocation

![Visual Priority Allocation](./images/concepts/master_d01_visual_priority_allocation.png)

> [!TIP]
> **Why Even "Low-Weightage" Domains Matter:** The transcript example scored **122/125** (`97.6%`), missing only 1 question each in Network (`29/30`), Recon (`20/21`), and System Hacking (`18/19`), while scoring **100%** in Web (`18/18`), Mobile/IoT/OT (`12/12`), Overview (`7/7`), Cloud (`6/6`), Cryptography (`6/6`), and Wireless (`6/6`). Those four "compact" domains total **25 questions (20%)**—often the exact margin between passing comfortably and falling short! Never skip them; simply study them **tightly and precisely**.

### Other Transcript Details Worth Knowing

- **ESG (Environmental, Social, and Governance):** EC-Council issues **digital certificates only** by default; physical printed certificates are optional purchases.
- **CRA (Candidate Retest Audit):** Post-exam security review runs on all exam results (typically issued within 7 working days). Any testing irregularity triggers EC-Council's CRA verification process.
- **Beta Exams:** Occasional beta forms do *not* show immediate Pass/Fail until EC-Council finishes statistical standard-setting (roughly four weeks after the beta window).
- **CEH v13 Artificial Intelligence (AI) Integration:** Based on EC-Council's Blueprint v5.0 documentation (not separately printed on the transcript), AI/ML (Machine Learning) concepts appear *inside* existing sections—such as AI-assisted OSINT (Open-Source Intelligence), smart scanning, deepfake phishing, evading behavioral EDR (Endpoint Detection and Response), and defending LLM (Large Language Model) APIs.

---

## 3. Detailed Explanations of Every Topic and Subtopic

Every domain below follows the exact exam weightage order—**from heaviest (30 questions) to lightest (6 questions)**—with depth proportional to exam importance.

---

### 3A. HIGH PRIORITY — Network and Perimeter Hacking (30 Qs | 24.0% | Modules 08–12)

> **Why This Is #1:** Almost **one in four exam questions** (`30 of 125`) comes from this single section! It spans five full modules: **Sniffing (M08)**, **Social Engineering (M09)**, **Denial-of-Service (M10)**, **Session Hijacking (M11)**, and **Evading IDS, Firewalls, and Honeypots (M12)**.

#### 3A.1 Network Sniffing (Module 08)

##### Definition, Purpose, and Simple Analogy
**Network sniffing** (also called **packet capture** or **wiretapping**) is the process of intercepting and inspecting network traffic frames or packets as they travel across a wire or radio link. Imagine living in an apartment building: on an old **hub** (shared hallway), whenever one person talks, *every* apartment door hears it. On a modern **switch** (private intercoms), audio only goes to the intended door—so an eavesdropper must trick the switch or attach to a mirror port.

##### Core Concepts and How Sniffing Works `[UNDERSTAND]`
1. **Promiscuous Mode vs. Monitor Mode:**
   - Normally, a **NIC (Network Interface Card)** drops any frame whose destination **MAC (Media Access Control)** address does not match its own hardware address.
   - **Promiscuous mode** tells a wired NIC: *"Hand every frame you physically receive up to the Operating System (OS), even if it belongs to someone else."*
   - **Monitor mode** is the wireless **IEEE 802.11** (Institute of Electrical and Electronics Engineers 802.11 Wi-Fi) equivalent: it captures raw radio frames (including management beacons) without joining any access point.
2. **Passive Sniffing vs. Active Sniffing `[DIFFERENTIATE]`:**
   - **Passive sniffing** simply *listens* without sending packets—works on shared hubs, wireless airwaves, or a **TAP (Test Access Point)** / **SPAN (Switched Port Analyzer)** port mirror. Hard to detect because it generates no network noise.
   - **Active sniffing** *injects* crafted traffic into a switched network to redirect frames toward the sniffer (for example, MAC flooding or ARP poisoning). Faster on modern switches, but noisier and detectable.
3. **Hardware vs. Software Sniffers:**
   - **Hardware protocol analyzers / network TAPs** sit physically inline on fiber or copper links and copy 100% of frames passively without dropping packets under heavy load (favored by **SOC — Security Operations Center** teams).
   - **Software sniffers** (`Wireshark`, `tcpdump`, `tshark`, `Zeek`) run on a host OS using capture drivers such as `Npcap` (Windows) or `libpcap` (Linux).

##### Cleartext Protocols at Immediate Risk `[MEMORIZE]`
Whenever an application sends data without **TLS (Transport Layer Security)** or **SSH (Secure Shell)** encryption, anyone sniffing the path reads usernames, passwords, and session tokens in plain text:

| Insecure Cleartext Protocol | Default Port | Transport | Secure Encrypted Replacement | Secure Port |
| :--- | :---: | :---: | :--- | :---: |
| **HTTP** (Hypertext Transfer Protocol) | `80` | **TCP** (Transmission Control Protocol) | **HTTPS** (HTTP over TLS) | `443` |
| **FTP** (File Transfer Protocol) | `20 / 21` | TCP | **SFTP** (SSH File Transfer) / **FTPS** (FTP over TLS) | `22` / `990` |
| **Telnet** (Teletype Network) | `23` | TCP | **SSH** (Secure Shell) | `22` |
| **SMTP** (Simple Mail Transfer Protocol) | `25` | TCP | **SMTPS** / **STARTTLS** submission | `465 / 587` |
| **POP3** (Post Office Protocol v3) | `110` | TCP | **POP3S** (POP3 over TLS) | `995` |
| **IMAP** (Internet Message Access Protocol) | `143` | TCP | **IMAPS** (IMAP over TLS) | `993` |
| **SNMPv1 / v2c** (Simple Network Management Protocol) | `161 / 162` | **UDP** (User Datagram Protocol) | **SNMPv3** (`authPriv` authentication + encryption) | `161 / 162` |
| **LDAP** (Lightweight Directory Access Protocol) | `389` | TCP/UDP | **LDAPS** (LDAP over TLS) | `636` |

##### Major Layer 2 & Naming Attacks (Step-by-Step)
- **MAC Flooding (CAM Table Overflow):**
  - Every managed switch keeps a **CAM (Content Addressable Memory)** table mapping each switch port to learned MAC addresses. That table has finite memory.
  - *Workflow:* An attacker sends thousands of Ethernet frames carrying random fake source MAC addresses → the CAM table fills completely → unable to learn where real hosts sit, the switch **fails open** and behaves like a **hub**, broadcasting unicast traffic out *every* port so the attacker can sniff it passively.
  - *Primary Fix:* **Port Security** (`switchport port-security`), which caps the maximum learned MAC addresses per port and drops or shuts down excess traffic.
- **DHCP (Dynamic Host Configuration Protocol) Starvation & Rogue DHCP Server:**
  - Normal DHCP follows **DORA** (**Discover → Offer → Request → Acknowledge**) over **UDP 67 (server)** and **UDP 68 (client)**.
  - *Starvation:* Attacker sends rapid DHCP Discover messages with spoofed MAC addresses until the DHCP server exhausts its entire **IP (Internet Protocol)** address pool → legitimate users lose connectivity (Denial-of-Service!).
  - *Rogue DHCP Server:* Once the real pool is empty (or via faster replies), the attacker answers client requests offering *themselves* as the **Default Gateway** and **DNS (Domain Name System)** server → creating a **MitM (Man-in-the-Middle)** detour.
  - *Primary Fix:* **DHCP Snooping**, which classifies switch ports as **trusted** (real DHCP server uplink) or **untrusted** (user ports) and drops rogue Offers arriving on untrusted ports.
- **ARP (Address Resolution Protocol) Poisoning / Spoofing:**
  - ARP resolves a known IPv4 address (Layer 3) to a physical MAC address (Layer 2). **Critical flaw:** ARP is **stateless**—hosts blindly cache unsolicited replies (*gratuitous ARP*) without asking!
  - *Workflow:* Attacker sends forged ARP replies to the victim (*"I am the router's IP at MY MAC"*) AND to the router (*"I am the victim's IP at MY MAC"*). Both update their ARP caches. Traffic flows **Victim → Attacker → Router → Internet**, enabling sniffing, tampering, or session theft while keeping the connection alive (if IP forwarding is enabled).

![Major Layer 2 & Naming Attacks (Step-by-Step)](./images/concepts/master_d02_major_layer_2_naming_attacks_ste.png)

  - *Primary Fix:* **DAI (Dynamic ARP Inspection)**—*critical exam prerequisite:* **DHCP Snooping MUST be enabled first** because DAI checks ARP packets against the trusted IP-to-MAC-to-port binding table built by DHCP Snooping!
- **DNS Spoofing vs. DNS Cache Poisoning:**
  - **DNS Spoofing** intercepts or races a victim's lookup on a local segment (often via MitM) and returns a fake IP record (e.g., phishing clone for a banking site).
  - **DNS Cache Poisoning** injects a forged record into a recursive DNS resolver's memory, poisoning *every* user relying on that resolver until the **TTL (Time To Live)** expires.
  - *Primary Fix:* **DNSSEC (Domain Name System Security Extensions)** for cryptographic signature validation, plus **DoH (DNS over HTTPS)** / **DoT (DNS over TLS)** for encrypted client queries.

##### Detecting Sniffing & Real-World Scenario
- *Detection methods:* Checking for NIC interfaces in promiscuous mode locally; sending an **ARP probe with an intentionally bogus MAC** (a promiscuous host sometimes replies anyway); **latency / RTT (Round-Trip Time)** spikes; reverse DNS lookups triggered by noisy sniffers; **IDS / NDR (Network Detection and Response)** alerts on duplicate ARP claims or sudden bursts of unique source MACs.
- *Misconception to avoid:* Many beginners think "switching stops all sniffing." **False!** Switches stop passive eavesdropping on *other* ports, *not* active attacks like ARP poisoning, DHCP spoofing, or MAC flooding unless Layer 2 protections are configured.
- *Advantages / Limitations of Passive Sniffing vs. TAPs:* Network TAPs never introduce latency or drop packets at line rate, whereas SPAN ports can drop mirrored packets when oversubscribed and consume switch CPU (Central Processing Unit).

---

#### 3A.2 Social Engineering (Module 09)

##### Definition, Purpose, and Simple Analogy
**Social engineering** is manipulating **human psychology** rather than software bugs to trick people into handing over credentials, money, access badges, or sensitive files. Think of a thief who never picks the bank's steel lock—instead, they wear a convincing maintenance uniform, carry a clipboard, sound stressed, and wait for a polite employee to buzz them right through the door.

##### Cialdini's 6 Psychological Triggers `[UNDERSTAND]`
| Principle | How Attackers Trigger It | Everyday Lure Example |
| :--- | :--- | :--- |
| **Authority** | Impersonating executives, IT admins, police, or auditors | *"This is the Chief Information Security Officer (CISO)—send the audit file now."* |
| **Scarcity / Urgency** | Artificial deadlines preventing careful thinking | *"Your payroll account will be suspended in 15 minutes!"* |
| **Reciprocity** | Offering a small favor first to encourage compliance | *"I already cleared your IT ticket—just read me the code to finalize."* |
| **Social Proof** | Claiming "everyone else already complied" | *"All other department leads already signed this HR update."* |
| **Liking** | Building friendly rapport via small talk or shared traits | Friendly LinkedIn chat praising a target's recent conference talk |
| **Consistency / Commitment** | Getting a tiny "yes" first, then escalating requests | Simple survey reply followed by a credential login prompt |

##### 4-Phase Social Engineering Lifecycle
1. **Research & Target Selection:** Gather OSINT (job titles, Org charts, vendors, travel posts, help-desk scripts).
2. **Hook & Engagement:** Initiate contact via email, phone, SMS (Short Message Service), chat, or physical visit to build trust.
3. **Play / Exploitation:** Trigger urgency or authority to obtain the password, **MFA (Multi-Factor Authentication)** push approval, wire transfer, or physical entry.
4. **Exit:** Close interaction cleanly without arousing suspicion (leaving victims unaware they were targeted).

##### Complete Taxonomy of Social Engineering Attacks `[MEMORIZE]` `[DIFFERENTIATE]`
| Channel / Type | Attack Name | Plain-English Mechanism |
| :--- | :--- | :--- |
| **Computer-Based** | **Phishing** | Mass fake emails/sites trying to steal credentials or drop malware |
| **Computer-Based** | **Spear Phishing** | Highly researched phishing targeting *one specific person or organization* |
| **Computer-Based** | **Whaling** | Spear phishing aimed strictly at **C-suite executives** (CEO, CFO, CTO) |
| **Computer-Based** | **Clone Phishing** | Copying a real legitimate past email and swapping the link/attachment for a malicious one |
| **Computer-Based** | **BEC** (Business Email Compromise) | Impersonating an executive or vendor to reroute invoice payments or wire transfers |
| **Computer-Based** | **Watering Hole** | Compromising a third-party website *that the target group regularly visits* |
| **Computer-Based** | **Baiting** | Leaving an enticing infected **USB** (Universal Serial Bus) drive or free download for curiosity to trigger |
| **Mobile / Voice** | **Vishing** | **Voice phishing** over phone calls (often using spoofed caller ID or AI voice clones) |
| **Mobile / Voice** | **Smishing** | **SMS phishing** text messages with shortened malicious links |
| **Mobile / Visual** | **Quishing** | **QR (Quick Response) code phishing** hiding malicious URLs from text-only email scanners |
| **Human / In-Person** | **Pretexting** | Inventing a believable backstory (e.g., *"I am from telecom checking fiber lines"*) |
| **Human / In-Person** | **Quid Pro Quo** | Promising a fake benefit/IT help in exchange for login details or running software |
| **Human / In-Person** | **Tailgating** | Sneaking through a locked door behind an authorized employee **WITHOUT** their knowledge/consent |
| **Human / In-Person** | **Piggybacking** | Entering a locked door **WITH** the authorized employee's unwitting consent (e.g., politely holding the door) |
| **Human / In-Person** | **Shoulder Surfing** | Reading passwords, **PINs** (Personal Identification Numbers), or screens over someone's shoulder |
| **Human / In-Person** | **Dumpster Diving** | Searching trash for unshredded network maps, sticky notes, invoices, or employee lists |
| **Human / In-Person** | **Diversion Theft** | Redirecting a real delivery/courier shipment to an attacker-controlled location |
| **Human / Online** | **Honey Trap** | Building a fake romantic/personal relationship to extract secrets or money |

##### Insider Threats & Identity Theft
- **Three insider threat categories `[DIFFERENTIATE]`:**
  1. **Malicious Insider:** Deliberately steals or sabotages data (revenge, bribery, espionage).
  2. **Negligent / Accidental Insider:** Honest mistake (misdirected email, weak password, clicking a phish). *Statistically common and reduced through training + technical guardrails.*
  3. **Compromised Insider:** Legitimate employee account hijacked by an external attacker (e.g., infostealer cookie theft).
- **AI Deepfakes (CEH v13):** Attackers use **Generative AI** and **LLMs** to write flawless, native-language phishing emails (ending the old advice *"just look for bad grammar!"*) and clone executive voices/videos in real time.

##### Defense Architecture (Technical + Human)
- **Email Authentication Trio `[MEMORIZE]`:**
  - **SPF** (Sender Policy Framework): DNS **TXT** record listing authorized *sending IP addresses* for a domain.
  - **DKIM** (DomainKeys Identified Mail): Cryptographic signature added to email headers, verified via a public key stored in DNS, proving the email was **not altered in transit**.
  - **DMARC** (Domain-based Message Authentication, Reporting & Conformance): Policy DNS record (`p=none | quarantine | reject`) telling receivers what to do if SPF/DKIM alignment fails, plus reporting addresses. (*Optional bonus:* **BIMI** — Brand Indicators for Message Identification — displays verified company logos.)
- **FIDO2 / WebAuthn (Fast IDentity Online 2 / Web Authentication):** **Phishing-resistant hardware MFA** bound cryptographically to the legitimate site's domain origin—even if a user visits a lookalike page, the key refuses to sign!
- **Process Controls:** Mandatory **out-of-band callback verification** (calling a pre-approved directory number, never the number in the email), dual-approval finance transfers, **mantraps / turnstiles** preventing tailgating/piggybacking, cross-cut paper shredders, clean-desk policies, privacy screen filters, and **zero-blame phishing reporting** culture.
- *Limitations:* Awareness training alone *never* reaches 100% perfection—always backstop humans with FIDO2 MFA, DMARC `p=reject`, and **UEBA** (User and Entity Behavior Analytics).

---

#### 3A.3 Denial-of-Service & Distributed Denial-of-Service (Module 10)

##### Definition, Purpose, and Simple Analogy
A **DoS (Denial-of-Service)** attack makes a system, service, or network unavailable to legitimate users by exhausting bandwidth, memory, CPU, or connection tables. Imagine a bakery: if **one** prankster repeatedly calls and stays silent, that's **DoS**. If **5,000 tricked phones** call simultaneously, that's **DDoS (Distributed Denial-of-Service)**. If the prankster tricks **5,000 pizza shops** into calling the bakery *back* with giant orders using the bakery's caller ID, that's **DRDoS (Distributed Reflected Denial-of-Service)**.

##### Botnet Architecture
A **botnet** is a fleet of compromised Internet-connected devices (**zombies** or **bots**) secretly obeying a **botmaster** via **C2 (Command and Control)** infrastructure:
- **Centralized C2:** Uses **IRC** (Internet Relay Chat) or **HTTP/HTTPS** servers (*easier to set up, single point of takedown*).
- **Decentralized / P2P (Peer-to-Peer) C2:** Bots pass commands to each other (*no single central server, much harder to shut down*).
- **Handlers:** Intermediate relay servers shielding the botmaster's real IP.

##### The 3 Attack Categories & OSI Layer Mapping `[MEMORIZE]` `[DIFFERENTIATE]`
| Category | Primary Resource Exhausted | Measured In | Representative Attacks |
| :--- | :--- | :---: | :--- |
| **Volumetric (Floods)** | Network link bandwidth (pipe capacity) | **Gbps / Tbps** (Gigabits / Terabits per second) | **UDP** flood, **ICMP** (Internet Control Message Protocol) flood, **Smurf**, **Fraggle**, DNS/NTP/Memcached amplification |
| **Protocol (State-Exhaustion)** | Firewall/OS connection tables (CPU/RAM) | **pps** (packets per second) | **TCP SYN flood**, **Ping of Death**, **Teardrop**, **Land attack** |
| **Application-Layer (Layer 7)** | Web server threads, worker pools, database queries | **rps** (requests per second) | **Slowloris**, **Slow HTTP POST (RUDY — R-U-Dead-Yet)**, HTTP GET/POST floods |

##### Specific High-Yield Attacks (Step-by-Step)
- **TCP SYN Flood:** Normally TCP completes a **3-way handshake** (`SYN → SYN-ACK → ACK`). In a SYN flood, the attacker sends huge volumes of `SYN` packets (often with spoofed source IPs) and *never* replies with the final `ACK`. The server holds **half-open** entries in its **TCB (Transmission Control Block)** backlog queue until memory fills and real users are rejected. *Primary Fix:* **SYN Cookies** (server encodes connection state mathematically inside the `ISN` — Initial Sequence Number — without allocating memory until the final `ACK` arrives!).
- **Smurf vs. Fraggle `[DIFFERENTIATE]`:**
  - **Smurf:** Spoofed **ICMP Echo Request** sent to a network's directed broadcast address → every host replies to the victim (*ICMP = Smurf*).
  - **Fraggle:** Spoofed **UDP** packet (port 7 Echo / port 19 Chargen) sent to a broadcast address → every host floods the victim (*UDP = Fraggle*).
- **Legacy Packet Malformation Attacks (still on exams!):**
  - **Ping of Death:** Oversized fragmented ICMP packet exceeding the **65,535-byte** IPv4 maximum upon reassembly (crashing unpatched legacy stacks).
  - **Teardrop:** Overlapping IP fragment offset fields confusing reassembly logic.
  - **Land Attack:** Crafted TCP `SYN` packet where **Source IP = Destination IP** and **Source Port = Destination Port**, causing legacy hosts to loop replying to themselves.
- **Slowloris (Low-Bandwidth Layer 7):** Opens hundreds of TCP connections to a threaded web server and trickles incomplete HTTP headers every few seconds *without ever sending the final blank line (`\r\n\r\n`)*. Uses almost zero bandwidth yet freezes every worker slot!
- **DRDoS Amplification Attacks `[MEMORIZE]`:** Small query with **spoofed victim source IP** → reflector sends a much *larger* response straight to the victim:
  - **Memcached** (UDP `11211`): up to ~10,000–51,000× amplification (historic record floods)
  - **NTP** (Network Time Protocol, UDP `123`, legacy `monlist` command): ~500× amplification
  - **Chargen** (UDP `19`): ~350× amplification
  - **DNS** (UDP `53`, `ANY` / `EDNS0` queries): ~28–54× amplification
  - **SSDP** (Simple Service Discovery Protocol, UDP `1900`): ~30× amplification
- **PDoS (Permanent DoS / "Bricking"):** Destroys device firmware/hardware permanently (e.g., flashing corrupted firmware).
- **RDoS (Ransom DoS):** Threatening or running a DDoS attack to extort cryptocurrency payments.

##### DDoS Defenses & Incident Playbook
- **BCP 38 / uRPF (Best Current Practice 38 / Unicast Reverse Path Forwarding):** Deployed by **ISPs (Internet Service Providers)** and edge routers to drop packets leaving a customer network with **spoofed source IP addresses**—stopping reflection/amplification at the source!
- **Anycast CDN (Content Delivery Network) & Scrubbing Centers:** Absorb multi-Tbps volumetric floods across globally distributed edge servers before clean traffic reaches your origin.
- **Reverse Proxies / WAF (Web Application Firewall) / Rate Limiting:** Buffer full HTTP headers before passing to backend workers (completely stops Slowloris!), apply browser challenges, and throttle abusive clients.
- **BGP (Border Gateway Protocol) Blackholing / RTBH (Remotely Triggered Black Hole) & Flowspec:** Drops all traffic destined for an attacked IP upstream to save the rest of the corporate network.
- **Telemetry:** **NetFlow / sFlow / IPFIX** (IP Flow Information Export) spot sudden traffic spikes early.

---

#### 3A.4 Session Hijacking (Module 11)

##### Definition, Simple Analogy, and Key Distinction
**Session hijacking** is taking over an **already authenticated, active session** between a user and a server so the attacker inherits the victim's privileges *without* knowing their password or MFA code. Imagine attending a concert: **Spoofing** is printing a fake ticket to impersonate someone at the gate; **Session Hijacking** is stealing someone's **stamped wristband** *after* they already passed security.

##### 3 Phases of Session Hijacking
1. **Tracking / Sniffing:** Observe and capture an active session identifier (**Session ID** / cookie / bearer token) or TCP sequence numbers.
2. **Desynchronization:** *(Network-level)* Disconnect or quiet the real client (for example, via a spoofed `RST` — Reset — or packet delay) so the victim does not collide with injected commands.
3. **Command Injection / Replay:** Use the stolen token or predicted sequence number to impersonate the victim to the server.

##### Application-Level Hijacking Techniques `[UNDERSTAND]` `[DIFFERENTIATE]`
- **Session Sniffing:** Reading unencrypted session cookies sent over plaintext HTTP.
- **Predictable Session Token Analysis:** Collecting multiple server-generated tokens to discover sequential counters, timestamps, or weak entropy and guessing the next active user's token.
- **Session Token Theft via XSS:** Injecting untrusted JavaScript that reads `document.cookie` if the **`HttpOnly`** flag is missing, sending it outward.
- **Session Fixation:** Attacker obtains a valid pre-login Session ID, tricks the victim into authenticating *with that exact ID*, and reuses the now-authenticated ID! *Primary Fix:* **Regenerate (rotate) a brand-new Session ID immediately upon login and every privilege change.**
- **Session Replay:** Capturing a valid bearer token/cookie and re-sending it later from another device (famous in real-world infostealer markets such as **Genesis Market**—bypassing MFA entirely!).
- **Session Sidejacking:** Sniffing session cookies sent over open/unencrypted Wi-Fi after only the *login page* used HTTPS (*fixed by HTTPS everywhere + HSTS*).
- **MitB (Man-in-the-Browser):** Trojan/browser extension secretly hijacks banking transactions *inside* the browser after TLS already decrypted the page—defeating TLS itself!
- **URL / `Referer` Header Leakage:** Putting session tokens inside query strings leaks them into browser history, proxy logs, screenshots, and outgoing `Referer` headers.

##### Network-Level Hijacking Concepts
- **TCP Sequence Number Prediction & Blind Hijacking:** Attacker guesses the server's next **32-bit TCP SEQ/ACK** (Sequence / Acknowledgment) number to inject spoofed commands without necessarily seeing the server's replies (*blind hijacking*). If both sides keep talking, their sequence numbers drift apart, triggering an **ACK Storm** (endless back-and-forth acknowledgments).
- **RST Hijacking:** Injecting a forged TCP `RST` packet to abruptly kill a victim's connection (for example, resetting a BGP peering session).
- **TLS / Transport-Layer Threats:** **SSL Stripping** (downgrading `http://` redirects so the user never reaches HTTPS—stopped by **HSTS**, HTTP Strict Transport Security), **CRIME/BREACH** (compression side-channel concepts).

##### Cookie Security Flags & JWT Basics `[MEMORIZE]`
| Cookie Flag / Control | What It Prevents | Exam One-Liner |
| :--- | :--- | :--- |
| **`HttpOnly`** | Blocks client-side JavaScript (`document.cookie`) from reading the cookie | Stops **XSS cookie theft** |
| **`Secure`** | Forces browser to send the cookie **only over encrypted HTTPS** | Stops **plaintext sniffing / sidejacking** |
| **`SameSite=Strict` / `Lax`** | Restricts browsers from attaching cookies on cross-site requests | Stops **CSRF** |
| **`__Host-` Prefix** | Requires `Secure`, `Path=/`, and *no* `Domain` attribute | Stops **subdomain cookie tossing** |
| **Idle + Absolute Timeouts** | Invalidates forgotten or stolen long-lived tokens automatically | Limits hijack window |
| **JWT** (JSON Web Token) hygiene | Verify signature strictly, reject `alg: none`, check `exp` (expiration), never store secrets in base64 payload | JWT payloads are **encoded**, NOT encrypted! |

Modern enterprise defense adds **DPoP** (Demonstrating Proof-of-Possession, **RFC 9449**) and **CAE** (Continuous Access Evaluation) so stolen bearer cookies become useless on an attacker's machine.

---

#### 3A.5 Evading IDS, Firewalls, and Honeypots (Module 12)

##### Security Device Placement & Comparison `[DIFFERENTIATE]` `[UNDERSTAND]`
| Control | Full Form | Placement | Action on Threat | Main Blind Spot |
| :--- | :--- | :--- | :--- | :--- |
| **Firewall / NGFW** | Next-Generation Firewall | Network perimeter / segment boundary (Inline) | **Blocks/allows** based on IP, port, state, app identity (L3–L7) | Allowed encrypted tunnels or insider abuse |
| **IDS** (NIDS / HIDS) | Intrusion Detection System (Network / Host) | **Passive** copy via SPAN/TAP (NIDS) or endpoint agent (HIDS) | **Detects & alerts only** (cannot drop packets inline!) | Alert fatigue, false positives, blind to uninspected TLS |
| **IPS** | Intrusion Prevention System | **Inline** directly in traffic path | **Detects AND actively drops/blocks** malicious traffic | False positives can block *real* business traffic |
| **WAF** | Web Application Firewall | In front of HTTP/HTTPS apps (Reverse Proxy) | Filters L7 web attacks (XSS, SQLi, bots) | Logic flaws (IDOR, broken business rules) |
| **Honeypot** | Decoy system | Isolated **DMZ** (Demilitarized Zone) or internal trap VLAN | **Attracts, logs & slows attackers** (zero legitimate traffic!) | Never replaces patching; risk if poorly isolated |

##### IDS Detection Methods & Alert Accuracy Matrix `[MEMORIZE]`
- **Signature-Based:** Matches known patterns/hashes (*very low false positives, **misses zero-days**!*).
- **Anomaly-Based (Statistical / ML):** Learns normal baseline traffic and flags deviations (*catches novel/zero-day attacks, **higher false positives**!*).
- **Stateful Protocol Analysis:** Compares traffic against strict RFC protocol state machines (e.g., invalid HTTP verbs or out-of-order TCP handshakes).

|  | Actual Attack Present | No Attack (Normal Traffic) |
| :--- | :--- | :--- |
| **Alert Fired** | **TP** (True Positive) — *Correct catch* | **FP** (False Positive) — *False alarm / noise* |
| **No Alert Fired** | **FN** (False Negative) — ***Most dangerous! Missed attack*** | **TN** (True Negative) — *Quiet normal day* |

##### Firewall Generations & Architectures
- **Generations (old → modern):** Packet Filtering (stateless ACLs) → Circuit-Level Gateway (**SOCKS** — Socket Secure) → Application-Level Proxy Gateway → **Stateful Inspection** (tracks active TCP/UDP connection tables) → **NGFW** (adds deep packet inspection, app-ID, user-ID, TLS inspection, integrated IPS).
- **Topologies:** **Dual-Homed Host** (two NICs, no direct routing) • **Screened Host** (router + bastion host) • **Screened Subnet / DMZ** (*strongest standard perimeter*: outer firewall → public web/mail servers in DMZ → inner firewall → internal LAN!).

##### Honeypot Types
- **Low-Interaction:** Emulates basic services/banners only (*safe, easy, easy for attackers to fingerprint*).
- **Medium-Interaction:** Deeper simulated protocols without a real OS.
- **High-Interaction:** Real full OS/apps capturing rich adversary **TTPs** (Tactics, Techniques, and Procedures) (*highest insight, highest escape risk—must isolate strictly!*).
- **Production Honeypot** (internal warning/distraction) vs. **Research Honeypot** (studying new threats globally). Multiple honeypots together form a **Honeynet**. **Canarytokens** are lightweight decoy files, credentials, or DNS links that fire instant alerts if touched.

##### Conceptual Evasion Categories (Safe Educational Overview)
- **Insertion:** Sending extra decoy packets the IDS *accepts* (corrupting its stream view) while the target host *drops* them (e.g., bad TTL or bad checksum).
- **Evasion:** Splitting/manipulating traffic so the target host *accepts* it while the IDS *misses* it (e.g., **tiny/overlapping IP fragments**, **TCP session splicing**, case/encoding shifts).
- **IDS Sensor DoS / False-Positive Flooding:** Generating decoy noise storms to overwhelm SOC triage or exhaust sensor memory while a quiet real action slips through.
- **Protocol Tunneling & Encryption:** Wrapping unauthorized traffic inside allowed outbound channels (e.g., **DNS**, **ICMP**, **HTTPS**, **SSH** tunnels) or sending scans out **source port 53/80** toward permissive stateless ACLs.
- **IPv6 Dual-Stack Gaps:** Attacking an unmonitored **IPv6** (Internet Protocol version 6) interface when firewall rules only cover IPv4!
- **Detecting Honeypots:** Artificial latencies, identical static banners, unrealistic empty databases, or blocked outbound egress.
- **Blue-Team Countermeasures:** Full stateful IP fragment & TCP stream reassembly (*protocol normalization*), deep TLS inspection (where legally authorized), strict **egress allowlisting**, disabling unused IPv6, behavioral NDR, and tuned SIEM correlation rules.

---

### 3B. HIGH PRIORITY — Reconnaissance Techniques (21 Qs | 16.8% | Modules 02–04)

> **Why This Is #2:** **21 of 125 questions (16.8%)** test how ethical hackers discover assets, ports, services, and internal directory lists before ever launching an exploit. It covers **Footprinting (M02)**, **Scanning Networks (M03)**, and **Enumeration (M04)**.

#### 3B.1 Footprinting and Reconnaissance (Module 02)

##### Definition, Analogy & Passive vs. Active `[DIFFERENTIATE]`
**Footprinting** is building a detailed blueprint of a target organization (domains, IP ranges, staff emails, software versions, physical sites) before touching it aggressively. Imagine researching a house before visiting: reading public property records and Google Maps is **passive** (nobody knows you looked); walking onto the porch to try the doorbell is **active** (the security camera logs you).
- **Passive Footprinting:** Collects information from **third-party public sources** (`WHOIS`, `crt.sh` Certificate Transparency logs, search engines, Shodan, SEC filings, job boards). Sends **zero packets** to target servers!
- **Active Footprinting:** Interacts **directly** with target infrastructure (website mirroring, direct DNS lookups, email test bounces, traceroute, ICMP probes). Shows up in target logs.

##### 7-Step Footprinting Methodology
`1. Gather Organization Info` → `2. Collect Network Info (IPs/ASNs/WHOIS)` → `3. Extract DNS & Subdomain Records` → `4. Harvest Website & Metadata Clues` → `5. Collect Email Headers & Employee OSINT` → `6. Map Physical & Human Footprint` → `7. Document Target Profile & Attack Surface`.

##### Google Dorking Operators `[MEMORIZE]`
Search engines index carelessly exposed files and portals. **GHDB** (Google Hacking Database) catalogs lawful defensive auditing queries:

| Operator | What It Filters | Safe Defensive Audit Example |
| :--- | :--- | :--- |
| **`site:`** | Restricts results to one domain | `site:example.com` |
| **`filetype:` / `ext:`** | Filters specific file extensions | `site:example.com filetype:pdf` |
| **`inurl:` / `allinurl:`** | Matches text inside the **URL** (Uniform Resource Locator) | `site:example.com inurl:portal` |
| **`intitle:` / `allintitle:`** | Matches words inside the page `<title>` | `site:example.com intitle:"index of"` |
| **`intext:` / `allintext:`** | Matches words in page body text | `site:example.com intext:"confidential"` |
| **`cache:`** | Views Google's saved snapshot (no hit on target!) | `cache:example.com` |
| **`-` (minus)** | Excludes noisy terms | `site:example.com -www` |

##### Core OSINT Sources, Email Headers & Website Clues
- **WHOIS (TCP Port `43`):** Returns domain registrar, creation/expiration dates, nameservers, and abuse contacts. **RIRs** (Regional Internet Registries — `ARIN`, `RIPE NCC`, `APNIC`, `LACNIC`, `AFRINIC`) allocate IP address blocks and **ASNs** (Autonomous System Numbers). **GDPR** (General Data Protection Regulation) and WHOIS privacy hide personal owner details today.
- **Website Mirroring & Metadata:** Tools like `HTTrack`, `Wget`, and `ExifTool` / `FOCA` inspect public HTML comments, `robots.txt` (often unintentionally listing hidden admin folder names!), `sitemap.xml`, and document **EXIF** (Exchangeable Image File Format) metadata (usernames, printer models, software versions, **GPS** — Global Positioning System — coordinates).
- **Email Header Analysis:** Always read **`Received:` headers from bottom to top**! The **bottom-most** line reveals the originating mail server IP and timestamp (top lines are added last by the receiving server and are hardest for senders to forge). Also check `Authentication-Results` (`SPF`, `DKIM`, `DMARC`).
- **Shodan & Censys:** Internet-wide search engines indexing *banners and open ports* on servers, cameras, routers, and **ICS** (Industrial Control System) devices—passive from the auditor's viewpoint because Shodan already scanned them.
- **Wayback Machine (`web.archive.org`):** Retrieves deleted legacy pages and old directory structures.

##### All 10 DNS Record Types `[MEMORIZE]`
| Record | Full Name | Purpose |
| :---: | :--- | :--- |
| **`A`** | Address (IPv4) | Maps hostname → **32-bit IPv4** address |
| **`AAAA`** | Quad-A (IPv6) | Maps hostname → **128-bit IPv6** address |
| **`CNAME`** | Canonical Name | Alias pointing one hostname to another hostname |
| **`MX`** | Mail Exchanger | Identifies mail servers (lowest preference number = highest priority) |
| **`NS`** | Name Server | Authoritative DNS servers hosting the zone |
| **`PTR`** | Pointer | **Reverse lookup:** IP → hostname (`in-addr.arpa` / `ip6.arpa`) |
| **`SOA`** | Start of Authority | Primary NS, admin email, zone serial number, refresh/retry/expire timers |
| **`TXT`** | Text | Free-form metadata (`SPF`, `DMARC`, domain verification tokens) |
| **`SRV`** | Service | Host + port for services (e.g., Active Directory **Kerberos** / **LDAP**) |
| **`CAA`** | Certification Authority Authorization | Lists which **CAs** (Certificate Authorities) may issue TLS certs for the domain |

##### Network Footprinting & Defensive Countermeasures
- **Traceroute (`tracert` Windows / `traceroute` Linux):** Increments the IP **TTL** (Time To Live) header (`1, 2, 3...`). Each router decrements TTL to `0` and replies with **ICMP Type 11 (Time Exceeded)**, mapping every hop!
- **Defenses:** Disable directory indexing, remove sensitive metadata before uploading PDFs/images, keep `robots.txt` free of secrets, deploy **split-horizon DNS** (separate internal vs. external records), restrict **WHOIS** PII, run periodic self-OSINT checks, and train staff not to leak tech stacks in job ads or public code repos.

---

#### 3B.2 Scanning Networks (Module 03)

##### Definition & 3 Scanning Goals
**Network scanning** actively probes discovered IP ranges to answer three questions: **(1) Which hosts are alive? (2) Which TCP/UDP ports are open? (3) Which OS and software versions are running?**

##### Host Discovery Techniques (Before Port Scanning)
- **ARP Ping (`-PR`):** Sends Layer 2 ARP requests—fastest and **cannot be blocked** on the same local **LAN** (Local Area Network) **subnet**.
- **ICMP Echo Ping (`-PE`):** Classic Type 8 Request → Type 0 Reply (*often blocked by firewalls!*).
- **ICMP Timestamp (`-PP`) & Address Mask (`-PM`):** Alternate ICMP probes checking if Type 8 only was filtered.
- **TCP SYN Ping (`-PS`) / TCP ACK Ping (`-PA`) / UDP Ping (`-PU`):** Work even when ICMP is completely blocked.
- **Skip Discovery (`-Pn`):** Treats every target IP as *online* regardless of ping replies (crucial against Windows Firewall defaults).

##### The 6 Classic TCP Control Flags & 3-Way Handshake `[MEMORIZE]`
Every TCP header includes 6 classic 1-bit flags (mnemonic: ***U***nskilled ***A***ttackers ***P***ester ***R***eal ***S***ecurity ***F***olks):
- **`URG`** (Urgent) • **`ACK`** (Acknowledgment) • **`PSH`** (Push immediately) • **`RST`** (Reset / abort connection) • **`SYN`** (Synchronize sequence numbers) • **`FIN`** (Finish / graceful close).

Normal **3-Way Handshake:** `Client --[SYN]--> Server`, `Server --[SYN-ACK]--> Client`, `Client --[ACK]--> Server` (state: `ESTABLISHED`). Graceful close uses `FIN`/`ACK`.

##### All 6 Nmap Port States `[MEMORIZE]`
| Port State | Exact Meaning |
| :--- | :--- |
| **`open`** | An application is actively accepting TCP/UDP connections or packets |
| **`closed`** | Port is reachable (responds with `RST` on TCP or ICMP Port Unreachable on UDP), *but no app is listening* |
| **`filtered`** | A firewall/packet filter **dropped or blocked** probes—Nmap cannot determine open vs. closed |
| **`unfiltered`** | Accessible to probes (seen with **ACK scan `-sA`**), *cannot tell open vs. closed* |
| **`open\|filtered`** | No response received (seen in `FIN/NULL/XMAS/UDP` scans)—either open or silently dropped |
| **`closed\|filtered`** | Unable to distinguish closed vs. filtered (**exclusive to Idle/Zombie scan `-sI`!**) |

##### Master Nmap TCP/UDP Scan Comparison Matrix `[MEMORIZE]` `[DIFFERENTIATE]`
| Scan Type | Nmap Flag | Packets Sent | **Open** Port Reply (RFC 793) | **Closed** Port Reply | Key Exam Note |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **TCP Connect** | `-sT` | Full `SYN → SYN-ACK → ACK → RST` | `SYN-ACK` | `RST` | Uses OS `connect()` syscall; **no root needed**, **logged heavily** |
| **TCP SYN (Half-Open)** | `-sS` | `SYN` (sends `RST` before 3rd step) | `SYN-ACK` | `RST` | Default privileged scan; faster & quieter than `-sT` |
| **TCP FIN** | `-sF` | Only `FIN` | *No reply* (`open\|filtered`) | `RST` | **Windows exception:** Windows replies `RST` to *both* open & closed! |
| **TCP NULL** | `-sN` | **No flags set** (all 0s) | *No reply* (`open\|filtered`) | `RST` | Same RFC 793 rule; blocked by stateful firewalls |
| **TCP XMAS** | `-sX` | `FIN + PSH + URG` ("lit up like a tree") | *No reply* (`open\|filtered`) | `RST` | Same RFC 793 rule; easily spotted by modern IDS |
| **TCP ACK** | `-sA` | Only `ACK` | `RST` (`unfiltered`) | `RST` (`unfiltered`) | Maps **firewall rulesets** (stateless vs. stateful), *not* open ports! |
| **TCP Window** | `-sW` | Only `ACK` (inspects TCP Window size) | Non-zero window (`open`) | Zero window (`closed`) | Relies on OS-specific TCP stack quirks |
| **UDP Scan** | `-sU` | UDP packet | App reply or no reply | ICMP Type 3 Code 3 | Very slow due to ICMP rate limiting |
| **Idle (Zombie)** | `-sI` | Bounced via idle zombie host's **IPID** | Zombie IPID jumps **`+2`** | Zombie IPID jumps **`+1`** | Target sees **only the zombie's IP** (stealthiest!) |

![Master Nmap TCP/UDP Scan Comparison Matrix `[MEMORIZE]` `[DIFFERENTIATE]`](./images/concepts/master_d03_master_nmap_tcp_udp_scan_compari.png)

##### Timing Templates, OS Fingerprinting, Banner Grabbing & Scan Evasion
- **Nmap Timing Templates (`-T0` to `-T5`):** `-T0` Paranoid (5 min wait, IDS evasion) → `-T1` Sneaky → `-T2` Polite → **`-T3` Normal (default)** → **`-T4` Aggressive (fast lab standard)** → `-T5` Insane (can miss ports/drop packets).
- **Default Initial TTL Values for Passive OS Fingerprinting `[MEMORIZE]`:**
  - **Linux / Unix / macOS:** **`64`**
  - **Microsoft Windows:** **`128`**
  - **Cisco IOS / Solaris / Network Gear:** **`254` / `255`**
  - *(Note: If you receive a reply with `TTL = 119`, subtract from the nearest default → `128 - 119 = 9 hops away`, OS is likely Windows!)*
- **Banner Grabbing:** **Active** connects to read the service greeting (`HTTP Server:`, `SSH-2.0-...`). **Passive** reads captured PCAP (Packet Capture) headers without touching the host.
- **Scan Evasion Concepts (Firewall/IDS):** Fragmentation (`-f`, `--mtu`), Decoys (`-D`), Spoofed source port (`--source-port 53`), timing slowdown (`-T0`/`-T1`). **Defense:** Ingress/egress ACLs (Access Control Lists), IDS/IPS scan thresholds, stateful reassembly, closing unused ports, and **port knocking / Zero Trust** access.

---

#### 3B.3 Enumeration (Module 04)

##### Scanning vs. Enumeration `[DIFFERENTIATE]`
**Scanning** tells you *"Door 445 is open."* **Enumeration** opens a direct conversation through that open door to pull **usernames, shared folders, group memberships, routing tables, SNMP device trees, and machine lists**.

##### Master Enumeration Protocols & Hardening Table `[MEMORIZE]`
| Protocol | Port(s) | What Attackers Enumerate | Common Tools | Primary Hardening Fix |
| :--- | :---: | :--- | :--- | :--- |
| **NetBIOS** (Network Basic I/O System) | `UDP 137/138`, `TCP 139` | Computer names, workgroups, logged-in users (`<00>`, `<20>`, `<1C>` suffixes) | `nbtstat`, `nbtscan`, `nmblookup` | Disable NetBIOS over TCP/IP where unused; block `137–139` at perimeter |
| **SMB** (Server Message Block) / **MSRPC** | `TCP 445` (`135` RPC) | Shares (`IPC$`), null sessions, users via **RID** (Relative Identifier) cycling | `enum4linux-ng`, `smbclient`, `rpcclient` | Disable **SMBv1**, restrict anonymous/null sessions (`RestrictAnonymous`), require **SMB signing** |
| **SNMP** | `UDP 161` (query), `162` (trap) | Full **MIB** (Management Information Base) / **OID** (Object Identifier) tree: interfaces, RAM, running apps, ARP tables | `snmpwalk`, `onesixtyone`, `snmp-check` | Eliminate `public`/`private` v1/v2c; upgrade to **SNMPv3 `authPriv`** (SHA + AES) |
| **LDAP** (Lightweight Directory Access Protocol) | `TCP 389`, `636` (LDAPS), `3268/3269` (GC) | Active Directory **OUs** (Organizational Units), users, groups, **SPNs** (Service Principal Names) | `ldapsearch`, AD Explorer | Enforce **LDAPS** + LDAP signing/channel binding; disable anonymous binds |
| **NTP** (Network Time Protocol) | `UDP 123` | Synchronized peers, server OS, up to 600 recent clients (`monlist` DDoS risk) | `ntpq`, `ntpdc` | Disable `monlist` (`disable monitor`), restrict queries to internal clients |
| **NFS** (Network File System) | `TCP/UDP 2049` (`111` portmap) | Exported Linux shared directories and wildcard mount permissions | `showmount -e`, `rpcinfo -p` | Restrict exports by IP, enable `root_squash`, isolate NFS VLAN |
| **SMTP** (Simple Mail Transfer Protocol) | `TCP 25`, `465`, `587` | Valid email usernames via **`VRFY`**, **`EXPN`**, and **`RCPT TO`** responses | `smtp-user-enum`, `swaks` | Disable `VRFY`/`EXPN`, return uniform error responses, enable rate limiting |
| **DNS** | `TCP 53` (`AXFR`), `UDP 53` | Full zone dumps via **AXFR** (Full Zone Transfer), `SRV` records, cache snooping (`RD=0`) | `dig`, `dnsrecon`, `fierce` | Restrict `allow-transfer` strictly to authorized secondaries + **TSIG** (Transaction Signature) |
| **IPsec / IKE** | `UDP 500 / 4500` | **VPN** (Virtual Private Network) encryption policies & Aggressive Mode PSK hash risk | `ike-scan` | Disable **IKEv1 Aggressive Mode**; use **IKEv2** with certificate authentication |
| **VoIP / SIP** | `UDP/TCP 5060`, `5061` (SIPS) | PBX extensions and endpoints | `svmap` | Enforce **SIPS/SRTP**, strong SIP passwords, isolate voice VLAN |

---

### 3C. HIGH PRIORITY — System Hacking Phases and Attack Techniques (19 Qs | 15.2% | Modules 05–07)

> **Why This Is #3:** **19 of 125 questions (15.2%)** cover assessing vulnerabilities (**M05**), compromising/escalating/maintaining host access (**M06**), and analyzing hostile software (**M07**).

#### 3C.1 Vulnerability Analysis (Module 05)

##### Vulnerability Assessment vs. Penetration Test `[DIFFERENTIATE]`
- **Vulnerability Assessment (VA):** *Broadly identifies, classifies, and prioritizes* known flaws across many assets—usually **without exploiting** them. (*"Here is a list of 47 unlocked windows ranked by risk."*)
- **Penetration Test (PT):** *Actively exploits* validated flaws safely under written scope to prove real business impact and attack paths. (*"I climbed through window #12 and reached the safe room."*)

##### 4-Phase Assessment Lifecycle & Scan Types
`1. Pre-Assessment (Scope, Asset Inventory, Baseline)` → `2. Assessment (Automated Scanning + Manual Validation)` → `3. Post-Assessment (Risk Ranking, Reporting, SLA Assignment)` → `4. Remediation & Verification (Patch, Compensating Controls, Rescan)`.
- **Credentialed (Authenticated) vs. Unauthenticated Scan `[DIFFERENTIATE]`:**
  - *Unauthenticated:* Sees only open ports/banners from outside → **misses internal software flaws (more False Negatives!)**.
  - *Credentialed:* Logs in with a dedicated read-only account to inspect exact patch levels, installed libraries, and registry settings → **much more accurate and fewer False Negatives**.
- **Active vs. Passive Scanning:** Active sends probe packets (risking fragile legacy OT/ICS hosts); Passive observes mirrored network traffic safely without touching targets.
- **Agent-Based vs. Agentless:** Agents continuously scan roaming laptops even offline; Agentless scans from a central server over the network.

##### Key Vulnerability Standards & Scoring `[MEMORIZE]`
- **CVE** (Common Vulnerabilities and Exposures): Unique public **ID** for one flaw (e.g., `CVE-2021-44228`).
- **CWE** (Common Weakness Enumeration): **Category/class** of coding flaw (e.g., `CWE-89` = SQL Injection, `CWE-79` = XSS).
- **CPE** (Common Platform Enumeration): Standardized machine name for software/hardware products.
- **NVD** (National Vulnerability Database): US government repository enriching CVEs with **CVSS** scores and CPEs.
- **CISA KEV** (Cybersecurity and Infrastructure Security Agency — Known Exploited Vulnerabilities): Catalog of flaws *actively exploited in the wild*.
- **EPSS** (Exploit Prediction Scoring System): Probability (`0%–100%`) a CVE will be exploited in the next 30 days.
- **CVSS** (Common Vulnerability Scoring System, **v3.1 / v4.0** — range `0.0` to `10.0`):
  - **Base Metrics:** Intrinsic technical traits (**unchanging** over time/org — e.g., Attack Vector, Attack Complexity, CIA Impact).
  - **Temporal (v3.1) / Threat (v4.0) Metrics:** Changes **over time** (exploit maturity, patch availability).
  - **Environmental Metrics:** Specific to **your organization** (asset criticality, local compensating controls).
  - **Supplemental Metrics (new in v4.0):** Extra context like Automatable, Safety, Recovery (*does not alter numeric score*).
  - **Severity Bands:** `0.0` None • `0.1–3.9` Low • `4.0–6.9` Medium • `7.0–8.9` High • **`9.0–10.0` Critical**.
- *Best Practice Triage Formula:* Prioritize **`CVSS + EPSS + CISA KEV + Asset Criticality`**—do *not* rely on raw CVSS score alone!
- **Top Scanners:** `Nessus` (Tenable), `OpenVAS / Greenbone` (open-source), `Qualys VMDR` (cloud), `Rapid7 InsightVM / Nexpose`, `Nikto` (web server), `Lynis` (Linux auditing), `Trivy` (containers/IaC).

---

#### 3C.2 System Hacking (Module 06)

##### CEH 4-Stage System Hacking Methodology `[MEMORIZE]`
`1. Gaining Access` (cracking passwords, exploiting flaws) → `2. Escalating Privileges` (standard user → admin/root/SYSTEM) → `3. Maintaining Access` (persistence, pivoting) → `4. Clearing Logs / Covering Tracks` (why defenders forward logs immediately to an external **SIEM** — Security Information and Event Management!).

##### Password Cracking Taxonomy & Storage
- **Password Attack Types:**
  - *Passive Online:* Sniffing cleartext logins, MitM.
  - *Active Online:* Guessing against live login APIs, **Password Spraying** (*one common password tried across 1,000 usernames to avoid lockout!*), **Credential Stuffing** (*replaying breached email:password pairs from other leaks*).
  - *Offline:* Extracting password **hashes** and cracking locally at billions of guesses/sec on **GPUs** (Graphics Processing Units): **Dictionary**, **Brute-Force**, **Hybrid** (`word + 2026!`), **Rule-Based**, **Mask** (`?u?l?l?l?d?d`), and **Rainbow Tables** (*precomputed hash chains trading **disk space for compute time*** — completely **defeated by unique per-user random cryptographic salts**!).
  - *Non-Electronic:* Shoulder surfing, dumpster diving, social engineering.
- **Credential Storage `[MEMORIZE]`:**
  - **Windows:** **SAM** (Security Account Manager) stores local **NTLM** (NT LAN Manager) hashes; **LSASS** (Local Security Authority Subsystem Service) caches active credentials/tickets in RAM; **`NTDS.dit`** stores domain hashes on **Domain Controllers**. (*Legacy **LM** — LAN Manager — split passwords into 7-character chunks, uppercased them, and is critically broken!*)
  - **Linux:** `/etc/passwd` (world-readable account metadata, `x` placeholder) vs. **`/etc/shadow`** (root-only salted password hashes!).
- **Active Directory / Kerberos Attack Concepts:**
  - **Kerberos** (RFC 4120, port `88`) issues **TGT** (Ticket Granting Ticket) and **TGS** (Ticket Granting Service) tickets.
  - **Kerberoasting (`T1558.003`):** Any authenticated domain user can request a TGS for an account with an **SPN** and crack the ticket offline (*fix: **gMSA** — Group Managed Service Accounts + AES-256!*).
  - **AS-REP Roasting (`T1558.004`):** Targets accounts where *Kerberos Pre-Authentication is disabled* (*fix: never disable pre-auth!*).
  - **LLMNR / NBT-NS Poisoning:** Spoofing local fallback name broadcasts to steal **NetNTLMv2** challenge hashes (*fix: disable LLMNR/NBT-NS via GPO — Group Policy Object!*).
  - **Pass-the-Hash (PtH):** Reusing a stolen NTLM hash directly without cracking its plaintext (*fix: **Credential Guard**, **LAPS** — Local Administrator Password Solution, tiered admin model*).

##### Buffer Overflow & Memory Safety `[UNDERSTAND]`
A **buffer overflow** occurs when a program copies *more data into a fixed-size memory buffer* (typically on the **stack**) than it can hold, overwriting adjacent data—including the function's **saved return address (`EIP` / `RIP`)**—redirecting execution flow.
- **Modern Defenses `[MEMORIZE]`:**
  - **Stack Canaries:** Secret guard value checked before a function returns; mismatch aborts safely.
  - **DEP / NX (Data Execution Prevention / No-eXecute bit):** Marks stack/heap memory **non-executable**.
  - **ASLR (Address Space Layout Randomization):** Randomizes base memory addresses at each boot/run so attackers cannot hardcode jump targets.
  - **Memory-Safe Languages:** Rust, Go, Java, C# eliminate whole classes of buffer bugs.

##### Privilege Escalation, Persistence, Steganography & Log Defense
- **Vertical vs. Horizontal Escalation `[DIFFERENTIATE]`:** *Horizontal* = User A accessing User B's peer account/data. *Vertical* = Standard user becoming `Administrator` / `SYSTEM` / `root`.
- **Common Misconfigurations:** Windows unquoted service paths, weak service binary permissions, abused token privileges; Linux overly permissive **SUID** (Set User ID) binaries, sloppy `sudo` entries, writable cron jobs, outdated kernel flaws.
- **Persistence Concepts:** Scheduled tasks, system services, Registry `Run` keys, SSH `authorized_keys`, **WMI** (Windows Management Instrumentation) event subscriptions, and **Rootkits** (Ring 3 user-mode vs. Ring 0 kernel-mode hiding via **DKOM** — Direct Kernel Object Manipulation).
- **Steganography:** Hiding secret messages *inside* ordinary carrier files (for example, modifying the **LSB** — Least Significant Bit — of image pixels) so **observers don't even know a message exists** (*vs. Cryptography, which scrambles messages visibly!*).
- **Log Defense (Why Covering Tracks Fails):** Key Windows Event IDs to monitor centrally on **WORM** (Write-Once-Read-Many) SIEM storage: **`4624`** (logon success), **`4625`** (logon failure), **`4672`** (special/admin privileges assigned), **`1102`** (**Security audit log cleared!** — instant high-severity alert!), **`4698`** (scheduled task created), **`7045`** (new service installed).

---

#### 3C.3 Malware Threats (Module 07)

##### Complete Malware Taxonomy `[MEMORIZE]` `[DIFFERENTIATE]`
| Malware Type | Core Defining Behavior |
| :--- | :--- |
| **Virus** | Attaches to a **host file**; requires **execution/user action** to spread |
| **Worm** | **Self-propagates autonomously** across networks *without* needing a host file or human click |
| **Trojan** | **Disguises** itself as legitimate/useful software to trick the user into running it (does *not* self-replicate) |
| **RAT** (Remote Access Trojan) | Gives attacker hidden interactive control (screen, shell, webcam, files) |
| **Ransomware** | Encrypts files (often hybrid **AES + RSA**) and demands ransom; modern groups use **double/triple extortion** (steal + leak + DDoS) |
| **Rootkit** | Hides malware, processes, files, and ports by hooking **Ring 3** APIs or **Ring 0** kernel structures |
| **Bootkit** | Infects **MBR / UEFI** (Master Boot Record / Unified Extensible Firmware Interface) to load *before* the OS |
| **Logic Bomb** | Dormant code triggered by a **specific condition** (date, deleted employee account, threshold) |
| **Spyware / Keylogger** | Silently monitors browsing, screen activity, or keystrokes (hardware or software) |
| **Infostealer** | Rapidly harvests browser passwords, **session cookies**, crypto wallets, and **DPAPI** (Data Protection API) secrets |
| **Cryptojacker** | Hijacks CPU/GPU cycles silently to mine cryptocurrency |
| **Botnet Agent** | Joins infected host to a C2 network for DDoS, spam, or proxy abuse |
| **Fileless Malware** | Lives **in RAM only**, abusing legitimate built-in **LOLBins** (Living-off-the-Land Binaries) to evade disk-hash antivirus |

- **Virus Mutation Types:** **Polymorphic** (encrypts body with a *new key/decryptor stub* each infection — same underlying logic) vs. **Metamorphic** (actually *rewrites its own assembly code structure* every generation!). **Cavity** hides in unused file gaps; **Multipartite** infects *both* boot sector and executables; **Stealth** lies to OS/AV about file size.
- **Dropper vs. Downloader:** **Dropper** carries the hidden payload *embedded inside itself* (works offline). **Downloader** is a tiny stub that *fetches the main payload from the Internet* after launching.
- **Packers, Crypters & Shannon Entropy:** Legitimate packing shrinks binaries; malware uses crypters/packers to hide strings and raise **file entropy** (approaching `8.0` bits/byte signals strong encryption/compression!).

##### Static vs. Dynamic Malware Analysis `[DIFFERENTIATE]`
| Approach | Executes Malware? | Key Activities & Safe Tools | Main Strength / Blind Spot |
| :--- | :---: | :--- | :--- |
| **Static Analysis** | **NO** | File hashes (**SHA-256**, **ssdeep** fuzzy hash, **imphash**), readable strings, **PE** (Portable Executable) headers/sections/imports, entropy, disassembly (`PEstudio`, `Ghidra`, `BinText`, **YARA** rules) | Safe & fast / **Blind to packed or obfuscated code** |
| **Dynamic Analysis** | **YES** (isolated sandbox!) | Monitors processes, registry, files, APIs & fake network replies (`Cuckoo`, `ProcMon`, `RegShot`, `Wireshark`, `INetSim`) | Reveals real behavior / **Malware may detect VM and sleep/exit** |
| **Hybrid Analysis** | Both | Combines static triage + sandbox execution + memory dump forensics | Strongest accuracy |

- **Ransomware Resilience Rule — `3-2-1-1-0` Backups `[MEMORIZE]`:** **3** copies • **2** different media types • **1** offsite • **1** **immutable/air-gapped offline** copy • **0** errors verified by regular restore tests!

---

### 3D. HIGH PRIORITY — Web Application Hacking (18 Qs | 14.4% | Modules 13–15)

> **Why This Is #4:** **18 of 125 questions (14.4%)** cover **Web Servers (M13)**, **Web Applications & OWASP Top 10 (M14)**, and **SQL Injection (M15)**. *(Every SQLi explanation here is strictly conceptual and defensive—zero unsafe payloads!)*

#### 3D.1 Hacking Web Servers (Module 13)

##### Web Server vs. Web Application Flaw `[DIFFERENTIATE]`
- **Web Server Security (M13):** Attacks the *hosting software & OS configuration* (**Apache**, **Nginx**, **Microsoft IIS** — Internet Information Services): unpatched CVEs, default sample pages, enabled directory listing, exposed `.git/` or `.bak` backup files, unnecessary **WebDAV** (Web Distributed Authoring and Versioning), verbose `Server:` banners.
- **Web Application Security (M14/M15):** Attacks *custom code logic* written by developers (`XSS`, `CSRF`, `IDOR`, `SSRF`, `SQLi`).

##### Key HTTP Status Codes & Concepts `[MEMORIZE]`
- **`1xx`** Informational • **`2xx`** Success (`200 OK`, `204 No Content`) • **`3xx`** Redirect (`301 Permanent`, `302 Found`) • **`4xx`** Client Error (`400 Bad Request`, **`401 Unauthorized` [unauthenticated!]**, **`403 Forbidden` [authenticated, denied!]**, `404 Not Found`, `429 Too Many Requests`) • **`5xx`** Server Error (`500 Internal Server Error`, `502 Bad Gateway`, `503 Unavailable`).
- **HTTP Request Smuggling (`CL.TE` / `TE.CL`):** Occurs when a front-end reverse proxy and back-end server **disagree** on where one HTTP request ends—one trusts **`Content-Length` (CL)**, the other trusts **`Transfer-Encoding: chunked` (TE)**—allowing hidden request prefixes to poison caches or hijack other users' requests. *Fix:* Use end-to-end **HTTP/2** and reject ambiguous dual headers.
- **Hardening:** Run web workers as **least-privilege** accounts inside isolated containers, strip `Server` / `X-Powered-By` headers, disable unused HTTP methods (`TRACE`, `PUT`, `DELETE`), enforce TLS 1.3, automate **CIS (Center for Internet Security)** benchmarks, and monitor access/error logs centrally.

---

#### 3D.2 Hacking Web Applications & OWASP Top 10 (Module 14)

##### OWASP (Open Worldwide Application Security Project) Top 10 (2021) `[MEMORIZE]`
| Code | Category | Plain-English Summary & Core Fix |
| :---: | :--- | :--- |
| **A01** | **Broken Access Control** | Users access other users' data/admin actions (e.g., **IDOR** — Insecure Direct Object Reference: changing `?invoice=101` → `102`). *Fix:* Strict server-side **RBAC** / **ABAC** authorization, deny by default. |
| **A02** | **Cryptographic Failures** | Plaintext sensitive data, weak ciphers, missing TLS. *Fix:* TLS 1.3, **AES-256-GCM**, **Argon2id**. |
| **A03** | **Injection** | Untrusted input parsed as SQL, OS, **NoSQL**, or **LDAP** commands. *Fix:* **Parameterized queries** / safe APIs. |
| **A04** | **Insecure Design** | Missing security controls in the *architecture* before coding. *Fix:* Threat modeling & secure design. |
| **A05** | **Security Misconfiguration** | Default passwords, cloud misconfigs, debug stack traces left on. *Fix:* Automated hardening baselines. |
| **A06** | **Vulnerable & Outdated Components** | Old unpatched libraries/frameworks. *Fix:* **SBOM** (Software Bill of Materials) + dependency scans. |
| **A07** | **Identification & Auth Failures** | Weak passwords, credential stuffing, session fixation. *Fix:* MFA, rotation, rate limits. |
| **A08** | **Software & Data Integrity Failures** | Unsigned updates, untrusted CI/CD, insecure deserialization. *Fix:* Digital signatures & integrity checks. |
| **A09** | **Security Logging & Monitoring Failures** | Attacks go unseen because logs are missing/unmonitored. *Fix:* Centralized SIEM + alerting. |
| **A10** | **SSRF** (Server-Side Request Forgery) | Tricking the backend server into calling *internal* IPs/cloud metadata. *Fix:* Outbound allowlists + **IMDSv2**. |

*(API Bonus — **OWASP API Security Top 10**: know **BOLA** — Broken Object Level Authorization, the API twin of IDOR!)*

##### XSS vs. CSRF vs. SSRF — The Big Three Exam Trio `[DIFFERENTIATE]`
| Vulnerability | Who Gets Tricked? | What Happens? | Primary Fix |
| :--- | :--- | :--- | :--- |
| **XSS** (Cross-Site Scripting) | **Victim's browser** runs attacker JavaScript | Steals session cookies (if no `HttpOnly`), alters page, captures input. **3 Types:** **Stored** (saved in DB, hits *every* visitor), **Reflected** (bounced via URL/search, hits clicked link), **DOM-based** (happens *entirely inside client-side JS*!) | **Context-aware output encoding** + strict **CSP** (Content Security Policy) + `HttpOnly` |
| **CSRF** (Cross-Site Request Forgery) | **Victim's browser** sends an unintended *authenticated* request | Attacker's evil page auto-submits a form (*"Transfer money"*); browser attaches cookies automatically! | Unpredictable **anti-CSRF synchronizer token** + **`SameSite=Lax/Strict`** cookies |
| **SSRF** (Server-Side Request Forgery) | **Backend web server** makes an internal network request | Server fetches private LAN services or **cloud metadata (`169.254.169.254`)** leaking IAM credentials | Strict **outbound URL allowlist**, block private/link-local CIDRs, **AWS IMDSv2** (requires custom `PUT` token header!) |

##### File Inclusion, Uploads & Security HTTP Headers
- **Directory Traversal:** Manipulating file-path parameters (conceptually using parent-directory segments) to read unintended files outside the web root (*fix: canonicalize path + allowlist + chroot*).
- **LFI** (Local File Inclusion — includes a *local* file on the server) vs. **RFI** (Remote File Inclusion — fetches and executes an *external* URL; disable `allow_url_include`!).
- **6 Essential HTTP Security Headers `[MEMORIZE]`:** `Content-Security-Policy` (**CSP** — blocks unauthorized script origins), `Strict-Transport-Security` (**HSTS** — HTTPS only), `X-Frame-Options: DENY` / CSP `frame-ancestors` (stops **Clickjacking**), `X-Content-Type-Options: nosniff` (stops MIME sniffing), `Referrer-Policy`, `Permissions-Policy`.

##### Burp Suite Intruder — 4 Attack Types `[MEMORIZE]`
| Attack Type | Payload Positions | Payload Sets | How Combinations Run | Classic Use |
| :--- | :---: | :---: | :--- | :--- |
| **Sniper** | 1+ | **1** | Tests **one slot at a time** (leaving others original) | Fuzzing parameters individually |
| **Battering Ram** | 1+ | **1** | Places the **same** payload into *every* slot simultaneously | Checking identical token/name reuse |
| **Pitchfork** | 2+ | **Multiple** | Pairs payloads **row-by-row** (1-1, 2-2, 3-3) | Credential stuffing (`user:pass` pairs) |
| **Cluster Bomb** | 2+ | **Multiple** | Tests **every combination** (Cartesian product `N × M`) | Spraying a list of users × list of passwords |

##### Application Security Testing Acronyms `[DIFFERENTIATE]`
- **SAST** (Static AST — white-box source-code scan before running) • **DAST** (Dynamic AST — black-box live running-app scan) • **IAST** (Interactive AST — instrumented inside running app during tests) • **RASP** (Runtime Application Self-Protection — blocks attacks from inside the app in production).

---

#### 3D.3 SQL Injection (Module 15 — Conceptual & Defensive)

##### Why SQL Injection Happens (Simple Analogy)
Imagine filling out a paper bank form where the clerk reads **your handwriting as instructions** instead of just filling in the "Name" box. **SQLi (Structured Query Language Injection)** happens whenever an application **glues untrusted user input directly into a database command string** so the database's **AST** (Abstract Syntax Tree) parser treats user data as executable SQL structure.

##### Complete SQLi Classification Taxonomy `[MEMORIZE]` `[DIFFERENTIATE]`
| Category | Sub-Type | How Information Comes Back | Key Identification Clue |
| :--- | :--- | :--- | :--- |
| **In-Band** *(same channel)* | **Error-Based** | Verbose database error messages reveal version/schema hints | Stack traces or SQL syntax errors printed on screen |
| **In-Band** *(same channel)* | **UNION-Based** | Combines an extra read query with the app's normal query output | Matching column counts and data types rendered directly in the page |
| **Inferential / Blind** *(no direct output)* | **Boolean-Based** | App answers *only* **True vs. False** (subtle content difference) | Page says *"Found"* vs. *"Not found"* depending on `<logic condition>` |
| **Inferential / Blind** | **Time-Based** | App returns identical pages, so tester infers True/False from **delay** | Response takes `~5s` when `<conditional delay>` is true vs. `0.2s` normal |
| **Out-of-Band (OOB)** | **DNS / HTTP Callback** | Database triggers an external DNS lookup or HTTP call to a server | Used when responses are async and slow; stopped by **egress blocking**! |
| **Second-Order** | **Stored SQLi** | Input is *saved safely* first, then concatenated **unsafely later** (e.g., admin report job) | Payload triggers in a *different* workflow/page than where it was submitted |

*(**NoSQL Injection Note:** Document databases like **MongoDB** are immune to classic SQL strings, **yet still vulnerable** if apps accept raw JSON query operators directly from user requests!)*

##### The Single #1 Exam Fix for SQL Injection `[MEMORIZE]`
- **Prepared Statements / Parameterized Queries (Bound Parameters):** Separate **code (query template)** from **data (user values)** at the database driver protocol level. Because the database compiles the SQL structure *before* receiving the parameter value, user input **can never alter query logic**!
- **Supporting Defense-in-Depth Layers:** Safe **ORM** (Object-Relational Mapping) APIs, strict **allowlist validation** for structural identifiers (`ORDER BY` column names or sort direction `ASC`/`DESC` cannot use bound parameters!), **least-privilege DB accounts** (never connect as `sa` / `root`!), suppress verbose DB errors, **WAF**, **DAM** (Database Activity Monitoring), and block database server outbound internet egress.
- *Misconception:* **Blacklisting keywords or stripping single quotes with regex** is **NOT** a safe fix—encoding variations, comments, and numeric contexts easily bypass blocklists!

---

### 3E. MEDIUM PRIORITY — Mobile Platform, IoT, and OT Hacking (12 Qs | 9.6% | Modules 17–18)

> **Why This Is Medium Priority:** Nearly **1 in 10 questions (`12 of 125`)** covers **Mobile Platforms (M17)** and **IoT/OT/SCADA (M18)**—with very high exam return-on-investment because the core definitions are crisp and memorable.

#### 3E.1 Hacking Mobile Platforms (Module 17)

##### Android vs. iOS Security Architecture `[DIFFERENTIATE]`
| Feature | **Android** (Linux Kernel + **ART**) | **iOS** (XNU/Darwin Kernel) |
| :--- | :--- | :--- |
| **App Isolation** | Unique Linux **UID** (User ID) sandbox per app | Strict kernel sandboxing + mandatory code signing |
| **Package Format** | **`.apk`** / `.aab` (`AndroidManifest.xml`, `classes.dex`, `lib/`, `res/`) | **`.ipa`** (Mach-O binary, `Info.plist`, assets) |
| **Secure Hardware Key Storage** | **Android Keystore** / StrongBox (**TEE** — Trusted Execution Environment) | **Secure Enclave Processor (SEP)** + **Keychain** |
| **Privilege Removal** | **Rooting** (e.g., Magisk) | **Jailbreaking** (breaks sandbox & signing) |
| **App Distribution** | Google Play + sideloading possible | App Store (tighter signing / EU third-party rules) |

##### OWASP Mobile Top 10 (2024) Highlights `[MEMORIZE]`
- **M1:** Improper Credential Usage (hardcoded API keys inside APK/IPA — *never store secrets in client apps!*)
- **M2:** Inadequate Supply Chain Security • **M3:** Insecure Authentication/Authorization • **M4:** Insufficient Input/Output Validation
- **M5:** Insecure Communication (missing TLS or disabled certificate validation / missing **certificate pinning**)
- **M6:** Inadequate Privacy Controls • **M7:** Insufficient Binary Protections • **M8:** Security Misconfiguration (debuggable flags, exported Android components/Intents/Content Providers!)
- **M9:** Insecure Data Storage (plaintext `SharedPreferences`, unencrypted SQLite, logs, cache) • **M10:** Insufficient Cryptography.

##### Auditing Tools & Enterprise Defense
- **Static & Dynamic Tools (Conceptual):** **`JADX-GUI`** / `apktool` (decompile APK/DEX to readable Java/Smali), **`MobSF`** (Mobile Security Framework — automated static/dynamic analyzer), **`ADB`** (Android Debug Bridge — shell/logcat/package inspection), **`Frida` / `Objection`** (runtime hooking to test TLS pinning & tamper checks), **`Burp Suite`** (intercept mobile API traffic in authorized labs).
- **Enterprise Controls:** **MDM** (Mobile Device Management) / **UEM** (Unified Endpoint Management) / **MAM** (Mobile Application Management) for **BYOD** (Bring Your Own Device) containerization, compliance checks, selective corporate remote wipe, **Play Integrity API / Apple App Attest**, certificate pinning, and OS-level root/jailbreak detection.

---

#### 3E.2 IoT and OT Hacking (Module 18)

##### Critical Mind-Shift: IT vs. OT `[MEMORIZE]` `[DIFFERENTIATE]`
- **IT (Information Technology):** Priority order = **C → I → A** (Confidentiality first — data breaches hurt most). Short patch cycles, active scanning normal.
- **OT (Operational Technology) / ICS (Industrial Control Systems):** Priority order = **A & Safety → I → C** (*Availability and human physical safety come first!*). Legacy **PLCs** (Programmable Logic Controllers) can run for 15–25 years and **crash under active Nmap scans**! Always use **passive monitoring** and planned maintenance windows.

##### IoT Architecture, Protocols & Hardware Interfaces `[MEMORIZE]`
- **IoT Layers:** Perception/Edge (sensors/actuators) → Network/Gateway → Middleware/Cloud → Application.
- **OWASP IoT Top 10 Top Threats:** Weak/guessable/hardcoded passwords (`I1`), insecure network services (`I2`), insecure ecosystem interfaces (`I3`), lack of secure update mechanism (`I4`), unpatched components (`I5`).
- **Key IoT Wireless & Messaging Protocols:**
  - **`MQTT`** (Message Queuing Telemetry Transport): Lightweight pub/sub IoT messaging — **`TCP 1883` (plaintext!)**, **`TCP 8883` (TLS encrypted)**.
  - **`CoAP`** (Constrained Application Protocol): REST-like UDP protocol — **`UDP 5683`**, **`5684` (DTLS)**.
  - **`AMQP`** (`5672` / `5671` TLS) • **`Zigbee` / `Z-Wave` / `BLE`** (Bluetooth Low Energy) • **`LoRaWAN`** (long-range low-power).
- **Hardware Debugging Interfaces:** **`UART`** (serial console), **`JTAG`** (Joint Test Action Group — chip-level debugging/firmware dump), **`SWD`** (Serial Wire Debug), **`SPI` / `I2C`** flash chips. Tool **`Binwalk`** unpacks embedded firmware images for security audits; **SDR** (Software-Defined Radio) analyzes RF signals.

##### The Purdue Model for OT/ICS Segmentation & Key Protocols

![The Purdue Model for OT/ICS Segmentation & Key Protocols](./images/concepts/master_d04_the_purdue_model_for_ot_ics_segm.png)

- **Key OT Protocols `[MEMORIZE]`:** **`Modbus TCP`** (`TCP 502` — *no native auth/encryption!*), **`DNP3`** (`TCP 20000` — power/water utilities), **`S7comm`** (`TCP 102` — Siemens PLCs), **`BACnet`** (`UDP 47808` — building HVAC automation), **`OPC UA`** (`TCP 4840` — modern encrypted industrial standard), **`EtherNet/IP`** (`44818 / 2222`).
- **Historic OT Lessons:** **Stuxnet** (air-gapped USB worm targeting Siemens S7 PLC centrifuge frequencies), **Ukraine Power Grid** (remote HMI takeover causing blackouts), **TRITON/TRISIS** (targeting **SIS** — Safety Instrumented Systems!).
- **Top OT Defenses:** **Purdue segmentation + Level 3.5 IDMZ**, **unidirectional data diodes** (hardware-enforced one-way flow!), passive OT IDS (`Zeek ICS`, `Claroty`, `Nozomi`, `Dragos`), signed **Secure Boot** firmware, removing default creds & unused debug headers.

---

### 3F. COMPACT PRIORITY — InfoSec Overview, Wireless, Cloud, and Cryptography (25 Qs | 20.0% | Modules 01, 16, 19, 20)

> **Smart Strategy:** Individually small (`6–7 Qs` each), **together worth 25 questions (20%)!** Learn the crisp core facts below to score close to 100% here—just like the 122/125 transcript!

#### 3F.1 InfoSec and Ethical Hacking Overview (7 Qs | 5.6% | Module 01)
- **CIA Triad + Non-Repudiation + AAA `[MEMORIZE]`:**
  - **Confidentiality** (secrets stay private — encryption/ACLs) • **Integrity** (no unauthorized alteration — hashing/signatures) • **Availability** (accessible when needed — redundancy/DDoS protection) • **Non-Repudiation** (cannot falsely deny an action — digital signatures + logs) • **Authenticity** (verified genuine source).
  - **AAA:** **Authentication** (*who are you?* — password/MFA) → **Authorization** (*what may you touch?* — RBAC permissions) → **Accounting** (*what did you do?* — audit logs).
- **Risk Formula `[MEMORIZE]`:** `Risk = Threat × Vulnerability × Impact` (or `Likelihood × Impact`).
  - **Quantitative Risk Formulas:** **SLE** (Single Loss Expectancy) `= AV (Asset Value) × EF (Exposure Factor)`. **ALE** (Annualized Loss Expectancy) `= SLE × ARO (Annualized Rate of Occurrence)`.
  - **4 Risk Treatments:** **Mitigate/Reduce** (add controls) • **Transfer/Share** (cyber insurance) • **Avoid** (stop the risky activity) • **Accept** (acknowledge residual risk formally).
- **Testing & Team Taxonomy `[DIFFERENTIATE]`:**
  - **White-Hat** (authorized defender/tester) • **Black-Hat** (malicious criminal) • **Gray-Hat** (unauthorized, non-malicious—*still illegal!*) • **Suicide/Script Kiddie/Hacktivist/State-Sponsored APT**.
  - **Red Team** (offensive emulation) • **Blue Team** (defense/SOC) • **Purple Team** (collaborative feedback loop combining Red + Blue!).
  - **Black-Box** (zero prior info) • **Gray-Box** (partial info/credentials) • **White-Box** (full code/architecture diagrams).
- **Legal & Compliance Pillars:** **Written Authorization / RoE** (Rules of Engagement) & **SOW** (Statement of Work) *must precede any scan!* Laws: **CFAA** (US Computer Fraud and Abuse Act), **GDPR** (EU privacy), **HIPAA** (US healthcare), **PCI-DSS** (Payment Card Industry Data Security Standard), **ISO/IEC 27001**, **IT Act** (India, Sec 43/66).
- **Attack & Defense Frameworks:** **Lockheed Martin Cyber Kill Chain** (7 stages: *Recon → Weaponization → Delivery → Exploitation → Installation → C2 → Actions on Objectives*), **Unified Kill Chain** (adds post-exploitation/pivoting), **Diamond Model** (*Adversary ↔ Capability ↔ Infrastructure ↔ Victim*), **NIST CSF 2.0** (*Govern, Identify, Protect, Detect, Respond, Recover*), **Defense-in-Depth** (overlapping concentric layers + **Zero Trust** *"never trust, always verify"*).
- **CTI (Cyber Threat Intelligence):** **Strategic** (executives/trends) • **Operational** (campaigns/TTPs) • **Tactical** (defenders/detection rules) • **Technical** (**IoCs** — Indicators of Compromise: IPs/hashes/domains). Formats/platforms: **STIX** (language), **TAXII** (transport), **MISP** (sharing platform).

#### 3F.2 Wireless Network Hacking (6 Qs | 4.8% | Module 16)
- **Wi-Fi Standards (`IEEE 802.11`) `[MEMORIZE]`:**
  - `802.11a` (`5 GHz`, 54 Mbps) • `802.11b` (`2.4 GHz`, 11 Mbps) • `802.11g` (`2.4 GHz`, 54 Mbps) • **`802.11n` (Wi-Fi 4)** (`2.4/5 GHz`, 600 Mbps, MIMO) • **`802.11ac` (Wi-Fi 5)** (`5 GHz`) • **`802.11ax` (Wi-Fi 6/6E)** (`2.4/5/6 GHz`, OFDMA) • **`802.11be` (Wi-Fi 7)** (MLO, 320 MHz).
  - **2.4 GHz non-overlapping channels:** **`1`, `6`, `11`**!
- **3 Frame Types:** **Management** (Beacon, Probe, Auth, **Deauth** — unencrypted unless **PMF** is enabled!), **Control** (RTS/CTS/ACK), **Data** (actual payload).
- **Security Evolution `[MEMORIZE]` `[DIFFERENTIATE]`:**
  - **WEP** (Wired Equivalent Privacy): **RC4 + tiny `24-bit IV` (Initialization Vector)** reused in plaintext → **critically broken!**
  - **WPA** (Wi-Fi Protected Access): Temporary **TKIP** (Temporal Key Integrity Protocol) patch → deprecated.
  - **WPA2-Personal:** **AES-CCMP** + **4-Way Handshake** (vulnerable to *capture + offline dictionary cracking* & **KRACK** nonce reuse concept!).
  - **WPA2-Enterprise:** **IEEE `802.1X` + RADIUS** (Remote Authentication Dial-In User Service) + **EAP-TLS** (strongest certificate auth; *never legacy LEAP!*).
  - **WPA3-Personal:** **SAE** (**Simultaneous Authentication of Equals / Dragonfly**) → stops offline dictionary cracking + adds **Forward Secrecy**!
  - **OWE** (Opportunistic Wireless Encryption): Encrypts open public Wi-Fi automatically.
  - **`802.11w` (PMF — Protected Management Frames):** Stops spoofed **deauthentication** frame storms!
- **Classic Wireless Threats:** **Rogue AP** (unauthorized AP plugged into corporate LAN), **Evil Twin** (attacker clone broadcasting same **SSID** — Service Set Identifier — to trap users), **Karma/Mana** (responds to probe requests for *any* saved network), **WPS** (Wi-Fi Protected Setup) PIN brute-force weakness (only 11,000 effective attempts!), **RF Jamming**, **Bluetooth:** **Bluejacking** (harmless spam push), **Bluesnarfing** (stealing contacts/data!), **Bluebugging** (full remote device control!).

#### 3F.3 Cloud Computing (6 Qs | 4.8% | Module 19)
- **Service Models & Shared Responsibility `[MEMORIZE]`:**
  - Cloud provider **ALWAYS** owns *Security **OF** the Cloud* (physical datacenters, hardware, hypervisors).
  - Customer **ALWAYS** owns *data, **IAM** (Identity and Access Management), and access governance*—plus progressively more below:
    - **IaaS** (Infrastructure as a Service, e.g., EC2 VMs): Customer patches **OS, runtime, firewall rules, apps & data**.
    - **PaaS** (Platform as a Service, e.g., App Service/RDS): Provider patches OS; customer owns **app code, API config, IAM & data**.
    - **SaaS** (Software as a Service, e.g., M365/Salesforce): Provider runs software; customer owns **users, MFA, permissions, DLP & data**.
    - **FaaS / Serverless** (e.g., AWS Lambda): Event-driven functions; watch IAM role over-privilege, event injection, secrets!
- **Top Cloud Risks:** **Misconfigurations** (#1 breach cause — public **S3** / Blob / **GCS** buckets, open security groups `0.0.0.0/0`), IAM privilege creep, exposed APIs, **SSRF to IMDSv1 (`169.254.169.254`) → fix with IMDSv2!**, Docker/Kubernetes escapes (**never run `privileged: true` or mount `/var/run/docker.sock`!**; use **RBAC**, NetworkPolicies, **Pod Security Standards**, **OPA** / Kyverno).
- **Cloud Defense Acronym Trio `[DIFFERENTIATE]`:**
  - **CSPM** (Cloud Security Posture Management): Audits *configs* (public buckets, IAM rules, CIS compliance).
  - **CWPP** (Cloud Workload Protection Platform): Protects *running VMs, containers, serverless* at runtime.
  - **CIEM** (Cloud Infrastructure Entitlement Management): Finds unused/excessive *IAM permissions*.
  - **CNAPP** (Cloud-Native Application Protection Platform): Unified platform combining CSPM + CWPP + CIEM!
  - **CASB** (Cloud Access Security Broker): Governs **Shadow IT** and SaaS data movement.

#### 3F.4 Cryptography (6 Qs | 4.8% | Module 20)
- **Core Rule `[MEMORIZE]`:** **Encryption = Confidentiality** (encrypt with **receiver's PUBLIC key**, decrypt with receiver's private key) • **Digital Signature = Authenticity + Integrity + Non-Repudiation** (sign the **hash** with **sender's PRIVATE key**, verify with sender's public key!) • **Hashing = One-Way Integrity** (fixed-length digest, *cannot be reversed!*).
- **Symmetric vs. Asymmetric `[DIFFERENTIATE]`:**
  - **Symmetric** (*one shared secret key* — super fast, used for **bulk data**, key-exchange problem!): **AES-128/192/256** (128-bit block; 10/12/14 rounds), **ChaCha20**, legacy **DES** (56-bit — broken!) / **3DES** (deprecated) / **RC4** (broken!).
  - **Block Cipher Modes:** **ECB** (Electronic Codebook — ***insecure!*** identical plaintext blocks yield identical ciphertext blocks, leaking image patterns!), **CBC** (needs unique IV + padding), **CTR** (counter stream mode), **GCM** (Galois/Counter Mode — **AEAD** Authenticated Encryption, *gold standard with AES-256-GCM!*).
  - **Asymmetric** (*public/private key pair* — slower, solves key sharing & signatures!): **RSA** (integer factorization; 2048–4096-bit), **ECC / Ed25519** (elliptic curve math; **256-bit ECC ≈ 3072-bit RSA!**), **Diffie-Hellman / ECDH** (key agreement with **PFS** — Perfect Forward Secrecy).
  - **Hybrid Encryption (TLS 1.3):** Asymmetric exchanges/agrees on a temporary symmetric session key → symmetric **AES-GCM / ChaCha20-Poly1305** encrypts actual traffic fast!
- **Hashing & Password Storage `[MEMORIZE]`:**
  - **Broken (collisions!):** **MD5** (`128-bit`), **SHA-1** (`160-bit`) — *never use for security!*
  - **Modern General Hashing:** **SHA-256 / SHA-512** (**SHA-2**), **SHA-3**, **HMAC** (Hash-based Message Authentication Code — keyed integrity).
  - **Password Storage (slow + memory-hard + unique random salt!):** **`Argon2id`** (top modern choice), **`bcrypt`**, **`scrypt`**, **`PBKDF2`**.
- **PKI (Public Key Infrastructure) & Revocation:** **Root CA** (offline trust anchor) → **Intermediate CA** → **Leaf X.509 v3 Certificate** (contains public key, SANs — Subject Alternative Names, issuer, validity). Revocation check: **CRL** (Certificate Revocation List — downloadable list) vs. **OCSP** (Online Certificate Status Protocol — live check) vs. **OCSP Stapling** (server caches signed status, *best privacy & speed!*).
- **Secure Protocols:** **TLS 1.3** (faster 1-RTT handshake, removes RSA key transport, mandatory PFS, drops weak ciphers!), **PGP / GPG** (**Web of Trust** decentralized email encryption), **S/MIME** (hierarchical CA email encryption), **IPsec** (**AH** — auth only, no encryption! vs. **ESP** — auth + **encryption**!; **Transport** mode = payload only vs. **Tunnel** mode = entire IP packet wrapped for VPNs!).
- **Cryptanalysis & Post-Quantum Cryptography (PQC):** **Birthday Attack** (finds hash collisions in $2^{n/2}$ instead of $2^n$), **Meet-in-the-Middle** (why Double-DES is only $2^{57}$, not $2^{112}$!), **Padding Oracle**, **Side-Channel** (power/timing leaks). **NIST PQC Standards:** **ML-KEM** (Kyber — key encapsulation) & **ML-DSA** (Dilithium — signatures) defend against future quantum computers running **Shor's algorithm** (breaks RSA/ECC) and **Grover's algorithm** (halves symmetric strength → use **AES-256**!).

---

## 4. Important Tools and Commands

> All command examples below illustrate **authorized defensive auditing and lab diagnostics** using reserved documentation addresses (`192.0.2.0/24` / `example.com`). Every flag is explained parameter by parameter.

### 4.1 Safe Core Tooling Matrix

| Tool | Primary Role | Domain / Module |
| :--- | :--- | :--- |
| **`Nmap`** | Network discovery, port scanning, service & OS detection | D2 (M03) |
| **`dig` / `nslookup` / `whois`** | DNS record queries, reverse lookups & registrar ownership checks | D2 (M02/M04) |
| **`theHarvester` / `Amass` / `Shodan`** | Passive OSINT, subdomain discovery & exposed banner auditing | D2 (M02) |
| **`enum4linux-ng` / `snmpwalk`** | Authorized SMB & SNMP configuration auditing | D2 (M04) |
| **`Nessus` / `OpenVAS` / `Qualys` / `Trivy`** | Vulnerability scanning (OS, network, container & IaC) | D3 (M05) |
| **`Wireshark` / `tcpdump` / `tshark` / `Zeek`** | Packet capture, protocol forensics & NDR telemetry | D4 (M08/M12) |
| **`Snort` / `Suricata`** | Signature & protocol-based IDS/IPS monitoring | D4 (M12) |
| **`Burp Suite` / `OWASP ZAP`** | Intercepting web proxies & authorized application testing | D5 (M14) |
| **`Nikto` / `Gobuster`** | Web server misconfiguration & exposed-path auditing | D5 (M13) |
| **`Aircrack-ng` / `Kismet`** | Wireless auditing & passive 802.11 monitoring | D6 (M16) |
| **`MobSF` / `JADX-GUI` / `ADB`** | Mobile APK static/dynamic review & device diagnostics | D7 (M17) |
| **`Binwalk` / `Claroty` / `Nozomi`** | IoT firmware unpacking & passive OT/ICS asset visibility | D7 (M18) |
| **`ScoutSuite` / `Prowler`** | Cloud security posture & CIS benchmark auditing | D8 (M19) |
| **`OpenSSL` / `GPG` / `Certbot`** | TLS inspection, certificate management & encryption | D9 (M20) |

### 4.2 Annotated Command Examples & Sample Output Interpretation

#### A. Nmap Authorized Host & Service Inventory
```text
nmap -Pn -sS -sV -T4 -p 22,80,443,445 192.0.2.10
```
- **`-Pn`**: Skip host-discovery ping probes (treat `192.0.2.10` as online even if ICMP is blocked).
- **`-sS`**: **TCP SYN half-open scan** (fast, clean; requires root/admin).
- **`-sV`**: Probe open ports to identify service software and version strings.
- **`-T4`**: Aggressive timing suitable for reliable lab/internal LAN links.
- **`-p 22,80,443,445`**: Limit scan strictly to specific in-scope ports.

**Sample Output & Interpretation:**
```text
PORT    STATE    SERVICE    VERSION
22/tcp  open     ssh        OpenSSH 9.6p1
80/tcp  open     http       nginx 1.24.0
443/tcp open     https      nginx 1.24.0
445/tcp filtered microsoft-ds
```
*Interpretation:* SSH/HTTP/HTTPS respond and disclose versions (verify patch status & strip `nginx` banner if desired). Port `445` is **`filtered`**, meaning a firewall silently dropped probes—confirming internal SMB is properly shielded from this network zone.

#### B. DNS Record Verification with `dig`
```text
dig example.com MX +short
dig example.com TXT +short
dig -x 192.0.2.10 +short
```
- **`MX`**: Lists Mail Exchanger servers and priority numbers (lowest number = tried first).
- **`TXT`**: Reveals **SPF** (`v=spf1 ...`) and domain verification records.
- **`-x 192.0.2.10`**: Performs a **PTR** reverse DNS lookup.
- **`+short`**: Prints clean answer values without extra diagnostic boilerplate.

#### C. Packet Triage with `tcpdump` & Wireshark Display Filters
```text
tcpdump -i eth0 -nn -c 20 "arp or port 53"
```
- **`-i eth0`**: Capture on interface `eth0`.
- **`-nn`**: Do **not** resolve IPs or port numbers to names (faster, avoids noisy reverse DNS leaks).
- **`-c 20`**: Stop automatically after 20 packets.
- **`"arp or port 53"`**: **BPF** (Berkeley Packet Filter) capturing only ARP & DNS packets.

*Useful Wireshark Display Filters:* `arp.duplicate-address-detected` (spots ARP poisoning!) • `tcp.flags.syn == 1 and tcp.flags.ack == 0` (spots SYN floods/scans!) • `dns.flags.response == 1` (DNS replies) • `http.request.method == "POST"` (form submissions).

#### D. TLS Certificate Inspection with `openssl`
```text
openssl s_client -connect example.com:443 -servername example.com -brief
```
- **`s_client`**: Diagnostic TLS client utility.
- **`-connect`**: Target host and TCP port (`443`).
- **`-servername`**: Sends **SNI** (Server Name Indication) so multi-tenant servers return the right certificate.
- **`-brief`**: Prints concise protocol version (`TLSv1.3`), cipher suite (`TLS_AES_256_GCM_SHA384`), and verification status (`Verification: OK`).

---

## 5. Important Protocols, Ports, and Technical Numbers

### 5.1 Master Port & Protocol Reference `[MEMORIZE]`

| Port(s) | Transport | Protocol | Full Form / Role | Security Note |
| :---: | :---: | :--- | :--- | :--- |
| **`19`** | UDP | Chargen | Character Generator | Legacy DRDoS amplifier (~350×) |
| **`20 / 21`** | TCP | FTP | File Transfer Protocol (data / control) | Cleartext → replace with **SFTP/FTPS** |
| **`22`** | TCP | SSH / SFTP | Secure Shell / Secure File Transfer | Strong key auth; disable password root login |
| **`23`** | TCP | Telnet | Teletype Network | Cleartext → **always disable!** |
| **`25 / 465 / 587`** | TCP | SMTP / SMTPS | Simple Mail Transfer Protocol | Disable `VRFY`/`EXPN`; enforce TLS/DMARC |
| **`43`** | TCP | WHOIS | Domain Registration Lookup | Passive recon baseline |
| **`53`** | UDP / TCP | DNS | Domain Name System | UDP = queries; **TCP = `AXFR` zone transfer** & large replies |
| **`67 / 68`** | UDP | DHCP | Dynamic Host Configuration Protocol | `67` server, `68` client → **DHCP Snooping** |
| **`69`** | UDP | TFTP | Trivial File Transfer Protocol | No auth/encryption |
| **`80 / 443`** | TCP | HTTP / HTTPS | Web Traffic (Plain / TLS) | Enforce HTTPS + HSTS |
| **`88`** | TCP / UDP | Kerberos | Active Directory Authentication | Kerberoasting / AS-REP target |
| **`102`** | TCP | S7comm | Siemens PLC OT Protocol | No native auth → Purdue segmentation |
| **`110 / 995`** | TCP | POP3 / POP3S | Post Office Protocol v3 | Use `995` (TLS) |
| **`111`** | TCP / UDP | RPCbind / Portmap | Unix RPC Service Mapper | Enumerates NFS/RPC services |
| **`123`** | UDP | NTP | Network Time Protocol | Disable `monlist` (~500× DDoS risk) |
| **`135`** | TCP | MSRPC | Microsoft Remote Procedure Call | Windows endpoint mapper |
| **`137–139`** | UDP / TCP | NetBIOS | Name (`137`), Datagram (`138`), Session (`139`) | Disable where unneeded |
| **`143 / 993`** | TCP | IMAP / IMAPS | Internet Message Access Protocol | Use `993` (TLS) |
| **`161 / 162`** | UDP | SNMP | Query (`161`) / Trap (`162`) | Upgrade v1/v2c → **SNMPv3 `authPriv`** |
| **`179`** | TCP | BGP | Border Gateway Protocol | Internet routing; use **RPKI** / TCP-AO |
| **`389 / 636`** | TCP | LDAP / LDAPS | Directory Services (Plain / TLS) | `3268/3269` = AD Global Catalog |
| **`445`** | TCP | SMB | Server Message Block | Disable SMBv1; block at perimeter |
| **`500 / 4500`** | UDP | IKE / NAT-T | IPsec Key Exchange / NAT Traversal | Use **IKEv2** |
| **`502`** | TCP | Modbus TCP | Industrial Control Protocol | **Zero built-in auth/encryption!** |
| **`1433`** | TCP | MSSQL | Microsoft SQL Server | Never expose to Internet |
| **`1521`** | TCP | Oracle DB | Oracle Database Listener | Least-privilege accounts |
| **`1883 / 8883`** | TCP | MQTT / MQTTS | IoT Pub/Sub Messaging | Always use `8883` (TLS) + auth |
| **`1900`** | UDP | SSDP | Simple Service Discovery Protocol | UPnP reflector amplifier |
| **`2049`** | TCP / UDP | NFS | Network File System | Enforce `root_squash` |
| **`3306`** | TCP | MySQL / MariaDB | Relational Database | Bind locally / private VLAN |
| **`3389`** | TCP / UDP | RDP | Remote Desktop Protocol | Require VPN + MFA + NLA |
| **`5060 / 5061`** | UDP / TCP | SIP / SIPS | VoIP Session Initiation | Use `5061` + SRTP |
| **`5432`** | TCP | PostgreSQL | Relational Database | Prepared statements + TLS |
| **`5683 / 5684`** | UDP | CoAP / CoAPS | Constrained IoT Protocol | Use DTLS (`5684`) |
| **`11211`** | UDP / TCP | Memcached | Memory Caching | Huge UDP DRDoS amplifier |
| **`20000`** | TCP | DNP3 | Utility SCADA Protocol | Isolate & monitor passively |
| **`47808`** | UDP | BACnet | Building Automation (HVAC) | Separate OT VLAN |

### 5.2 Essential Technical Numbers to Memorize
- **IPv4 max packet size:** `65,535 bytes` (Ping of Death limit).
- **Cloud metadata link-local IP:** **`169.254.169.254`**.
- **Default TTL values:** Linux/macOS **`64`** • Windows **`128`** • Cisco/Solaris **`254`/`255`**.
- **WEP IV size:** **`24 bits`** (reason it breaks!).
- **2.4 GHz non-overlapping Wi-Fi channels:** **`1`, `6`, `11`**.
- **AES block size & key/rounds:** `128-bit` block • `128-bit (10 rounds)` • `192-bit (12)` • `256-bit (14)`.
- **Broken hash lengths:** `MD5 = 128 bits` • `SHA-1 = 160 bits`.
- **DES / 3DES effective key bits:** `DES = 56 bits` (Double-DES = `57` via Meet-in-the-Middle!).
- **ECC vs. RSA equivalence:** `256-bit ECC ≈ 3072-bit RSA`.
- **CVSS severity bands:** `0.1–3.9` Low • `4.0–6.9` Medium • `7.0–8.9` High • `9.0–10.0` Critical.
- **Key Windows Event IDs:** `4624` (Logon OK) • `4625` (Logon Fail) • `4672` (Special Privs) • **`1102`** (Audit Log Cleared) • `4698` (Scheduled Task) • `7045` (Service Installed).

---

## 6. Comparisons and Differences Between Related Concepts

| Pair | Concept A | Concept B | Quick Exam Tie-Breaker |
| :--- | :--- | :--- | :--- |
| **1. VA vs. Pen Test** | Identifies & ranks flaws (*no exploit*) | Actively exploits flaws to prove impact | *List flaws* = VA; *prove chain* = PT |
| **2. Passive vs. Active Recon** | Zero packets to target (3rd-party records) | Touches target directly (logged) | `crt.sh`/Shodan = Passive; `nmap` = Active |
| **3. Scanning vs. Enumeration** | Finds live hosts & open ports | Pulls users, shares, MIBs, DNS records | *Open door* = Scan; *ask who lives inside* = Enum |
| **4. Virus vs. Worm vs. Trojan** | Virus needs host + click; Worm self-spreads | Trojan hides inside useful-looking app | *Self-propagating* = **Worm** |
| **5. Dropper vs. Downloader** | Carries payload **inside itself** | Fetches payload **from Internet** | Offline = Dropper; Online = Downloader |
| **6. IDS vs. IPS** | Passive copy (SPAN/TAP), **alerts only** | **Inline**, actively **drops/blocks** | Inline blocker = **IPS** |
| **7. Tailgating vs. Piggybacking** | Follows **without** employee consent | Employee **unwittingly holds door/consents** | *Unaware* = Tailgate; *polite* = Piggyback |
| **8. Smurf vs. Fraggle** | Spoofed **ICMP** broadcast flood | Spoofed **UDP** broadcast flood | `S-I` = Smurf/ICMP; `F-U` = Fraggle/UDP |
| **9. Spoofing vs. Hijacking** | Pretends to be someone *from scratch* | Steals an **already logged-in active session** | *Fake ticket* = Spoof; *stolen wristband* = Hijack |
| **10. XSS vs. CSRF vs. SSRF** | XSS runs JS in browser; CSRF forges user request | SSRF tricks **backend server** to call internal URL | *Server calls `169.254.169.254`* = **SSRF** |
| **11. LFI vs. RFI** | Includes file **already on the server** | Loads external code **from remote URL** | Local vs. Remote |
| **12. Symmetric vs. Asymmetric** | 1 shared key, very fast (AES/ChaCha20) | Public/private pair, slower (RSA/ECC) | Bulk speed = Symmetric; Signatures/exchange = Asymmetric |
| **13. Encryption vs. Hashing vs. Encoding** | Encryption reversible *with key*; Hashing **one-way** | Encoding (Base64/Hex) has **NO secret key** | Base64 is **NOT** encryption! |
| **14. IT vs. OT Priority** | IT = **CIA** (Confidentiality first) | OT = **AIC** (Availability & Safety first) | Factory/PLC = OT |
| **15. False Positive vs. False Negative** | FP = alarm on *benign* activity | FN = **missed real attack** (most dangerous!) | *No alert during breach* = **FN** |

---

## 7. Real-World Cybersecurity Applications

- **SOC (Security Operations Center) & Blue Team:** Uses Layer 2/3 sniffing concepts (`Zeek`, `Wireshark`, `Suricata`) to investigate ARP spoofing, DNS tunneling, and DDoS anomalies; tracks Windows Event IDs (`1102`, `4624/4625`, `4698`, `7045`) and **CISA KEV** + **EPSS** scores daily.
- **Enterprise Penetration Testing / Red Team:** Runs written-scope engagements mirroring Modules 01–20—starting with passive OSINT (`crt.sh`, WHOIS), mapping attack paths with Purple Team collaboration, and producing executive remediation reports.
- **Application Security & DevSecOps:** Integrates **SAST/DAST/SBOM** into **CI/CD** (Continuous Integration / Continuous Delivery) pipelines, replaces concatenated SQL with parameterized queries, enforces CSP/HSTS/SameSite cookies, and protects cloud keys via **OIDC** (OpenID Connect).
- **Cloud & Container Engineering:** Applies **CSPM/CIEM/CNAPP**, enforces **IMDSv2**, removes `privileged: true` pods, and audits storage buckets continuously.
- **Industrial / OT Security:** Protects power grids, hospitals, and water plants using the **Purdue Model Level 3.5 IDMZ**, unidirectional **data diodes**, and passive monitoring instead of risky active scanning.
- **Incident Response (NIST SP 800-61):** Applies email header tracing, ransomware **`3-2-1-1-0`** immutable backups, session token revocation (stopping replay/infostealers), and clean-state recovery.

---

## 8. High-Priority Examination Notes

### Bucket 1: Concepts You MUST Understand (Core Mechanics)
1. Why **ARP** is poisonable (stateless!) and why **DHCP Snooping must precede DAI**.
2. Why **Slowloris** succeeds with tiny bandwidth (incomplete HTTP headers hold worker slots open).
3. Why **Session Fixation** is fixed by **regenerating the Session ID after authentication**.
4. Why **Prepared Statements / Parameterized Queries** defeat SQLi structurally (code-data separation in the driver/AST).
5. Why **Shared Responsibility** puts IAM, customer data, and IaaS OS patching on the *customer*, always.
6. Why **OT/ICS** prioritizes **Availability & Safety** over Confidentiality and forbids aggressive active scans on live PLCs.

### Bucket 2: Facts You MUST Memorize (Instant Recall)
- Top 4 transcript domains = **`88 / 125` (`70.4%`)**: Network (**30**), Recon (**21**), System (**19**), Web (**18**).
- Ports: `22, 23, 25, 53, 67/68, 88, 123, 135, 137–139, 161/162, 389/636, 445, 502, 1883/8883, 2049, 3306, 3389, 11211`.
- Nmap flags: `-Pn`, `-sT`, `-sS`, `-sF`, `-sN`, `-sX`, `-sA`, `-sW`, `-sU`, `-sI`, `-sV`, `-T0`–`-T5`.
- TTL defaults: Linux `64` • Windows `128` • Cisco/Solaris `254`/`255`.
- `169.254.169.254` = Cloud IMDS • `24-bit IV` = WEP flaw • `1, 6, 11` = 2.4 GHz channels • `Argon2id` = password hashing • `ECB` = insecure block mode • `AES-256-GCM` = AEAD gold standard.
- Event ID `1102` = Audit log cleared • `4625` = Failed logon • `4624` = Successful logon.

### Bucket 3: Concepts You MUST Differentiate
- `IDS` vs. `IPS` • `Tailgating` vs. `Piggybacking` • `Smurf` vs. `Fraggle` • `Dropper` vs. `Downloader` • `Virus` vs. `Worm` vs. `Trojan` • `Polymorphic` vs. `Metamorphic` • `Static` vs. `Dynamic` analysis • `XSS` (Stored/Reflected/DOM) vs. `CSRF` vs. `SSRF` • `Sniper`/`Battering Ram`/`Pitchfork`/`Cluster Bomb` • `WPA2` vs. `WPA3 SAE` • `CSPM` vs. `CWPP` vs. `CIEM` • `Encrypt` (receiver public) vs. `Sign` (sender private) • `AH` vs. `ESP` • `CRL` vs. `OCSP` vs. `OCSP Stapling`.

### Bucket 4: Practical Knowledge You MUST Apply
- Reading a **received email header chain** from **bottom to top** to locate the sender's true originating IP.
- Picking the **FIRST legal action** when discovering an out-of-scope system: **stop immediately and notify the sponsor in writing**.
- Reading Nmap `open`, `closed`, `filtered`, `unfiltered`, `open|filtered`, `closed|filtered` outputs accurately.
- Selecting the **primary root-cause fix** over a band-aid (e.g., *Parameterized queries* over WAF/regex for SQLi; *IMDSv2 + allowlist* over hiding URLs for SSRF; *FIDO2 + callback* over caller-ID checks for vishing).

### Explicit Factual Notes & Corrections
- **Nominal `101%` vs. `100.0%`:** Older study notes sometimes add rounded Blueprint percentages to `101%`; the exact transcript proves `125` total questions (`100.0%`).
- **Base64 / URL-encoding misconception:** Never treat encoding as encryption or obfuscation as security—client-side secrets in APKs or JWT payloads are readable immediately.
- **No standalone AI exam section on transcript:** Although CEH v13 markets AI heavily, AI concepts appear embedded inside the 9 official sections rather than as a 10th transcript line item.

---

## 9. Complete Abbreviation and Terminology Glossary

| Abbreviation | Full Form | Simple Plain-English Explanation |
| :--- | :--- | :--- |
| **AAA** | Authentication, Authorization, Accounting | Proving identity, checking permissions, and logging actions |
| **ABAC** | Attribute-Based Access Control | Grants access using dynamic rules (time, device, role, location) |
| **ACL** | Access Control List | Ordered allow/deny rules on routers, firewalls, or files |
| **AD** | Active Directory | Microsoft central identity & policy database for enterprises |
| **ADB** | Android Debug Bridge | CLI tool for communicating with Android devices/emulators |
| **ADS** | Alternate Data Streams | Hidden secondary data forks inside Windows NTFS files |
| **AEAD** | Authenticated Encryption with Associated Data | Encryption that *also* verifies integrity (e.g., AES-GCM) |
| **AES** | Advanced Encryption Standard | Modern fast symmetric block cipher (128/192/256-bit keys) |
| **AH** | Authentication Header | IPsec protocol providing integrity/auth *without* encryption |
| **AI** | Artificial Intelligence | Software systems performing pattern reasoning/automation |
| **ALE** | Annualized Loss Expectancy | Expected yearly financial loss (`SLE × ARO`) |
| **API** | Application Programming Interface | Structured endpoint allowing apps to exchange data |
| **APT** | Advanced Persistent Threat | Stealthy, well-funded, long-term adversary group |
| **ARO** | Annualized Rate of Occurrence | Estimated times a threat happens per year |
| **ARP** | Address Resolution Protocol | Maps IPv4 address → local MAC address (stateless!) |
| **ART** | Android Runtime | Execution environment running compiled Android apps |
| **ASLR** | Address Space Layout Randomization | Randomizes memory locations to block hardcoded jumps |
| **ASN** | Autonomous System Number | Unique ID for a large routed Internet network (ISP/cloud) |
| **AST** | Abstract Syntax Tree | Structured code/query tree built by a parser/interpreter |
| **AV** | Asset Value *(or Antivirus)* | Dollar worth of an asset (in risk math) / endpoint malware tool |
| **AXFR** | Asynchronous Full Transfer | DNS full zone copy request over TCP port 53 |
| **BCP 38** | Best Current Practice 38 | Network egress filtering stopping spoofed source IPs |
| **BEC** | Business Email Compromise | Executive/vendor impersonation for financial fraud |
| **BGP** | Border Gateway Protocol | Core routing protocol connecting global Internet ASNs |
| **BIMI** | Brand Indicators for Message Identification | Shows verified logos for DMARC-protected senders |
| **BLE** | Bluetooth Low Energy | Low-power wireless standard common in IoT wearables |
| **BOLA** | Broken Object Level Authorization | API version of IDOR (reading another user's object ID) |
| **BYOD** | Bring Your Own Device | Employees using personal phones/laptops for work |
| **C2** | Command and Control | Attacker server managing compromised hosts/bots |
| **CA** | Certificate Authority | Trusted body signing digital X.509 certificates |
| **CAA** | Certification Authority Authorization | DNS record restricting which CAs may issue certs |
| **CAE** | Continuous Access Evaluation | Near-real-time session revocation when risk changes |
| **CAM** | Content Addressable Memory | Switch table mapping MAC addresses to physical ports |
| **CASB** | Cloud Access Security Broker | Monitors and enforces policy across SaaS apps |
| **CBC** | Cipher Block Chaining | Block cipher mode chaining each block using an IV |
| **CCMP** | Counter Mode with CBC-MAC Protocol | Strong AES-based encryption used in WPA2 |
| **CDN** | Content Delivery Network | Distributed global edge servers absorbing load/DDoS |
| **CEH** | Certified Ethical Hacker | EC-Council certification for authorized security testing |
| **CFAA** | Computer Fraud and Abuse Act | Major US law criminalizing unauthorized access |
| **CI/CD** | Continuous Integration / Delivery | Automated code build, test, and deployment pipelines |
| **CIA** | Confidentiality, Integrity, Availability | Three foundational security pillars |
| **CIEM** | Cloud Infrastructure Entitlement Management | Detects excess/unused cloud IAM permissions |
| **CIS** | Center for Internet Security | Publishes trusted OS/cloud hardening benchmarks |
| **CISA KEV** | CISA Known Exploited Vulnerabilities | Catalog of flaws actively abused in real attacks |
| **CISO** | Chief Information Security Officer | Executive leading an organization's security program |
| **CL / TE** | Content-Length / Transfer-Encoding | HTTP framing headers causing request smuggling if mismatched |
| **CNAPP** | Cloud-Native Application Protection Platform | Unified CSPM + CWPP + CIEM cloud security suite |
| **CoAP** | Constrained Application Protocol | Lightweight UDP IoT messaging protocol |
| **CPE** | Common Platform Enumeration | Standardized naming format for IT products |
| **CPU** | Central Processing Unit | Primary computer processor |
| **CRA** | Candidate Retest Audit | EC-Council post-exam integrity verification process |
| **CRL** | Certificate Revocation List | Downloadable list of revoked X.509 certificates |
| **CSF** | Cybersecurity Framework | NIST risk-management framework (version 2.0) |
| **CSP** | Content Security Policy | HTTP header restricting allowed script/resource sources |
| **CSPM** | Cloud Security Posture Management | Audits cloud configs for misconfigurations |
| **CSRF** | Cross-Site Request Forgery | Tricking a logged-in browser into sending forged actions |
| **CTI** | Cyber Threat Intelligence | Evidence-based knowledge about adversaries and threats |
| **CVE** | Common Vulnerabilities and Exposures | Unique public ID for one specific software flaw |
| **CVSS** | Common Vulnerability Scoring System | Standard `0.0–10.0` flaw severity score |
| **CWE** | Common Weakness Enumeration | Named category of underlying software flaw |
| **CWPP** | Cloud Workload Protection Platform | Runtime protection for VMs, containers, and functions |
| **DAI** | Dynamic ARP Inspection | Switch feature validating ARP against DHCP Snooping table |
| **DAM** | Database Activity Monitoring | Tracks and alerts on anomalous database queries |
| **DAST** | Dynamic Application Security Testing | Black-box testing against a running web application |
| **DDoS** | Distributed Denial-of-Service | Multi-source flood exhausting target availability |
| **DEP / NX** | Data Execution Prevention / No-eXecute | Blocks code execution from data/stack memory |
| **DES / 3DES** | Data Encryption Standard (Triple DES) | Legacy weak block ciphers (replaced by AES) |
| **DHCP** | Dynamic Host Configuration Protocol | Automatically assigns IPs, gateways, and DNS |
| **DKIM** | DomainKeys Identified Mail | Cryptographic email header signature proving integrity |
| **DKOM** | Direct Kernel Object Manipulation | Kernel rootkit trick hiding processes from OS lists |
| **DMARC** | Domain-based Message Auth, Reporting & Conformance | DNS policy enforcing SPF/DKIM alignment |
| **DMZ** | Demilitarized Zone | Isolated network buffer zone for public-facing servers |
| **DNP3** | Distributed Network Protocol 3 | Utility SCADA protocol (power/water systems) |
| **DNS / DNSSEC** | Domain Name System (+ Security Extensions) | Phonebook of the Internet (+ cryptographic signing) |
| **DoH / DoT** | DNS over HTTPS / DNS over TLS | Encrypted DNS lookups protecting query privacy |
| **DoS / DRDoS** | Denial-of-Service (+ Distributed Reflected) | Single-source disruption / spoofed reflector flood |
| **DPAPI** | Data Protection API | Windows secret-encryption API abused by infostealers |
| **DPoP** | Demonstrating Proof-of-Possession | RFC 9449 token binding stopping stolen cookie replay |
| **EAP-TLS** | Extensible Auth Protocol — TLS | Strong certificate-based 802.1X Wi-Fi authentication |
| **EC-Council** | Intl. Council of E-Commerce Consultants | Organization administering CEH exams |
| **ECB** | Electronic Codebook | Insecure block mode leaking identical block patterns |
| **ECC / ECDH** | Elliptic Curve Crypto (+ Diffie-Hellman) | Compact strong public-key math & key exchange |
| **EDR** | Endpoint Detection and Response | Behavioral host agent spotting and containing threats |
| **EF** | Exposure Factor | Percentage of an asset's value lost in an incident |
| **EPSS** | Exploit Prediction Scoring System | 30-day exploitation probability score for a CVE |
| **ESG** | Environmental, Social, Governance | Sustainability standard (digital-only certs on transcript) |
| **ESP** | Encapsulating Security Payload | IPsec protocol providing **encryption** + auth |
| **EXIF** | Exchangeable Image File Format | Camera/GPS/editor metadata hidden inside image files |
| **FaaS** | Function as a Service | Event-driven serverless cloud execution |
| **FIDO2** | Fast IDentity Online 2 | Hardware/passkey phishing-resistant MFA standard |
| **FN / FP** | False Negative / False Positive | Missed real threat / false alarm on normal activity |
| **FTP / FTPS** | File Transfer Protocol (+ over TLS) | File transfer (plaintext vs. TLS-encrypted) |
| **GCM** | Galois/Counter Mode | Fast AEAD encryption mode (used with AES-256-GCM) |
| **GDPR** | General Data Protection Regulation | EU personal data privacy law |
| **GHDB** | Google Hacking Database | Index of search-engine security auditing queries |
| **gMSA** | Group Managed Service Account | Auto-rotating AD service account defeating Kerberoasting |
| **GPG / PGP** | GNU Privacy Guard / Pretty Good Privacy | Web-of-Trust encryption and signing suites |
| **GPO** | Group Policy Object | Central Windows Active Directory configuration policy |
| **GPU** | Graphics Processing Unit | Parallel processor speeding up hashing/AI/cracking |
| **HIPAA** | Health Insurance Portability & Accountability Act | US healthcare data protection law |
| **HMAC** | Hash-based Message Authentication Code | Keyed cryptographic hash proving integrity + sender |
| **HMI** | Human-Machine Interface | Operator control screen inside OT/ICS facilities |
| **HSTS** | HTTP Strict Transport Security | Header forcing browsers to use HTTPS exclusively |
| **HTTP / HTTPS** | Hypertext Transfer Protocol (+ Secure) | Web protocol (plaintext vs. TLS-encrypted) |
| **IaaS** | Infrastructure as a Service | Rented cloud VMs, storage, and virtual networks |
| **IAM** | Identity and Access Management | Users, roles, policies, and authentication governance |
| **IAST** | Interactive Application Security Testing | Runtime-instrumented testing during QA |
| **ICMP** | Internet Control Message Protocol | Network diagnostics/errors (ping, TTL exceeded) |
| **ICS** | Industrial Control System | Computers managing physical plants and utilities |
| **IDMZ** | Industrial Demilitarized Zone | Purdue Model Level 3.5 buffer between IT and OT |
| **IDOR** | Insecure Direct Object Reference | Access-control bug exposing records via modified ID |
| **IDS / IPS** | Intrusion Detection / Prevention System | Passive alert sensor vs. inline threat blocker |
| **IEEE** | Institute of Electrical & Electronics Engineers | Sets Ethernet/Wi-Fi (`802.3` / `802.11`) standards |
| **IKE** | Internet Key Exchange | Negotiates IPsec VPN tunnels (UDP `500/4500`) |
| **IMAP / IMAPS** | Internet Message Access Protocol (+ Secure) | Mail sync protocol (`143` plain / `993` TLS) |
| **IMDSv1 / v2** | Instance Metadata Service | Cloud VM metadata API (`169.254.169.254`) |
| **IoC** | Indicator of Compromise | Forensic artifact (IP, hash, domain) of a breach |
| **IoT** | Internet of Things | Smart connected sensors, cameras, and appliances |
| **IP / IPv4 / IPv6** | Internet Protocol (v4 32-bit / v6 128-bit) | Logical network addressing layer (Layer 3) |
| **ISN** | Initial Sequence Number | Random starting counter in TCP handshakes |
| **ISO** | International Organization for Standardization | Global standards body (e.g., ISO/IEC 27001) |
| **ISP** | Internet Service Provider | Organization supplying Internet connectivity |
| **IT** | Information Technology | Business data/enterprise computing systems |
| **IV** | Initialization Vector | Random non-secret value preventing repeated ciphertexts |
| **JTAG** | Joint Test Action Group | Hardware debug interface on circuit boards |
| **JWT** | JSON Web Token | Signed (not encrypted!) compact auth token |
| **LAN** | Local Area Network | Local office, home, or campus network |
| **LAPS** | Local Administrator Password Solution | Rotates unique local admin passwords per Windows host |
| **LDAP / LDAPS** | Lightweight Directory Access Protocol (+ Secure) | Directory query protocol (`389` / `636` TLS) |
| **LFI / RFI** | Local / Remote File Inclusion | Including unintended local or external files in a web app |
| **LLM** | Large Language Model | Generative AI text/code model |
| **LLMNR** | Link-Local Multicast Name Resolution | Legacy Windows fallback name protocol |
| **LM** | LAN Manager | Obsolete broken Windows password hash format |
| **LOLBins** | Living-off-the-Land Binaries | Legitimate OS tools abused by attackers |
| **LSASS** | Local Security Authority Subsystem Service | Windows process handling login tokens/tickets |
| **LSB** | Least Significant Bit | Steganography trick modifying lowest pixel bit |
| **MAC** | Media Access Control | 48-bit physical Layer 2 hardware address |
| **MAM / MDM** | Mobile App / Device Management | Enterprise controls governing mobile apps/phones |
| **MBR / UEFI** | Master Boot Record / Unified Extensible Firmware Interface | Disk/firmware boot loaders checked at startup |
| **MCQ** | Multiple-Choice Question | Standard 4-option exam item |
| **MFA** | Multi-Factor Authentication | Combining ≥2 factors (know, have, are) |
| **MIB** | Management Information Base | Structured SNMP device data dictionary |
| **MISP** | Malware Information Sharing Platform | Open-source CTI sharing hub |
| **MitB / MitM** | Man-in-the-Browser / Man-in-the-Middle | Hijacking inside browser vs. on network path |
| **ML** | Machine Learning | Algorithms learning patterns from data |
| **MQTT** | Message Queuing Telemetry Transport | Lightweight pub/sub IoT protocol (`1883`/`8883`) |
| **MSRPC** | Microsoft Remote Procedure Call | Windows remote service endpoint framework (`135`) |
| **NDR** | Network Detection and Response | Behavioral traffic monitoring & threat hunting |
| **NetBIOS** | Network Basic Input/Output System | Legacy Windows LAN naming/session API (`137–139`) |
| **NFS** | Network File System | Unix/Linux shared folder protocol (`2049`) |
| **NGFW** | Next-Generation Firewall | Stateful L3–L7 firewall with app-ID & IPS |
| **NIC** | Network Interface Card | Physical/virtual network adapter |
| **NIST** | National Institute of Standards and Technology | US standards body (CSF, SP 800-61, PQC) |
| **NTLM** | NT LAN Manager | Windows challenge-response hash auth protocol |
| **NTP** | Network Time Protocol | Clock synchronization protocol (UDP `123`) |
| **NVD** | National Vulnerability Database | US repository enriching CVEs with CVSS scores |
| **OCSP** | Online Certificate Status Protocol | Live X.509 certificate revocation check |
| **OID** | Object Identifier | Dotted numeric ID for an SNMP MIB entry |
| **OIDC** | OpenID Connect | Modern token-based federated identity layer |
| **OOB** | Out-of-Band | Separate side channel (e.g., DNS callback) |
| **OPA** | Open Policy Agent | Policy-as-code admission control for Kubernetes |
| **ORM** | Object-Relational Mapping | Code library safely wrapping parameterized DB queries |
| **OS** | Operating System | Core system software (Windows, Linux, macOS) |
| **OSINT** | Open-Source Intelligence | Intelligence gathered from public sources |
| **OT** | Operational Technology | Systems controlling physical machines and utilities |
| **OU** | Organizational Unit | Folder-like grouping inside Active Directory |
| **OWASP** | Open Worldwide Application Security Project | Nonprofit publishing Top 10 web/mobile/API risks |
| **OWE** | Opportunistic Wireless Encryption | Automatic encryption on open public Wi-Fi |
| **PaaS** | Platform as a Service | Cloud-managed runtime/DB hosting without OS patching |
| **PBKDF2** | Password-Based Key Derivation Function 2 | Salted iterative password hashing standard |
| **PCAP** | Packet Capture | Recorded raw network traffic file (`.pcap`/`.pcapng`) |
| **PCI-DSS** | Payment Card Industry Data Security Standard | Mandatory rulebook for credit-card handling |
| **PDoS** | Permanent Denial-of-Service | Hardware/firmware-destroying "bricking" attack |
| **PE** | Portable Executable | Windows `.exe`/`.dll` binary file format |
| **PFS** | Perfect Forward Secrecy | Past traffic stays safe even if long-term key leaks |
| **PIN** | Personal Identification Number | Short numeric authentication secret |
| **PKI** | Public Key Infrastructure | Full ecosystem managing CAs, certs, and trust |
| **PLC** | Programmable Logic Controller | Industrial computer driving physical equipment |
| **PMF** | Protected Management Frames (`802.11w`) | Protects Wi-Fi management frames from spoofing |
| **POP3** | Post Office Protocol v3 | Email retrieval protocol (`110` plain / `995` TLS) |
| **PQC** | Post-Quantum Cryptography | Algorithms resisting quantum attacks (ML-KEM/ML-DSA) |
| **PtH** | Pass-the-Hash | Reusing a stolen hash directly without cracking |
| **PTR** | Pointer Record | DNS reverse lookup record (IP → name) |
| **QR** | Quick Response (Code) | 2D scannable barcode (used in Quishing) |
| **RADIUS** | Remote Auth Dial-In User Service | Central AAA server used with `802.1X` |
| **RAM** | Random Access Memory | Fast temporary volatile system memory |
| **RASP** | Runtime Application Self-Protection | Self-defending agent running inside an app |
| **RAT** | Remote Access Trojan | Hidden malware granting interactive remote control |
| **RBAC** | Role-Based Access Control | Permissions assigned by job role |
| **RC4** | Rivest Cipher 4 | Broken legacy stream cipher (used in WEP) |
| **RDoS** | Ransom Denial-of-Service | Extortion threatening or executing DDoS |
| **RFC** | Request for Comments | Official Internet protocol specification document |
| **RID** | Relative Identifier | Trailing numeric user/group ID inside Windows SIDs |
| **RIR** | Regional Internet Registry | Regional body allocating IP blocks & ASNs |
| **RoE** | Rules of Engagement | Written authorization defining legal test boundaries |
| **RSA** | Rivest–Shamir–Adleman | Classic public-key cipher based on prime factoring |
| **RTBH** | Remotely Triggered Black Hole | BGP upstream dropping of traffic to an attacked IP |
| **RTT** | Round-Trip Time | Milliseconds for a packet to travel and return |
| **RTU** | Remote Terminal Unit | Field controller reporting to SCADA |
| **SaaS** | Software as a Service | Ready-to-use cloud app (email, CRM) |
| **SAE** | Simultaneous Authentication of Equals | WPA3 Dragonfly handshake blocking offline cracking |
| **SAM** | Security Account Manager | Local Windows database storing NTLM hashes |
| **SAN** | Subject Alternative Name | Certificate field listing all valid domain names |
| **SAST** | Static Application Security Testing | White-box source-code security scanning |
| **SBOM** | Software Bill of Materials | Complete inventory of software dependencies |
| **SCADA** | Supervisory Control and Data Acquisition | Central monitoring/control layer for OT |
| **SDR** | Software-Defined Radio | Tunable radio hardware analyzing wireless signals |
| **SEP** | Secure Enclave Processor | Dedicated Apple hardware chip safeguarding keys |
| **SFTP** | SSH File Transfer Protocol | Encrypted file transfer running over SSH (`22`) |
| **SHA** | Secure Hash Algorithm | One-way digest family (`SHA-1` broken; `SHA-2/3` safe) |
| **SIEM** | Security Information & Event Management | Central log aggregation, correlation & alerting |
| **SIP / SIPS** | Session Initiation Protocol (+ Secure) | VoIP call signaling (`5060` / `5061` TLS) |
| **SIS** | Safety Instrumented System | Industrial emergency fail-safe shutdown system |
| **SLE** | Single Loss Expectancy | Dollar loss from *one* incident (`AV × EF`) |
| **SMB** | Server Message Block | Windows/Samba file & printer sharing (`445`) |
| **SMS** | Short Message Service | Mobile text messaging |
| **SMTP** | Simple Mail Transfer Protocol | Outgoing email relay (`25` / `587`) |
| **SNI** | Server Name Indication | TLS extension announcing target hostname |
| **SNMP** | Simple Network Management Protocol | Network device monitoring (`161` / `162`) |
| **SOC** | Security Operations Center | Team/facility monitoring and defending 24/7 |
| **SOCKS** | Socket Secure | Circuit-level proxy forwarding TCP/UDP sessions |
| **SOW** | Statement of Work | Legal contract defining deliverables & scope |
| **SPAN** | Switched Port Analyzer | Cisco switch feature mirroring port traffic |
| **SPF** | Sender Policy Framework | DNS TXT record listing authorized mail sender IPs |
| **SPI** | Serial Peripheral Interface | Low-level chip-to-flash hardware bus |
| **SPN** | Service Principal Name | AD identifier tying a service to a Kerberos account |
| **SQL / SQLi** | Structured Query Language (+ Injection) | Database query language (+ mixing data as code) |
| **SSDP** | Simple Service Discovery Protocol | UPnP discovery protocol (`UDP 1900`) |
| **SSH** | Secure Shell | Encrypted remote admin CLI (`TCP 22`) |
| **SSID** | Service Set Identifier | Human-readable Wi-Fi network name |
| **SSL** | Secure Sockets Layer | Deprecated predecessor replaced by **TLS** |
| **SSRF** | Server-Side Request Forgery | Tricking a backend server into calling internal URLs |
| **STIX / TAXII** | Structured Threat Info Expression / Trusted Exchange | Standard CTI format & transport protocol |
| **SUID** | Set User ID | Linux permission running binary as file's owner |
| **SWD** | Serial Wire Debug | 2-pin ARM hardware debugging interface |
| **TAP** | Test Access Point | Passive hardware splitter copying network frames |
| **TCB** | Transmission Control Block | OS memory record tracking a TCP connection |
| **TCP** | Transmission Control Protocol | Reliable, ordered, connection-oriented transport |
| **TEE** | Trusted Execution Environment | Isolated secure area inside a main processor |
| **TGS / TGT** | Ticket Granting Service / Ticket | Kerberos service ticket / initial master ticket |
| **TKIP** | Temporal Key Integrity Protocol | Deprecated temporary patch used in original WPA |
| **TLS** | Transport Layer Security | Modern encryption securing HTTPS, mail & APIs |
| **TN / TP** | True Negative / True Positive | Correctly ignored normal traffic / correctly caught threat |
| **TSIG** | Transaction Signature | Shared-key authentication securing DNS zone transfers |
| **TTL** | Time To Live | Hop counter (IP) or cache lifetime (DNS) |
| **TTPs** | Tactics, Techniques, and Procedures | How adversaries operate behaviorally |
| **UART** | Universal Asynchronous Receiver-Transmitter | Serial hardware debug console (`TX/RX/GND`) |
| **UDP** | User Datagram Protocol | Fast, connectionless, best-effort transport |
| **UEBA** | User & Entity Behavior Analytics | ML baselines spotting unusual identity behavior |
| **UEM** | Unified Endpoint Management | Manages phones, laptops & tablets together |
| **UID** | User Identifier | Numeric Linux/Android user sandbox ID |
| **uRPF** | Unicast Reverse Path Forwarding | Router anti-spoofing check backing BCP 38 |
| **URL** | Uniform Resource Locator | Web address pointing to a resource |
| **USB** | Universal Serial Bus | External peripheral port (baiting/rubber ducky vector) |
| **VA** | Vulnerability Assessment | Broad discovery & ranking of security weaknesses |
| **VLAN** | Virtual Local Area Network | Logical Layer 2 network segmentation |
| **VoIP** | Voice over Internet Protocol | Digital phone calls carried over IP networks |
| **VPN** | Virtual Private Network | Encrypted tunnel over untrusted networks |
| **WAF** | Web Application Firewall | Layer 7 HTTP filter protecting web apps |
| **WebDAV** | Web Distributed Authoring & Versioning | HTTP extension enabling remote file editing |
| **WEP** | Wired Equivalent Privacy | Obsolete broken Wi-Fi cipher (24-bit IV) |
| **WORM** | Write-Once-Read-Many | Immutable tamper-proof log/backup storage |
| **WPA / WPA2 / WPA3** | Wi-Fi Protected Access (v1–v3) | Wi-Fi security generations (`WPA3` uses SAE!) |
| **WPS** | Wi-Fi Protected Setup | PIN pairing feature weak to brute-force attacks |
| **XSS** | Cross-Site Scripting | Injecting untrusted JavaScript into victim browsers |

---

## 10. Quick Revision Sheet

> Read this 10-line block right before entering the exam room!

1. **88 of 125 questions (70.4%)** = **Network (30) + Recon (21) + System (19) + Web (18)**.
2. **Always first:** Written **RoE/authorization** before touching *any* host; stop if out-of-scope!
3. **Layer 2 fixes:** **Port Security** stops MAC flooding → **DHCP Snooping** stops rogue DHCP *and* feeds **DAI** to stop ARP poisoning.
4. **DDoS matches:** Smurf = ICMP • Fraggle = UDP • SYN Flood → SYN Cookies • Amplification → **BCP 38 / uRPF** • Slowloris = Layer 7 partial headers → reverse proxy buffering.
5. **Session & Auth:** **Session Fixation** → regenerate Session ID on login • Cookie flags = **`HttpOnly` + `Secure` + `SameSite`** • FIDO2/WebAuthn = phishing-resistant MFA • Email = **SPF + DKIM + DMARC (`p=reject`)**.
6. **Nmap & Enum:** `-sT` Connect (logged), `-sS` SYN (half-open), `-sF/-sN/-sX` (no reply open|filtered, `RST` closed; Windows replies `RST` to all), `-sA` (firewall map), `-sI` (Idle/Zombie, `closed|filtered`), TTL `64/128/255`.
7. **System & Malware:** `Risk = T × V × I` • `CVSS` Base (constant) vs Temporal (time) vs Environmental (org) • Salts defeat Rainbow Tables • **Virus** needs host/click; **Worm** self-spreads; **Trojan** disguises; **Fileless** = RAM + LOLBins • **`3-2-1-1-0`** backups • Event **`1102`** = log cleared.
8. **Web & SQLi:** `XSS` = browser JS (`Output Encoding + CSP`) • `CSRF` = forged cookie action (`Token + SameSite`) • `SSRF` = server calls internal (`Allowlist + IMDSv2`) • `SQLi` = **Prepared Statements / Parameterized Queries** • Burp: Sniper, Battering Ram, Pitchfork, **Cluster Bomb**.
9. **Mobile / IoT / OT / Wi-Fi:** Android `.apk`/Keystore/Root vs iOS `.ipa`/SEP/Jailbreak • **OT = Availability & Safety first!** (`Purdue L3.5 IDMZ` + Data Diode + passive IDS) • `MQTT 1883/8883` • `Modbus 502` • `WEP` 24-bit IV • `WPA3 SAE` • `802.11w PMF`.
10. **Cloud & Crypto:** Provider secures **OF** cloud; customer owns **data & IAM** always • **CSPM** (config) vs **CWPP** (runtime) vs **CIEM** (IAM) • Encrypt = **Receiver PUBLIC** key; Sign = **Sender PRIVATE** key • **AES-256-GCM** • **Argon2id** • **TLS 1.3** • **ML-KEM / ML-DSA** (PQC).

---

## 11. Practice Examination Questions

> **Instructions:** Treat this like a mini-mock exam. Answer **all 30 questions** on paper first (*no answers appear next to the questions!*). When finished, scroll to the **[Complete Answer Key and Detailed Option-by-Option Explanations](#complete-answer-key-and-detailed-option-by-option-explanations)** at the very end to check why each choice is right or wrong.

---

### Part A — 20 Multiple-Choice Questions (Weighted Across All 9 Exam Sections)

**Q1.** *(Network & Perimeter Hacking — Sniffing)* On a managed Ethernet switch, an attacker sends thousands of frames with random source Media Access Control (MAC) addresses until the switch begins broadcasting traffic to every port. Which switch feature directly prevents this attack?
- A) HTTP Strict Transport Security (HSTS)
- B) Port Security (`switchport port-security`)
- C) Domain Name System Security Extensions (DNSSEC)
- D) Server Name Indication (SNI)

**Q2.** *(Network & Perimeter Hacking — Sniffing)* A network engineer plans to deploy Dynamic ARP Inspection (DAI) across user access switches. Which prerequisite feature must be configured first so DAI can validate Address Resolution Protocol (ARP) packets against a trusted binding table?
- A) Spanning Tree PortFast
- B) Dynamic Host Configuration Protocol (DHCP) Snooping
- C) Telnet Remote Management
- D) Routing Information Protocol (RIP)

**Q3.** *(Network & Perimeter Hacking — Social Engineering)* Which email authentication Domain Name System (DNS) record specifies a domain's enforcement policy (`none`, `quarantine`, or `reject`) when Sender Policy Framework (SPF) and DomainKeys Identified Mail (DKIM) alignment fail?
- A) Pointer (`PTR`)
- B) Certification Authority Authorization (`CAA`)
- C) Domain-based Message Authentication, Reporting & Conformance (`DMARC`)
- D) Canonical Name (`CNAME`)

**Q4.** *(Network & Perimeter Hacking — Denial-of-Service)* Which Denial-of-Service (DoS) mitigation operates on **server operating systems** to prevent Transmission Control Block (TCB) queue exhaustion during a Transmission Control Protocol (TCP) SYN flood without storing half-open state?
- A) SYN Cookies
- B) Disabling Address Space Layout Randomization (ASLR)
- C) Increasing DNS Time To Live (TTL)
- D) Enabling `monlist` in Network Time Protocol (NTP)

**Q5.** *(Network & Perimeter Hacking — Denial-of-Service)* Which attack uses forged **User Datagram Protocol (UDP)** packets sent to a network broadcast address to overwhelm a victim with replies?
- A) Smurf attack
- B) Fraggle attack
- C) Land attack
- D) Slowloris attack

**Q6.** *(Network & Perimeter Hacking — Session Hijacking)* Which HTTP cookie attribute specifically prevents client-side JavaScript (`document.cookie`) from reading a session token during a Cross-Site Scripting (XSS) attack?
- A) `Domain`
- B) `Max-Age`
- C) `HttpOnly`
- D) `Path`

**Q7.** *(Network & Perimeter Hacking — Evading IDS/Firewalls)* Which **Intrusion Detection System (IDS)** approach is best able to detect previously unknown (*zero-day*) attacks, even though it typically generates more false positives?
- A) Signature-based detection
- B) Anomaly-based detection
- C) Static file-hash lookup
- D) Disabled packet inspection

**Q8.** *(Reconnaissance Techniques — Footprinting)* When inspecting a suspicious email's full headers to identify the originating mail server's IP address, in which order should an analyst read the `Received:` header lines?
- A) Top to bottom (newest first)
- B) Alphabetically by hostname
- C) Bottom to top (oldest originating hop first)
- D) Only the `Subject:` and `From:` lines matter

**Q9.** *(Reconnaissance Techniques — Footprinting)* Which DNS record type is queried specifically during a **reverse lookup** to resolve an IPv4 address back into a domain hostname?
- A) `MX`
- B) `TXT`
- C) `PTR`
- D) `SRV`

**Q10.** *(Reconnaissance Techniques — Scanning)* During an Nmap `ACK` scan (`-sA`), what is the scanner primarily trying to determine?
- A) Exact operating system kernel build number
- B) Whether target ports are filtered or unfiltered by a firewall ruleset
- C) Database administrator passwords
- D) Active DNS zone transfer keys

**Q11.** *(Reconnaissance Techniques — Scanning)* An analyst observes a Time To Live (TTL) value of `118` inside an Internet Control Message Protocol (ICMP) reply on a typical corporate network. Based on standard default initial TTL values, which operating system family is the target *most likely* running?
- A) Linux (default TTL `64`)
- B) Microsoft Windows (default TTL `128`)
- C) Cisco IOS (default TTL `255`)
- D) Solaris SPARC (default TTL `254`)

**Q12.** *(Reconnaissance Techniques — Enumeration)* Which port and protocol combination is exploited when an auditor dumps an internal network device's Management Information Base (MIB) tree using a weak legacy `public` community string?
- A) TCP `445` — Server Message Block (SMB)
- B) UDP `161` — Simple Network Management Protocol (SNMP)
- C) TCP `389` — Lightweight Directory Access Protocol (LDAP)
- D) UDP `123` — Network Time Protocol (NTP)

**Q13.** *(System Hacking Phases — Vulnerability Analysis)* Which Common Vulnerability Scoring System (CVSS) metric group represents intrinsic technical properties of a vulnerability that stay constant across time and across all organizations?
- A) Base metrics
- B) Temporal / Threat metrics
- C) Environmental metrics
- D) Asset billing tags

**Q14.** *(System Hacking Phases — System Hacking)* Which defense completely neutralizes precomputed **rainbow tables** by guaranteeing that two users with the identical password produce completely different stored hashes?
- A) Storing passwords in Base64
- B) Adding a unique per-user random cryptographic **salt**
- C) Removing uppercase letters from passwords
- D) Shortening passwords to 6 characters

**Q15.** *(System Hacking Phases — Malware Threats)* Which type of Windows security event ID immediately warns a Security Operations Center (SOC) that the Windows Security Audit Log was cleared?
- A) `4624`
- B) `4625`
- C) `1102`
- D) `7045`

**Q16.** *(Web Application Hacking — Web Apps)* Which Burp Suite Intruder attack type pairs **two or more independent payload lists row by row** (first item of list 1 with first item of list 2, second with second, etc.)?
- A) Sniper
- B) Battering Ram
- C) Pitchfork
- D) Cluster Bomb

**Q17.** *(Web Application Hacking — SQL Injection)* Which defense is universally recognized as the **primary, root-cause remediation** against Structured Query Language Injection (SQLi)?
- A) Hiding error pages behind HTTP `200 OK`
- B) Parameterized queries (prepared statements with bound parameters)
- C) Stripping quotes with a simple client-side JavaScript filter
- D) Switching the database port from `3306` to `3307`

**Q18.** *(Mobile, IoT, and OT Hacking)* Which lightweight publish/subscribe Internet of Things (IoT) protocol defaults to **TCP `1883`** without encryption and **TCP `8883`** when wrapped in Transport Layer Security (TLS)?
- A) Modbus TCP
- B) Message Queuing Telemetry Transport (MQTT)
- C) Building Automation and Control Networks (BACnet)
- D) Simple Mail Transfer Protocol (SMTP)

**Q19.** *(Cloud Computing)* Which cloud security tool category continuously scans cloud configurations (for example, public storage buckets, open security groups, and baseline compliance drift)?
- A) Cloud Security Posture Management (CSPM)
- B) Content Delivery Network (CDN)
- C) Dynamic Host Configuration Protocol (DHCP)
- D) Hardware Security Module (HSM)

**Q20.** *(Cryptography)* Which symmetric block cipher mode is considered **insecure** because identical plaintext blocks encrypt into identical ciphertext blocks, leaking recognizable data patterns?
- A) Galois/Counter Mode (GCM)
- B) Counter Mode (CTR)
- C) Electronic Codebook (ECB)
- D) Authenticated Encryption with Associated Data (AEAD)

---

### Part B — 5 Scenario-Based Questions

**Q21.** *(Legal Scope & Ethics Scenario)* An authorized penetration testing team holds a signed Statement of Work (SOW) permitting testing strictly against `203.0.113.10–203.0.113.50`. While inspecting a misconfigured web portal, they discover a VPN route reaching an unapproved payroll subnet (`198.51.100.0/24`). What should the team do **FIRST**?
- A) Perform a quick Nmap SYN scan of `198.51.100.0/24` to confirm whether it belongs to the client
- B) Stop interacting with the payroll subnet immediately and notify the client sponsor in writing
- C) Extract sample payroll filenames solely as proof of high risk for the final report
- D) Post a warning about the exposed route on a public cybersecurity forum

**Q22.** *(Deepfake / Business Email Compromise Scenario)* A finance analyst receives an urgent video call that looks and sounds exactly like the Chief Financial Officer (CFO), ordering an immediate off-cycle wire transfer to a new bank account before market close. What control offers the strongest protection against this Artificial Intelligence (AI)-driven attack?
- A) Trusting the call because both video and voice appear realistic
- B) Checking that the accompanying email subject line uses proper grammar
- C) Independent out-of-band callback verification using a pre-approved internal directory number plus dual-person transfer approval
- D) Changing the corporate Wi-Fi passphrase to Wi-Fi Protected Access 3 (WPA3)

**Q23.** *(Cloud SSRF Scenario)* A cloud web application lets users enter a URL so the backend server fetches a thumbnail preview. An attacker notices the application can reach the internal link-local address `169.254.169.254` and retrieve temporary role credentials. Which combination of controls BEST closes this vulnerability?
- A) Base64-encoding the input URL in the browser before submitting
- B) Enforcing AWS Instance Metadata Service v2 (IMDSv2) plus strict server-side outbound URL/IP allowlisting
- C) Adding an `X-Frame-Options: DENY` response header
- D) Disabling Hypertext Transfer Protocol Strict Transport Security (HSTS)

**Q24.** *(Operational Technology / Safety Scenario)* A newly hired security analyst wants to run an aggressive Nmap `-T4 -A` full-port vulnerability scan directly against live Programmable Logic Controllers (PLCs) on a water-treatment plant's Level 1 control network during peak operations. Why must the Operational Technology (OT) lead block this plan?
- A) PLCs cannot transmit Ethernet packets
- B) Active aggressive scanning can crash fragile legacy PLCs and disrupt physical safety and availability; passive monitoring must be used instead
- C) Water plants prioritize Confidentiality strictly above Availability and Safety
- D) Nmap only operates over Bluetooth Low Energy (BLE)

**Q25.** *(Incident Response & Backup Scenario)* A hospital is designing backups to survive modern double-extortion ransomware. Leadership proposes copying nightly backups onto an always-mounted shared network drive mapped as `Z:` on every workstation. What is the critical flaw, and which standard rule fixes it?
- A) Mapped drives cannot store files larger than 100 MB; switch to FTP
- B) Ransomware running on a user host will encrypt always-mounted writable shares; adopt **`3-2-1-1-0`** including an **immutable/offline air-gapped** backup copy tested for zero restore errors
- C) Rename the drive letter from `Z:` to `B:` so malware cannot find it
- D) Disable Transport Layer Security (TLS) on the backup server to speed up restores

---

### Part C — 5 Concept-Differentiation Questions

**Q26.** *(IDS vs. IPS)* What is the fundamental operational difference between a passive **Intrusion Detection System (IDS)** and an **Intrusion Prevention System (IPS)**?
- A) An IDS inspects only Wireless Local Area Networks (WLANs), while an IPS inspects only databases
- B) An IDS sits out-of-band on a mirrored copy and **alerts only**, whereas an IPS sits **inline** and can **actively drop/block** malicious traffic
- C) An IPS cannot use signature-based detection rules
- D) An IDS encrypts user passwords, while an IPS signs X.509 certificates

**Q27.** *(Tailgating vs. Piggybacking)* An authorized employee carrying no laptop politely holds the restricted data-center door open for a stranger holding two heavy boxes without verifying the stranger's badge. How does CEH classify this incident?
- A) **Tailgating** — entering without the employee's knowledge or consent
- B) **Piggybacking** — entering with the authorized employee's unwitting consent
- C) **Dumpster Diving** — recovering discarded paper intelligence
- D) **Watering Hole** — poisoning a frequently visited external website

**Q28.** *(Virus vs. Worm vs. Trojan)* Which statement accurately differentiates a **worm** from a **virus** and a **Trojan**?
- A) A worm self-propagates autonomously across networks without needing a host file or user click; a virus attaches to a host file and requires execution; a Trojan disguises itself as useful software without self-replicating
- B) A Trojan self-replicates over TCP/UDP networks; a worm can only spread via email attachments
- C) A virus runs exclusively in Random Access Memory (RAM) on Linux servers
- D) There is no functional difference among all three terms

**Q29.** *(Symmetric Encryption vs. Digital Signature)* Alice sends Bob a confidential legal contract over an untrusted network and also needs Bob to prove the file came strictly from Alice and was untouched. Which key usage correctly achieves **both** confidentiality and digital signature verification?
- A) Encrypt with Alice's private key; sign with Bob's public key
- B) Encrypt using Bob's **public key** (or a random symmetric key wrapped with it); sign the document's hash with Alice's **private key**
- C) Encode with Base64; verify integrity with Message Digest 5 (MD5)
- D) Encrypt with Secure Hash Algorithm 256 (SHA-256); sign with Advanced Encryption Standard (AES)

**Q30.** *(False Positive vs. False Negative)* A security appliance silently fails to trigger *any* alert while an attacker actively exfiltrates customer records from a production server. What classification is this detection failure, and why is it considered the **most dangerous** error type?
- A) True Positive — confirms normal traffic accurately
- B) False Positive — creates harmless noisy tickets
- C) **False Negative** — represents a **missed real attack**, leaving the breach invisible and uncontained
- D) True Negative — indicates the firewall successfully blocked the packet

---

### Complete Answer Key and Detailed Option-by-Option Explanations

#### Part A Answers (Q1–Q20)

- **Q1 — Correct: `B` (Port Security).**
  - *Why B is right:* Port Security caps the maximum MAC addresses permitted on each switch port, preventing an attacker from overflowing the Content Addressable Memory (CAM) table and forcing fail-open hub broadcasting.
  - *Why others are wrong:* **A** (`HSTS`) enforces HTTPS in browsers (Layer 7); **C** (`DNSSEC`) signs DNS records; **D** (`SNI`) indicates a hostname during TLS handshakes.

- **Q2 — Correct: `B` (DHCP Snooping).**
  - *Why B is right:* DAI compares every incoming ARP packet against the trusted IP-to-MAC-to-port binding table dynamically built by **DHCP Snooping** (plus static ACLs for static hosts).
  - *Why others are wrong:* **A** (`PortFast`) speeds up host link-up in Spanning Tree; **C** (`Telnet`) is an insecure remote CLI; **D** (`RIP`) is a legacy routing protocol unrelated to Layer 2 ARP validation.

- **Q3 — Correct: `C` (`DMARC`).**
  - *Why C is right:* DMARC adds alignment rules, enforcement policies (`p=none/quarantine/reject`), and reporting on top of SPF and DKIM.
  - *Why others are wrong:* **A** (`PTR`) handles reverse IP-to-name lookups; **B** (`CAA`) restricts which Certificate Authorities may issue TLS certificates; **D** (`CNAME`) creates DNS hostname aliases.

- **Q4 — Correct: `A` (SYN Cookies).**
  - *Why A is right:* SYN Cookies encode half-open state cryptographically inside the server's TCP Initial Sequence Number (ISN), eliminating TCB table memory allocation until the client completes the final `ACK`.
  - *Why others are wrong:* **B** weakens memory-corruption protection; **C** extends DNS cache lifetime; **D** (`monlist`) actually *enables* a severe NTP amplification DoS vulnerability!

- **Q5 — Correct: `B` (Fraggle attack).**
  - *Why B is right:* A Fraggle attack sends spoofed **UDP** echo/chargen packets to a directed broadcast address so hosts flood the victim.
  - *Why others are wrong:* **A** (`Smurf`) uses **ICMP** echo requests instead of UDP; **C** (`Land`) sets source IP/port equal to destination IP/port; **D** (`Slowloris`) is a Layer 7 incomplete HTTP header attack.

- **Q6 — Correct: `C` (`HttpOnly`).**
  - *Why C is right:* `HttpOnly` instructs browsers to attach the cookie to HTTP requests while completely hiding it from JavaScript APIs like `document.cookie`.
  - *Why others are wrong:* **A** (`Domain`), **B** (`Max-Age`), and **D** (`Path`) control cookie scope and lifetime but *still* allow JavaScript access unless `HttpOnly` is set.

- **Q7 — Correct: `B` (Anomaly-based detection).**
  - *Why B is right:* Anomaly/behavioral models compare live traffic against a learned baseline of "normal," allowing them to flag novel zero-day deviations—at the cost of higher false positives.
  - *Why others are wrong:* **A** (`Signature-based`) misses unknown zero-days because no pattern exists yet; **C** (static hash) catches only previously known files; **D** disables protection entirely.

- **Q8 — Correct: `C` (Bottom to top).**
  - *Why C is right:* Each mail relay *prepends* a new `Received:` header at the **top**, so the **bottom-most** entry represents the earliest originating hop (while keeping in mind attackers may try forging pre-added bottom lines before hitting trusted servers).
  - *Why others are wrong:* **A** starts at the final receiving server; **B** scrambles chronology; **D** (`From:`/`Subject:`) are trivial to spoof without checking `Received:` and SPF/DKIM/DMARC.

- **Q9 — Correct: `C` (`PTR`).**
  - *Why C is right:* Pointer (`PTR`) records reside under `in-addr.arpa` / `ip6.arpa` zones specifically for IP-to-hostname reverse lookups.
  - *Why others are wrong:* **A** (`MX`) identifies mail exchangers; **B** (`TXT`) stores arbitrary text like SPF/DMARC; **D** (`SRV`) specifies service hosts and ports.

- **Q10 — Correct: `B` (Filtered vs. unfiltered firewall rulesets).**
  - *Why B is right:* An `ACK` scan (`-sA`) never reports `open`; it returns `RST` (`unfiltered`) when traffic passes through or nothing/ICMP error (`filtered`) when blocked—mapping stateful/stateless firewall rules!
  - *Why others are wrong:* **A** uses OS fingerprinting (`-O`); **C** is password auditing/credential testing; **D** uses DNS `AXFR`.

- **Q11 — Correct: `B` (Microsoft Windows, default TTL `128`).**
  - *Why B is right:* `118` is just 10 hops below Windows' default initial TTL of **`128`** (each router subtracts `1`).
  - *Why others are wrong:* **A** (`64`) is already *lower* than `118` (TTL only decreases in transit!); **C** (`255`) and **D** (`254`) would imply ~136 router hops, which does not occur in normal Internet paths.

- **Q12 — Correct: `B` (UDP `161` — SNMP).**
  - *Why B is right:* SNMP queries run on UDP `161` (traps on `162`) and read MIB/OID trees using legacy v1/v2c community strings like `public`.
  - *Why others are wrong:* **A** (`SMB 445`) shares files/RPC; **C** (`LDAP 389`) queries directory services; **D** (`NTP 123`) synchronizes clocks.

- **Q13 — Correct: `A` (Base metrics).**
  - *Why A is right:* CVSS Base metrics capture inherent technical flaw attributes (such as Attack Vector and Impact) that stay constant across time and environments.
  - *Why others are wrong:* **B** (`Temporal/Threat`) changes as exploits or patches evolve; **C** (`Environmental`) varies per organization; **D** is not a CVSS metric group.

- **Q14 — Correct: `B` (Unique per-user random cryptographic salt).**
  - *Why B is right:* Appending a unique random salt per account before hashing guarantees precomputed rainbow tables no longer match stored hashes.
  - *Why others are wrong:* **A** (`Base64`) is trivially reversible encoding, not hashing; **C** and **D** drastically *weaken* password entropy, making cracking faster.

- **Q15 — Correct: `C` (`1102`).**
  - *Why C is right:* Windows Security Event ID **`1102`** logs specifically that the audit log was cleared—a classic covering-tracks alert.
  - *Why others are wrong:* **A** (`4624`) is successful logon; **B** (`4625`) is failed logon; **D** (`7045`) is new Windows service installed (System log).

- **Q16 — Correct: `C` (Pitchfork).**
  - *Why C is right:* Pitchfork iterates multiple payload sets **in parallel row-by-row** (`item 1 + item 1`, `item 2 + item 2`).
  - *Why others are wrong:* **A** (`Sniper`) uses 1 payload set one slot at a time; **B** (`Battering Ram`) puts the same payload in all slots simultaneously; **D** (`Cluster Bomb`) computes *every* `N × M` combination (Cartesian product).

- **Q17 — Correct: `B` (Parameterized queries / prepared statements).**
  - *Why B is right:* Bound parameters strictly separate SQL command structure from untrusted data at the protocol/driver level so user text can never change query syntax.
  - *Why others are wrong:* **A** hides symptoms without fixing the bug; **C** (client-side JS) is trivially bypassed by sending HTTP requests directly; **D** (port change) is security through obscurity.

- **Q18 — Correct: `B` (MQTT).**
  - *Why B is right:* MQTT defaults to plaintext TCP `1883` and TLS-encrypted `MQTTS` on TCP `8883`.
  - *Why others are wrong:* **A** (`Modbus TCP`) uses port `502`; **C** (`BACnet`) uses UDP `47808`; **D** (`SMTP`) uses `25/465/587`.

- **Q19 — Correct: `A` (CSPM).**
  - *Why A is right:* CSPM continuously inspects cloud control-plane settings for misconfigurations such as public buckets, overly open firewall rules, and CIS benchmark drift.
  - *Why others are wrong:* **B** (`CDN`) caches/delivers content and absorbs DDoS; **C** (`DHCP`) assigns IPs; **D** (`HSM`) safeguards cryptographic keys in hardware.

- **Q20 — Correct: `C` (ECB — Electronic Codebook).**
  - *Why C is right:* ECB encrypts identical plaintext blocks independently with the same key into identical ciphertext blocks—famously leaking visual outlines in encrypted bitmaps!
  - *Why others are wrong:* **A** (`GCM`) and **D** (`AEAD`) represent modern authenticated encryption standards; **B** (`CTR`) turns a block cipher into a unique-nonce stream cipher preventing repeated blocks.

#### Part B Answers (Q21–Q25)

- **Q21 — Correct: `B` (Stop immediately and notify sponsor in writing).**
  - *Why B is right:* Any host outside the signed SOW/RoE is **legally unauthorized**. Pausing immediately and requesting written guidance preserves legality and ethics.
  - *Why others are wrong:* **A** and **C** actively touch out-of-scope systems without permission (still unauthorized!); **D** publicly leaks sensitive internal architecture and violates confidentiality/NDA terms.

- **Q22 — Correct: `C` (Out-of-band callback + dual approval).**
  - *Why C is right:* Generative AI deepfakes defeat audio/video appearance checks; verifying via an **independent trusted directory number** plus **two-person approval** breaks the social-engineering chain.
  - *Why others are wrong:* **A** and **B** fail completely against modern AI clones and flawless LLM prose; **D** (`WPA3`) protects wireless links, not voice/video fraud.

- **Q23 — Correct: `B` (IMDSv2 + strict outbound allowlisting).**
  - *Why B is right:* IMDSv2 enforces a custom HTTP `PUT` session token and hop limit that simple SSRF GET calls cannot supply, while outbound allowlists block internal/link-local destinations completely.
  - *Why others are wrong:* **A** (client encoding) does not stop server-side requests; **C** (`X-Frame-Options`) stops clickjacking; **D** (disabling HSTS) weakens transport security!

- **Q24 — Correct: `B` (Active scanning can crash legacy PLCs; use passive monitoring).**
  - *Why B is right:* OT prioritizes **Availability & physical Safety** first (`AIC`). Legacy PLCs often have fragile TCP stacks that freeze during aggressive active scans.
  - *Why others are wrong:* **A** and **D** are factually false (PLCs use Ethernet/TCP protocols like Modbus TCP; Nmap scans IP networks, not BLE); **C** reverses IT vs. OT priorities.

- **Q25 — Correct: `B` (Ransomware encrypts mounted writable shares → `3-2-1-1-0` immutable/offline backup).**
  - *Why B is right:* Any writable backup drive reachable from an infected host will be encrypted alongside primary data. An **immutable/offline air-gapped copy** verified with zero restore errors ensures recovery without paying ransom.
  - *Why others are wrong:* **A** and **C** are factually ineffective (drive size isn't the risk, and renaming drive letters won't fool malware enumerating mounts); **D** exposes backup traffic in plaintext!

#### Part C Answers (Q26–Q30)

- **Q26 — Correct: `B` (IDS alerts passively; IPS sits inline and blocks).**
  - *Why B is right:* Placement and action define the difference: passive mirror + alert = **IDS**; inline path + active drop/block = **IPS**.
  - *Why others are wrong:* **A**, **C**, and **D** invent inaccurate limitations/roles (both IDS and IPS use signatures/anomalies on general network traffic, and neither performs password encryption or X.509 signing).

- **Q27 — Correct: `B` (Piggybacking).**
  - *Why B is right:* Because the employee *actively held the door open* (unwitting consent), CEH defines this as **piggybacking**.
  - *Why others are wrong:* **A** (`Tailgating`) happens *without* the employee knowing or consenting; **C** searches trash; **D** compromises a website visited by targets.

- **Q28 — Correct: `A` (Worm self-propagates; virus needs host+click; Trojan disguises).**
  - *Why A is right:* This states the exact textbook CEH distinction across all three classic malware families.
  - *Why others are wrong:* **B** swaps roles inaccurately (Trojans do *not* self-replicate!); **C** confuses viruses with fileless malware; **D** ignores core classification differences.

- **Q29 — Correct: `B` (Encrypt with Bob's public key; sign hash with Alice's private key).**
  - *Why B is right:* Only Bob holds Bob's private key to decrypt (**Confidentiality**). Only Alice holds Alice's private key to create the signature anyone can verify with Alice's public key (**Authenticity, Integrity, Non-Repudiation**).
  - *Why others are wrong:* **A** reverses every key (anyone with Alice's public key could read the contract!); **C** confuses encoding (`Base64`) and broken hashing (`MD5`) with encryption/signatures; **D** confuses hashing (`SHA-256`) with symmetric encryption (`AES`).

- **Q30 — Correct: `C` (False Negative — missed real attack).**
  - *Why C is right:* A **False Negative** occurs when a real attack happens (`Positive`) yet the tool reports nothing (`Negative`)—the most dangerous error because defenders remain blind during an active breach!
  - *Why others are wrong:* **A** (`True Positive`) means the alert *did* fire on a real attack; **B** (`False Positive`) is an alert on benign traffic (annoying, not blind); **D** (`True Negative`) means normal traffic correctly generated no alert.

---

<div align="center">

**Congratulations on completing the full CEH v13 Master Lesson!**  
**[🏠 CEH v13 Hub](./README.md) • [🎯 Additional 50 Mock Questions](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [🚀 Review Module 01](./Module%2001/README.md) • [🗺️ Cyber-Blog Root](../README.md)**

*Want a deep-dive 11-section standalone textbook for one specific module (e.g., Module 08 Sniffing or Module 15 SQL Injection)? Just ask!*

</div>
