<div align="center">

# 🎯 CEH v13 — Module 18: IoT and OT Hacking Practice Examination
### 30 Original Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational questions** align with **CEH Exam Blueprint v5.0 — Domain 7: Mobile Platform, IoT, and OT Hacking (`12 / 125`, `9.6%`, Medium Priority, shared across Modules 17–18)**. Attempt every item before reading the conceptual review at the end. All example addresses use reserved **RFC 5737** ranges.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** What is the **top security priority** inside **Operational Technology (OT) / Industrial Control Systems (ICS)** environments?
- A) Secrecy of marketing brochures
- B) **Availability and physical human safety** (`AIC`)
- C) Maximizing active port-scan speeds
- D) Rotating wallpapers daily

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Cyber-physical safety makes continuous availability and human safety the primary goals in OT/ICS design.

</details>

**Q2.** Which lightweight IoT publish/subscribe protocol defaults to **TCP `1883`** unencrypted and **TCP `8883`** over TLS?
- A) Modbus TCP
- B) Message Queuing Telemetry Transport (`MQTT`)
- C) BACnet
- D) DNP3

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** MQTT uses TCP `1883` for plaintext pub/sub messaging and TCP `8883` when protected by TLS.

</details>

**Q3.** Which constrained UDP-based IoT protocol uses ports **`5683`** (plain) and **`5684`** (DTLS)?
- A) Constrained Application Protocol (`CoAP`)
- B) SSH
- C) SMTP
- D) LDAP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** CoAP serves constrained UDP IoT devices over `5683` (plain) and `5684` (DTLS).

</details>

**Q4.** Which classic industrial protocol operates on **TCP `502`** with **no native built-in authentication or encryption**?
- A) OPC UA
- B) Modbus TCP
- C) HTTPS
- D) SNMPv3

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Legacy Modbus TCP (`502`) assumes trusted networks and lacks native auth or encryption—requiring segmentation.

</details>

**Q5.** Which industrial protocol is widely deployed across electric power and water utilities on **TCP `20000`**?
- A) `DNP3` (Distributed Network Protocol 3)
- B) `FTP`
- C) `MQTT`
- D) `POP3`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** DNP3 (`20000`) powers utility SCADA telemetry and requires strict Purdue isolation and monitoring.

</details>

**Q6.** Which OT protocol is used primarily by **Siemens Programmable Logic Controllers (PLCs)** on **TCP `102`**?
- A) `S7comm`
- B) `Telnet`
- C) `NTP`
- D) `IMAP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Siemens S7 PLCs communicate via `S7comm` (`TCP 102`), necessitating zone separation and change control.

</details>

**Q7.** Which protocol automates **building HVAC, lighting, and access controls** over **UDP `47808`**?
- A) `BACnet`
- B) `SSH`
- C) `SMTP`
- D) `RDP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** BACnet (`UDP 47808`) runs building HVAC/lighting automation and should stay off general corporate LANs.

</details>

**Q8.** Which modern industrial interoperability protocol (`TCP 4840`) incorporates **native encryption and authentication**?
- A) `OPC UA`
- B) Legacy `Modbus TCP`
- C) Plaintext `Telnet`
- D) `TFTP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** OPC UA (`TCP 4840`) embeds modern cryptographic authentication and encryption for industrial data exchange.

</details>

**Q9.** In the **Purdue Model**, which buffer layer sits between Corporate IT (**Level 4**) and Site Operations (**Level 3**) so direct IT-to-OT traffic never crosses?
- A) Level 0
- B) Level 1
- C) **Level 3.5 — Industrial DMZ (IDMZ)**
- D) Level 5

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** The Level 3.5 IDMZ buffers enterprise IT from operations, eliminating direct unmediated IT-to-OT links.

</details>

**Q10.** Which Purdue level contains physical valves, motors, turbines, and sensors?
- A) Level 0
- B) Level 2
- C) Level 4
- D) Level 5

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Purdue Level 0 represents actual physical machinery, sensors, valves, and actuators.

</details>

**Q11.** Which hardware-enforced boundary device permits data to travel strictly in **one direction only** (e.g., OT Historian out to IT analytics)?
- A) Unidirectional **data diode**
- B) Open wireless repeater
- C) Unmanaged Ethernet hub
- D) Shared guest switch

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Hardware data diodes enforce one-way telemetry export physically so commands cannot return inward.

</details>

**Q12.** What is the top threat category commonly listed at **I1** in the **OWASP IoT Top 10**?
- A) Weak, guessable, or hardcoded default passwords
- B) Missing dark mode UI
- C) Excessive screen brightness
- D) Large favicon files

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Default, hardcoded, or weak credentials remain the leading recurring IoT exposure class.

</details>

**Q13.** Which hardware interface provides a **serial console (`TX/RX/GND`)** frequently inspected during authorized embedded-device audits?
- A) `UART` (Universal Asynchronous Receiver-Transmitter)
- B) `HDMI`
- C) `DisplayPort`
- D) `Bluetooth`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** UART exposes serial debug consoles useful for diagnostics—and risky when left open in production hardware.

</details>

**Q14.** Which chip-level hardware debug standard lets engineers step firmware and inspect embedded memory?
- A) `JTAG` (Joint Test Action Group) / `SWD`
- B) `SMTP`
- C) `DHCP`
- D) `BGP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** JTAG/SWD provide low-level processor debugging and firmware inspection paths on embedded boards.

