<div align="center">

# ⭐ CEH v13 — Module 18: Important & Commonly Tested Questions
### IoT & OT Hacking • High-Yield Blueprint Concepts • Exam Traps • Quick Checklist

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 7 — Mobile Platform, IoT, and OT Hacking (`12 / 125 questions` • `9.6%` • Medium Priority)**, shared across Modules 17–18. Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **IT vs. OT Priority** | IT = **`CIA`** (Confidentiality first) • OT = **`AIC`** (**Availability & Safety first!**) |
| **Purdue Model** | `L0` Physical → `L1` PLC/RTU/SIS → `L2` HMI → `L3` SCADA → **`L3.5 IDMZ`** → `L4` Biz → `L5` IT |
| **Data Diode** | Physical **one-way hardware** boundary exporting OT data safely |
| **`MQTT` / `MQTTS`** | IoT pub/sub — **`TCP 1883`** (plain) / **`TCP 8883`** (TLS) |
| **`CoAP` / `CoAPS`** | Constrained UDP IoT — **`UDP 5683`** / **`5684`** (DTLS) |
| **`Modbus TCP`** | **`TCP 502`** — *zero built-in authentication or encryption* |
| **`DNP3` / `S7comm` / `BACnet`** | `TCP 20000` (utilities) • `TCP 102` (Siemens PLC) • `UDP 47808` (HVAC) |
| **`OPC UA`** | **`TCP 4840`** — modern encrypted/authenticated OT standard |
| **Hardware Debug Pins** | **`UART`** (serial), **`JTAG` / `SWD`** (chip debug), **`SPI/I2C`** (flash) |
| **Secure Firmware** | Cryptographically **signed Secure Boot** + authenticated OTA updates |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **Why do OT/ICS security teams prioritize Availability & Safety over Confidentiality?**  
   Physical outages or disrupted PLCs can endanger human life, power grids, or water supplies (`AIC` vs. `CIA`).
2. **Why should active Nmap scans rarely run on live Level 1 OT networks?**  
   Fragile legacy controllers can freeze or reboot under unexpected probe packets—use **passive OT IDS monitoring**.
3. **What sits at Purdue Model Level 3.5?**  
   The **Industrial DMZ (IDMZ)** — jump hosts, patch staging, and historian mirrors preventing direct IT-to-OT links.
4. **How does a unidirectional data diode beat a normal firewall?**  
   Hardware enforces strict **one-way data flow physically**, removing bidirectional rule misconfiguration risk.
5. **What ports does MQTT use?**  
   **`TCP 1883`** (plaintext default) and **`TCP 8883`** (MQTTS with TLS).
6. **Why is Modbus TCP (`502`) dangerous on flat networks?**  
   It has **no native authentication or encryption**—anyone reaching port `502` can send commands.
7. **Which modern OT protocol builds encryption and authentication in?**  
   **OPC UA (`TCP 4840`)**.
8. **What is the #1 OWASP IoT Top 10 flaw?**  
   Weak, guessable, or **hardcoded default passwords**.
9. **Compare PLC vs. HMI vs. SIS.**  
   **PLC** executes control logic (`L1`); **HMI** shows operator screens (`L2`); **SIS** triggers emergency fail-safe shutdowns.
10. **What tool unpacks embedded firmware images for auditing?**  
    **`Binwalk`** (inspecting extracted filesystems, configs, and outdated components).
11. **How do vendors stop tampered firmware from running?**  
    **Signed Secure Boot** plus authenticated, encrypted OTA firmware updates.
12. **What key lesson did Stuxnet prove about "air gaps"?**  
    Physical separation alone is not foolproof—removable media and maintenance laptops can bridge air gaps.

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Running aggressive scans on live PLCs | Use **passive monitoring** & maintenance windows |
| Forgetting **Level 3.5 IDMZ** in Purdue Model | Always buffers IT (`L4`) from OT (`L3`) |
| Assuming Modbus TCP encrypts traffic | Zero built-in auth/encryption on `502` |
| Confusing `1883` with `8883` | `1883` = plain MQTT; **`8883`** = TLS MQTTS |
| Treating air gaps as 100% secure | Removable media & vendor access still require controls |

---

## 4. Must-Memorize Quick Checklist

- [ ] **OT Ports:** `102` (S7comm) • `502` (Modbus) • `4840` (OPC UA) • `20000` (DNP3) • `47808` (BACnet)
- [ ] **IoT Ports:** `1883/8883` (MQTT/S) • `5683/5684` (CoAP/S)
- [ ] **Hardware:** `UART`, `JTAG`, `SWD`, `SPI/I2C`, `Binwalk`, **Secure Boot**

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
