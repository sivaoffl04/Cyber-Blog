# CEH v13 — Module 07: Malware Threats — Important & Common Questions

[Module 07 Guide](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH v13 Hub](../README.md) • [Exam Pattern & Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

> **Blueprint v5.0 Honest Framing:** Certified Ethical Hacker (CEH) v13 (312-50) places **Module 07 (`Malware Threats`)** inside **Domain 3 — System Hacking Phases & Attacks: `19 / 125 questions (15.2% / ~15% rounded)` | HIGH Priority**. That allocation is **shared across Modules 05–07** (Vulnerability Analysis, System Hacking, and Malware Threats), not dedicated exclusively to Module 07. Focus on recognizing behavioral distinctions, mutation styles, staging roles, safe triage concepts, and ransomware defenses.

---

## High-Yield Facts Table

| Topic / Pair | Core Concept | Key Defensive / Exam Anchor |
| :--- | :--- | :--- |
| **Virus** | Attaches to host files, macros, or boot records | Typically needs human action to run |
| **Worm** | Standalone; spreads autonomously across networks | Zero clicks; bandwidth/lateral spikes |
| **Trojan** | Disguised as benign software; no self-replication | Relies on social-engineering lure |
| **Remote Access Trojan (RAT)** | Interactive remote desktop, shell, file, or device control | Outbound Command-and-Control (C2) |
| **Ransomware** | Hybrid encryption (symmetric speed + asymmetric key lock) | Single, double (leak), triple (extortion/DDoS) |
| **Rootkit (Ring 3 / Ring 0)** | Hides processes, files, or sockets inside OS APIs or kernel | Kernel integrity protection & offline inspection |
| **Bootkit** | Infects Master Boot Record (MBR), VBR, or UEFI pre-OS | Secure Boot & firmware verification |
| **Logic Bomb** | Dormant code waiting for a specific trigger condition | No self-replication; often insider risk |
| **Fileless / LOLBins** | Lives in RAM; abuses signed OS utilities | Allowlisting + script logging + behavioral EDR |
| **Infostealer** | Grabs cookies, saved logins, tokens, and wallets | Multi-Factor Authentication (MFA) & token hygiene |
| **Polymorphic vs. Metamorphic** | Encrypts + rotates key/stub vs. rewrites code without encryption | Memory/behavioral detection beats static hashes |
| **Dropper vs. Downloader** | Embeds payload internally vs. fetches Stage 2 online | Egress filtering blocks downloader staging |
| **Packer / Crypter / Entropy** | Compression / encryption / byte randomness (0.0–8.0) | High entropy is a clue, not proof of malice |
| **Static / Dynamic / Hybrid** | No execution / sandbox run / both combined | Always analyze inside isolated disposable labs |
| **Advanced Persistent Threat (APT)** | Well-funded, targeted, patient dwell time | Mapped broadly to Execution, Persistence, Evasion |
| **`3-2-1-1-0` Backups** | 3 copies, 2 media, 1 off-site, 1 immutable/offline, 0 restore errors | Survives compromised admin credentials |

---

## 12 Important & Commonly Tested Questions

### 1. How do you quickly tell a Virus, a Worm, and a Trojan apart?
A **virus** needs a host file and usually a user click to run. A **worm** is standalone and spreads autonomously across networks, while a **Trojan** hides behind a benign disguise and never self-replicates.

### 2. Why is a RAT treated differently from a simple dropper or downloader?
Droppers and downloaders are short-lived **staging** components used to deliver a payload. A **RAT** provides sustained, interactive remote control over the compromised host through a C2 channel.

### 3. Why does ransomware use hybrid encryption instead of pure asymmetric encryption?
Asymmetric ciphers are computationally slow on large file systems. Hybrid designs encrypt files rapidly with a symmetric session key and lock only that small key using the attacker's public key.

### 4. What separates Single, Double, and Triple extortion ransomware?
Single extortion locks data only. Double extortion adds exfiltration with leak threats to bypass clean backups, and triple extortion introduces secondary pressure such as Distributed Denial-of-Service (DDoS) or direct stakeholder outreach.

### 5. What is the difference between a User-Mode rootkit, a Kernel-Mode rootkit, and a Bootkit?
User-mode (**Ring 3**) rootkits hook application APIs, whereas kernel-mode (**Ring 0**) rootkits alter privileged OS structures directly. A **bootkit** goes lower still into MBR/VBR/UEFI firmware to start before the OS and security tools load.

### 6. Is a logic bomb classified as a virus or worm?
No. A **logic bomb** lies dormant until a date, event, or account trigger fires, and it does **not** self-replicate on its own.

### 7. Why are fileless threats and LOLBins difficult for legacy antivirus tools?
They avoid dropping conventional executables to disk and instead invoke trusted, digitally signed OS tools in memory. Behavioral **Endpoint Detection and Response (EDR)**, script logging, and application allowlisting provide effective countermeasures.

### 8. Why do infostealers pose high risk even when MFA is enabled?
Infostealers collect active browser session cookies and authentication tokens alongside saved credentials. Replaying valid tokens can bypass initial login prompts unless short lifetimes and device binding are enforced.

### 9. How do polymorphic and metamorphic viruses differ in memory?
A **polymorphic** virus rotates its encryption key and decryptor stub so disk hashes change, yet its unpacked payload stays identical in memory. A **metamorphic** virus skips encryption and rewrites its instructions and structure across copies.

### 10. What distinguishes a Dropper, a Downloader, and a Wrapper?
A **dropper** embeds its hidden payload inside itself, a **downloader** fetches a second stage over the network, and a **wrapper (binder)** merges a benign decoy application with a malicious component so both run together.

### 11. What does high Shannon entropy actually tell an analyst?
Entropy measures byte randomness from `0.0` to `8.0` bits per byte. Values near `7.0–8.0` suggest compression, packing, or encryption—including benign media or installers—so entropy must be corroborated with headers and runtime behavior.

### 12. How do static, dynamic, and hybrid analysis fit together defensively?
**Static** analysis inspects hashes (exact SHA-256, fuzzy SSDEEP, import hashes), headers, and strings safely without running code. **Dynamic** analysis runs samples inside an isolated sandbox, and **hybrid** analysis combines both views to counter packing and anti-analysis checks.

---

## Top 5 Common Exam Traps

1. **Treating high entropy as proof of malware:** Compressed installers, archives, and encrypted media naturally score high Shannon entropy; always correlate with metadata and behavior.
2. **Confusing polymorphic with metamorphic:** *Polymorphic* uses rotating encryption around the same core body; *metamorphic* transforms actual instructions without encryption.
3. **Forgetting the boot-sector half of multipartite viruses:** Cleaning only executables leaves the boot record infected, causing immediate reinfection after reboot.
4. **Assuming every virus increases file size:** A **cavity (spacefiller)** virus hides in unused slack space, preserving exact host byte size.
5. **Stopping at `3-2-1` backups or RAID:** RAID handles drive failure, not encryption or deletion; **`3-2-1-1-0`** adds an immutable/offline copy (`1`) and verified zero-error restores (`0`).

---

## Must-Memorize Quick Checklist

- [ ] Distinguish **Virus** (host + click), **Worm** (standalone + autonomous), and **Trojan** (disguise + no replication).
- [ ] Explain **hybrid ransomware encryption** plus single, double, and triple extortion tiers.
- [ ] Place **Ring 3 rootkit**, **Ring 0 rootkit**, and **Bootkit (MBR/UEFI)** at their exact privilege/boot layers.
- [ ] Recognize **Logic Bomb** (trigger, no replication), **Infostealer** (cookies/tokens/wallets), and **Fileless/LOLBins** (in-memory, signed OS tools).
- [ ] Contrast **Polymorphic** (encrypted, same RAM body) vs. **Metamorphic** (instruction rewrite, no encryption).
- [ ] Contrast **Dropper** (embedded), **Downloader** (remote fetch), and **Wrapper** (decoy + hidden pair).
- [ ] Interpret **Packer**, **Crypter**, **Obfuscator**, and **Shannon entropy** (`0.0–8.0`) accurately.
- [ ] Contrast **SHA-256** (exact), **SSDEEP/CTPH** (similarity), and **`imphash`** (import table).
- [ ] Differentiate **Static**, **Dynamic**, and **Hybrid** analysis plus core **anti-analysis** checks (sleep delays, VM probes).
- [ ] Describe **APT** traits (targeted, patient, stealthy) across high-level categories: **Execution**, **Persistence**, and **Defense Evasion**.
- [ ] Verify **`3-2-1-1-0`** backup resilience, **application allowlisting**, and **behavioral EDR**.

---

<div align="center">

[⬅️ Previous: Module 06 — System Hacking](../Module%2006/PRACTICE_EXAM.md) • [📖 Module 07 Guide](./README.md) • [📝 Practice Exam](./PRACTICE_EXAM.md) • [Next: Module 08 — Sniffing ➡️](../Module%2008/PRACTICE_EXAM.md)

</div>