</details>

**Q15.** Which tool extracts embedded filesystems and compressed images during authorized **firmware security reviews**?
- A) `Binwalk`
- B) `whois`
- C) `nslookup`
- D) `dig`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Binwalk unpacks embedded firmware images to audit bundled files, keys, and outdated libraries.

</details>

**Q16.** Which security control prevents IoT devices from booting unauthorized or tampered firmware?
- A) Cryptographically **signed Secure Boot** and authenticated OTA updates
- B) Disabling passwords
- C) Leaving JTAG debug pins open
- D) Using plaintext HTTP firmware pulls

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Cryptographic Secure Boot and signed updates ensure only trusted vendor firmware runs on edge devices.

</details>

**Q17.** What historical lesson did the **Stuxnet** incident highlight for air-gapped industrial facilities?
- A) Physical isolation alone is insufficient when removable media and unsegmented maintenance paths exist
- B) Printers never carry risks
- C) Air-gapped networks never need monitoring
- D) Encryption breaks all valves

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Removable media and maintenance tools can cross air gaps, proving isolation requires layered monitoring and hygiene.

</details>

**Q18.** What industrial component provides **emergency automated fail-safe shutdown** when operating limits are exceeded (targeted historically by TRITON/TRISIS)?
- A) Safety Instrumented System (`SIS`)
- B) Corporate blog server
- C) Guest Wi-Fi portal
- D) Office printer queue

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Safety Instrumented Systems trigger automatic protective shutdowns to prevent physical harm or catastrophic failure.

</details>

**Q19.** Which assessment method is preferred on live Level 1 OT networks to avoid crashing fragile legacy PLCs?
- A) **Passive OT network monitoring / IDS** (e.g., Zeek/Claroty/Nozomi)
- B) Aggressive `-T5` active port sweeps
- C) Repeated reboot loops
- D) Unscheduled firmware flashing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Passive mirrored inspection protects fragile controllers from aggressive probing downtime.

</details>

**Q20.** What does a **Human-Machine Interface (HMI)** provide at Purdue Level 2?
- A) Operator screens displaying live industrial status and controls
- B) External DNS zone hosting
- C) Employee email inbox
- D) Public mobile app store

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** HMIs visualize process data and give operators supervisory controls at Purdue Level 2.

</details>

---

## Part B — 5 Scenario-Based Questions

**Q21.** A factory deploys smart temperature sensors (`192.0.2.0/24`) publishing over plaintext `MQTT 1883` without logins or topic ACLs. Which hardening steps resolve the exposure?
- A) Upgrade to **`MQTTS (TCP 8883)` over TLS**, enforce unique client auth, and apply strict topic-level ACLs
- B) Rename the MQTT server hostname
- C) Open port `1883` to the public Internet
- D) Disable sensor firewalls

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Enforcing TLS (`8883`), client credentials, and topic ACLs eliminates plaintext MQTT sniffing and unauthorized publishing.

</details>

