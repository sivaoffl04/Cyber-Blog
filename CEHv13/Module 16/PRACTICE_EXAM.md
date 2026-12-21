<div align="center">

# 🎯 CEH v13 — Module 16: Hacking Wireless Networks Practice Examination
### 30 Original Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational questions** align with **CEH Exam Blueprint v5.0 — Domain 6: Wireless Network Hacking (`6 / 125`, `4.8%`, Compact Priority)**. Attempt every item before reading the conceptual review at the end. All example addresses use reserved **RFC 5737** ranges.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** Which three channels in the **2.4 GHz Wi-Fi band** do **not overlap** in standard deployments?
- A) `1`, `2`, `3`
- B) `1`, `6`, `11`
- C) `3`, `7`, `11`
- D) `2`, `5`, `9`

**Q2.** Why was **Wired Equivalent Privacy (WEP)** fundamentally broken regardless of longer key lengths?
- A) It used a tiny `24-bit` Initialization Vector (IV) reused over RC4 in plaintext
- B) It required hardware smartcards on every laptop
- C) It ran exclusively on `60 GHz` links
- D) It enforced mandatory certificate pinning

**Q3.** Which temporary integrity protocol patched WEP in original **WPA** before being deprecated itself?
- A) AES-GCM
- B) Temporal Key Integrity Protocol (TKIP)
- C) Simultaneous Authentication of Equals (SAE)
- D) TLS 1.3

**Q4.** Which encryption scheme powers **WPA2-Personal**?
- A) RC4 with 24-bit IV
- B) AES-CCMP (Counter Mode with CBC-MAC Protocol)
- C) Plaintext Base64
- D) Unsalted MD5

**Q5.** Which handshake enhancement in **WPA3-Personal** defeats offline dictionary cracking against captured handshakes?
- A) Open unencrypted captive portals
- B) Simultaneous Authentication of Equals (SAE / Dragonfly)
- C) Shared WEP static keys
- D) Legacy WPS PIN pairing

**Q6.** Which IEEE 802.11 amendment cryptographically protects **management frames** (such as deauthentication and disassociation)?
- A) `802.11b`
- B) `802.11w` (Protected Management Frames / PMF)
- C) `802.1Q`
- D) `802.3af`

**Q7.** Which authentication framework secures **WPA2/WPA3-Enterprise** using unique per-user credentials or certificates rather than one shared passphrase?
- A) `IEEE 802.1X` with RADIUS and **EAP-TLS**
- B) Single shared PSK written on a whiteboard
- C) WEP Shared Key
- D) Legacy Telnet authentication

**Q8.** Which wireless standard introduces **Wi-Fi 6 / 6E** including `6 GHz` spectrum and OFDMA?
- A) `802.11a`
- B) `802.11b`
- C) `802.11ax`
- D) `802.11g`

**Q9.** What does **Opportunistic Wireless Encryption (OWE)** secure?
- A) Open public Wi-Fi hotspots without requiring users to share a passphrase
- B) Wired Ethernet switch trunks
- C) DNS zone transfers
- D) SQL database backups

**Q10.** Which wireless NIC mode captures **raw 802.11 frames** (including beacons and management traffic) without associating to an access point?
- A) Managed mode
- B) Monitor mode
- C) Airplane mode
- D) Power-save mode

**Q11.** What are the three core **IEEE 802.11 frame categories**?
- A) TCP, UDP, ICMP
- B) Management, Control, and Data
- C) Input, Output, Error
- D) Static, Dynamic, Hybrid

**Q12.** Why should **Wi-Fi Protected Setup (WPS)** PIN pairing be disabled on routers?
- A) It slows down DNS lookups
- B) Its split numeric PIN structure shrinks brute-force effort dramatically (roughly `11,000` effective attempts)
- C) It disables Ethernet ports
- D) It removes DHCP leases

**Q13.** Which attack sets up a **fake access point broadcasting the identical SSID** of a legitimate corporate or café network to lure users?
- A) Evil Twin
- B) MAC flooding
- C) Slowloris
- D) SQL Injection

**Q14.** Which wireless attack intercepts probe requests and impersonates **any** saved network name a client phone asks for?
- A) Karma / Mana attack
- B) DNSSEC signing
- C) Port security
- D) SYN cookie defense

**Q15.** What does the **KRACK** vulnerability conceptually affect in legacy WPA2 handshakes?
- A) Reusing encryption nonces via replayed handshake messages (mitigated by OS/device patches)
- B) Unshredded paper trash
- C) Hardcoded database keys
- D) Cloud S3 buckets

**Q16.** Which Bluetooth attack sends **unsolicited harmless messages/spam** to nearby discoverable devices?
- A) Bluejacking
- B) Bluesnarfing
- C) Bluebugging
- D) Smurfing

