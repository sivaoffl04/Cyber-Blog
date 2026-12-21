<div align="center">

# ⭐ CEH v13 — Module 16: Important & Commonly Tested Questions
### Hacking Wireless Networks • High-Yield Blueprint Concepts • Exam Traps • Quick Checklist

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 6 — Wireless Network Hacking (`6 / 125 questions` • `4.8%` • Compact Priority)**. Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **`2.4 GHz` Channels** | Non-overlapping: **`1`, `6`, `11`** |
| **Wi-Fi Generations** | `n` (Wi-Fi 4) • `ac` (Wi-Fi 5) • `ax` (Wi-Fi 6/6E) • `be` (Wi-Fi 7) |
| **3 Frame Types** | **Management** (Beacon/Probe/Auth/Deauth), **Control** (RTS/CTS/ACK), **Data** |
| **WEP Failure** | **RC4 + `24-bit IV`** reuse in plaintext → broken |
| **WPA → WPA2 → WPA3** | **TKIP** (legacy) → **AES-CCMP** → **SAE / Dragonfly** + Forward Secrecy |
| **WPA2/3-Enterprise** | **`802.1X` + RADIUS + `EAP-TLS`** (per-user certs, *never* legacy LEAP) |
| **`802.11w` (PMF)** | Protected Management Frames — stops spoofed **deauth** floods |
| **OWE** | Opportunistic Wireless Encryption for open public Wi-Fi |
| **Rogue AP vs. Evil Twin** | Unauthorized AP plugged into LAN vs. fake SSID clone over RF |
| **Bluetooth Attacks** | **Bluejacking** (spam) < **Bluesnarfing** (theft) < **Bluebugging** (control) |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **Why did WEP fail even with longer keys?**  
   Its tiny **`24-bit` Initialization Vector (IV)** repeats rapidly, exposing RC4 keystream reuse.
2. **How does WPA3-Personal stop offline dictionary cracking?**  
   **SAE (Dragonfly)** forces active online interaction per guess and adds forward secrecy.
3. **Which amendment protects against spoofed Wi-Fi deauthentication frames?**  
   **`802.11w` (Protected Management Frames / PMF)**.
4. **Why is `EAP-TLS` preferred over shared passphrases in enterprises?**  
   Every user/device has a unique, revocable certificate via `802.1X`/RADIUS—eliminating shared-secret reuse.
5. **What is the difference between a Rogue AP and an Evil Twin?**  
   A **Rogue AP** plugs unauthorized gear into your wired LAN; an **Evil Twin** clones a trusted SSID over radio to intercept clients.
6. **Which 3 channels do not overlap in the `2.4 GHz` band?**  
   **`1`, `6`, and `11`**.
7. **Why should WPS always be disabled?**  
   Its split PIN check allows fast brute-force recovery (`~11,000` effective attempts).
8. **What secures open public hotspots without passwords?**  
   **OWE (Enhanced Open)** encrypts wireless traffic opportunistically.
9. **Compare Bluejacking, Bluesnarfing, and Bluebugging.**  
   Spam messages (**Bluejacking**), data theft (**Bluesnarfing**), full remote control (**Bluebugging**).
10. **Does hiding the SSID secure a wireless network?**  
    No—probe requests leak it immediately; real security requires **WPA3** + strong auth.
11. **What NIC mode captures raw 802.11 frames passively?**  
    **Monitor mode** (distinct from normal *managed* association mode).
12. **How does guest Wi-Fi stay isolated from internal servers?**  
    Separate guest **VLAN** + **client isolation** + strict firewall ACLs.

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Thinking hiding SSID = security | Zero real security; leaks in probe traffic |
| Confusing Rogue AP with Evil Twin | Rogue AP = wired LAN; Evil Twin = cloned SSID over RF |
| Swapping Bluesnarfing and Bluejacking | **Snarfing** = steals data; **Jacking** = pushes spam |
| Assigning `2.4 GHz` APs to channels 1, 2, 3 | Use **`1`, `6`, and `11`** only |
| Assuming WPA2 blocks spoofed deauth frames | Requires **`802.11w` PMF** |

---

## 4. Must-Memorize Quick Checklist

- [ ] **Evolution:** WEP (`24-bit IV`) → WPA (`TKIP`) → WPA2 (`AES-CCMP`) → WPA3 (`SAE`)
- [ ] **Enterprise:** `802.1X` + RADIUS + `EAP-TLS` + mandatory **`802.11w` PMF** + disable WPS
- [ ] **Channels:** `1, 6, 11` (`2.4 GHz`) • **Modes:** Managed vs. Monitor

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