**Q22.** Business executives ask for real-time production metrics from an isolated power substation (`198.51.100.0/24`) without allowing corporate IT users to send control commands backward into PLCs. Which control meets both goals?
- A) Install a **unidirectional hardware data diode** exporting telemetry outward through Level 3.5 IDMZ
- B) Bridge the corporate LAN directly to Level 1
- C) Share PLC admin credentials via email
- D) Deploy a consumer Wi-Fi router

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** One-way hardware export satisfies reporting requirements with zero inbound command risk.

</details>

**Q23.** An engineer plans an aggressive Nmap full-port scan across live hospital/water-plant controllers during peak daytime demand. Why must management reject this schedule?
- A) Legacy PLCs can hang or crash under active probing, threatening physical safety and uptime; use **passive visibility** and planned maintenance windows
- B) PLCs run only on Bluetooth
- C) Nmap encrypts water pipes
- D) Hospitals prioritize secrecy over patient safety

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Safety-critical uptime dictates passive discovery and scheduled maintenance testing rather than daytime active scans.

</details>

**Q24.** An embedded camera manufacturer discovers attackers can dump firmware easily from exposed UART/JTAG headers and push unsigned updates. Which pair of hardware/software fixes applies?
- A) Disable/fuse debug headers in production builds and enforce **cryptographically signed Secure Boot & OTA updates**
- B) Paint debug pins blue
- C) Store default admin passwords inside code comments
- D) Serve firmware over plaintext HTTP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Locking hardware debug interfaces and enforcing signed boot/OTA updates blocks both physical extraction and tampered updates.

</details>

**Q25.** A corporate IT team needs remote vendor access to update an OT Engineering Workstation (`203.0.113.30`). Which architecture follows the Purdue Model securely?
- A) MFA-protected jump host staged inside the **Level 3.5 IDMZ** with strict time-bounded access and recording
- B) Direct port-forwarding from the public Internet to Level 1 PLC
- C) Unauthenticated RDP on TCP `3389`
- D) Shared default vendor password

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Staged IDMZ jump hosts with MFA, time limits, and logging preserve secure vendor maintenance without exposing Level 1 directly.

</details>

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How do **IT security priorities** differ from **OT/ICS security priorities**?
- A) IT puts **Confidentiality** first (`CIA`); OT puts **Availability and physical Safety** first (`AIC`)
- B) OT ignores uptime completely
- C) IT controls nuclear centrifuges directly
- D) Both share identical patch cycles and scan tolerance

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** IT protects data confidentiality first; OT protects physical safety and uninterrupted operations first.

</details>

**Q27.** How does a **PLC** differ from an **HMI**?
- A) A **PLC** executes direct physical control logic at Level 1; an **HMI** provides operator visualization screens at Level 2
- B) An HMI runs valves directly without PLCs
- C) A PLC hosts corporate email
- D) Both reside on Level 5 Internet edges

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** PLCs drive real-time physical logic; HMIs display status and controls to human operators.

</details>

**Q28.** How does **Modbus TCP** differ from **OPC UA**?
- A) Modbus TCP (`502`) lacks built-in authentication/encryption; OPC UA (`4840`) offers modern integrated security controls
- B) OPC UA runs plaintext exclusively
- C) Modbus TCP is a Wi-Fi standard
- D) Both require identical TLS certificates by default

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Built-in security separates modern OPC UA from unauthenticated legacy Modbus TCP.

</details>

**Q29.** How does **passive OT IDS monitoring** differ from **active vulnerability scanning**?
- A) Passive monitors mirrored traffic safely with zero probe packets; active sends packets that can disrupt fragile legacy controllers
- B) Active scanning sends zero traffic
- C) Passive monitoring flashes PLC firmware automatically
- D) Both carry identical downtime risk

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Zero-probe passive visibility avoids destabilizing legacy embedded stacks compared to active scanning.

</details>

**Q30.** How does a **data diode** differ from a standard **stateful firewall**?
- A) A data diode enforces **physical hardware one-way** flow; a firewall uses configurable software rules that could be misconfigured bi-directionally
- B) A firewall works only on fiber optics
- C) A data diode permits full two-way browsing
- D) Both are password-cracking suites

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Physical unidirectional enforcement eliminates software misconfiguration risks inherent in bidirectional firewalls.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[⬅️ Module 17 Exam](../Module%2017/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [➡️ Module 19 Exam](../Module%2019/PRACTICE_EXAM.md)**

</div>