**Q17.** Which Bluetooth attack achieves **unauthorized data theft** (contacts, messages, files) from a vulnerable paired/discoverable device?
- A) Bluejacking
- B) Bluesnarfing
- C) Wardriving
- D) Tailgating

**Q18.** Which Bluetooth attack gains **full remote control** over phone functions (calls, commands, mic)?
- A) Bluejacking
- B) Bluesnarfing
- C) Bluebugging
- D) Quishing

**Q19.** What is **Wireless Intrusion Detection / Prevention System (WIDS / WIPS)** primarily deployed for?
- A) Detecting rogue APs, Evil Twins, and abnormal deauth storms continuously
- B) Compiling Java applications
- C) Scanning source code repositories
- D) Generating X.509 certificates

**Q20.** Why should corporate **guest Wi-Fi** sit on an isolated VLAN with **client isolation** enabled?
- A) To disable internet browsing
- B) To block visitors from reaching internal corporate servers or sniffing peer guest devices
- C) To weaken WPA3 encryption
- D) To remove DHCP entirely

---

## Part B — 5 Scenario-Based Questions

**Q21.** An employee reports their laptop repeatedly disconnects from office Wi-Fi (`192.0.2.0/24`) while a stronger unknown signal with the exact company SSID appears nearby. Which pair of controls best protects the organization?
- A) Mandatory `802.11w` PMF plus WIDS rogue/Evil Twin alerting and WPA3-Enterprise (`EAP-TLS`)
- B) Switch to WEP with hidden SSID only
- C) Enable WPS PIN pairing
- D) Remove authentication completely

**Q22.** A hospital operates **150** staff tablets on one shared WPA2-Personal passphrase that has not changed in three years after several staff departures. What upgrade fixes both revocation and offline cracking risk?
- A) Migrate to **WPA3-Enterprise (`802.1X` / RADIUS / `EAP-TLS`)** with per-device certificates
- B) Turn off wireless encryption
- C) Broadcast a second identical SSID
- D) Switch exclusively to channel `3`

**Q23.** A coffee shop wants customers to connect easily without typing passwords while still encrypting over-the-air traffic against passive sniffers. Which modern Wi-Fi standard provides this?
- A) OWE (Enhanced Open)
- B) Legacy WEP
- C) Unencrypted open Wi-Fi
- D) Disabled access points

**Q24.** An enterprise auditor checks a branch office (`198.51.100.0/24`) and finds an unauthorized consumer router plugged straight into a conference-room Ethernet jack. How is this device classified, and how is it prevented?
- A) Rogue Access Point — prevent with `802.1X` wired port NAC and periodic WIDS sweeps
- B) Honeypot — leave enabled permanently
- C) Hardware TAP — ignore alerts
- D) Load balancer — share its PSK

**Q25.** A small office places three `2.4 GHz` access points next to each other on channels `1`, `2`, and `3`, causing heavy interference. Which channel plan fixes co-channel overlap?
- A) Assign non-overlapping channels **`1`, `6`, and `11`** (or migrate clients to `5/6 GHz`)
- B) Put all three APs on channel `4`
- C) Disable all encryption
- D) Enable WPS

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How does a **Rogue AP** differ from an **Evil Twin**?
- A) A Rogue AP is an unauthorized device physically attached to the internal wired network; an Evil Twin mimics a legitimate SSID over radio to lure users
- B) Evil Twins only use Ethernet cables
- C) Rogue APs encrypt traffic with WPA3 automatically
- D) Both mean identical legitimate controllers

**Q27.** How does **WPA2-Personal** differ from **WPA3-Personal**?
- A) WPA2 uses a static PSK 4-way handshake vulnerable to offline dictionary cracking; WPA3 uses **SAE (Dragonfly)** with forward secrecy blocking offline guesses
- B) WPA3 uses WEP internally
- C) WPA2 mandates `EAP-TLS` certificates
- D) Both share identical handshake math

**Q28.** How does **managed mode** differ from **monitor mode** on a wireless card?
- A) Managed mode associates with one AP for normal traffic; monitor mode passively listens to raw 802.11 frames without joining any network
- B) Monitor mode disables reception
- C) Managed mode captures all neighboring SSIDs natively
- D) Both require wired Ethernet

**Q29.** How do **Bluejacking**, **Bluesnarfing**, and **Bluebugging** differ?
- A) Bluejacking sends unsolicited messages; Bluesnarfing steals data; Bluebugging takes remote device control
- B) All three mean physical USB theft
- C) Bluejacking gains root access; Bluebugging sends harmless emoji
- D) Bluesnarfing works only on Ethernet switches

**Q30.** Why does **hiding an SSID** fail compared to strong encryption (`WPA3`)?
- A) Hidden SSIDs still leak in probe requests/responses and provide zero confidentiality or authentication
- B) Hidden SSIDs enforce AES-256-GCM automatically
- C) Hiding an SSID blocks deauth attacks completely
- D) Hidden SSIDs activate `802.11w` PMF automatically

---

## Complete Answer Key and Detailed Explanations

- **Q1 — Conceptual Review:** Channels `1`, `6`, and `11` sit `25 MHz` apart in the `2.4 GHz` band, preventing adjacent spectral overlap.
- **Q2 — Conceptual Review:** Short `24-bit` initialization vectors repeat rapidly, leaking RC4 keystream reuse regardless of static key size.
- **Q3 — Conceptual Review:** TKIP served only as a transitional bridge for legacy hardware before AES-based WPA2 replaced it.
- **Q4 — Conceptual Review:** WPA2 replaced RC4/TKIP with strong AES-CCMP encryption for confidentiality and integrity.
- **Q5 — Conceptual Review:** SAE forces active online cryptographic interaction per guess and adds forward secrecy, neutralizing offline dictionary cracking.
- **Q6 — Conceptual Review:** `802.11w` PMF authenticates and protects management frames so spoofed disconnect storms are dropped.
- **Q7 — Conceptual Review:** Enterprise `802.1X` with RADIUS and `EAP-TLS` issues individual revocable certificates instead of one shared secret.
- **Q8 — Conceptual Review:** `802.11ax` defines Wi-Fi 6/6E with multi-user efficiency and optional `6 GHz` spectrum access.
- **Q9 — Conceptual Review:** OWE encrypts open wireless links automatically without needing a shared passphrase.
- **Q10 — Conceptual Review:** Monitor mode lets authorized auditors observe raw wireless frames without associating with an access point.
- **Q11 — Conceptual Review:** All IEEE 802.11 traffic separates cleanly into Management, Control, and Data frame classes.
- **Q12 — Conceptual Review:** Validating WPS PIN halves independently reduces brute-force complexity dramatically, making disablement best practice.
- **Q13 — Conceptual Review:** Evil Twin access points duplicate a trusted SSID to trick clients into connecting through attacker-controlled gear.
- **Q14 — Conceptual Review:** Karma/Mana variants reply affirmatively to client probe requests to spoof saved networks dynamically.
- **Q15 — Conceptual Review:** Replayed handshake steps caused key-reinstallation nonce reuse in unpatched WPA2 clients, resolved via vendor patches.
- **Q16 — Conceptual Review:** Bluejacking pushes unsolicited short messages without accessing stored data or device control.
- **Q17 — Conceptual Review:** Bluesnarfing escalates beyond messaging to exfiltrate contacts, calendars, or files from vulnerable Bluetooth endpoints.
- **Q18 — Conceptual Review:** Bluebugging grants interactive remote command control over vulnerable Bluetooth device services.
- **Q19 — Conceptual Review:** WIDS/WIPS monitor radio space continuously for rogue infrastructure, impersonations, and abnormal management frames.
- **Q20 — Conceptual Review:** Guest VLAN segmentation and client isolation contain untrusted devices away from corporate systems and fellow guests.
- **Q21 — Conceptual Review:** Combining mandatory PMF, WIDS detection, and certificate-based enterprise authentication counters both disconnects and impersonation.
- **Q22 — Conceptual Review:** Per-device certificates under `802.1X`/`EAP-TLS` enable instant individual revocation after staff turnover and defeat shared-PSK risk.
- **Q23 — Conceptual Review:** OWE protects open hotspot traffic against passive eavesdropping with zero user password friction.
- **Q24 — Conceptual Review:** Unauthorized LAN-connected APs bypass perimeter controls; wired NAC (`802.1X`) plus wireless sweeps detect and block them.
- **Q25 — Conceptual Review:** Spacing neighboring `2.4 GHz` APs across `1`, `6`, and `11` minimizes overlapping interference.
- **Q26 — Conceptual Review:** Physical LAN attachment defines a Rogue AP; deceptive SSID impersonation over RF defines an Evil Twin.
- **Q27 — Conceptual Review:** WPA3 replaces the offline-crackable PSK exchange with interactive forward-secret SAE authentication.
- **Q28 — Conceptual Review:** Normal client association uses managed mode; passive raw capture requires monitor mode.
- **Q29 — Conceptual Review:** Impact ascends from unsolicited spam (Bluejacking) to data theft (Bluesnarfing) to remote control (Bluebugging).
- **Q30 — Conceptual Review:** SSID suppression only obscures broadcast labels momentarily and never replaces real cryptographic authentication and encryption.

---

<div align="center">

**[⬅️ Module 15 Exam](../Module%2015/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [➡️ Module 17 Exam](../Module%2017/PRACTICE_EXAM.md)**

</div>
