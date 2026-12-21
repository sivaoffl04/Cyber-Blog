<div align="center">

![CEH v13 Module 06 Banner](../images/banners/module_06_banner.jpg)

# 🛡️ CEH v13 — Module 06: System Hacking
### Network & Host Hacking • 4-Stage Methodology • Auth & Cracking • Buffer Overflows • Privilege Escalation • Persistence & Logs

[![Module](https://img.shields.io/badge/Module-06%20of%2020-2ea44f?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase%202-Network%20%26%20Host%20Hacking-0078D4?style=for-the-badge)](../README.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%203-orange?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-red?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>Beginner-clear, purely conceptual, exam-ready guide to CEH v13 Module 06: System Hacking — understanding how host compromises progress across Gaining Access, Escalating Privileges, Maintaining Access, and Clearing Tracks so defenders can break the chain at every step. Covers password attack taxonomies, LM/NTLM/Kerberos authentication, Kerberoasting and ticket concepts, memory-safety flaws and modern mitigations (ASLR, DEP/NX, Canaries), Windows/Linux privilege escalation concepts, persistence and stealth techniques, lateral movement, immutable SIEM logging, and AI-era defense.</b>
</p>

[📚 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Part 1](./CEHv13%20-%20Module%2006%20-%20System%20Hacking%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2006%20-%20System%20Hacking%20Part%202.pdf) • [Part 3](./CEHv13%20-%20Module%2006%20-%20System%20Hacking%20Part%203.pdf) • [🏠 Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 06 Is Really About**
>
> **System Hacking** studies the **4-step lifecycle** an attacker follows once they target an actual computer — and why strong defenses break every stage:
> 1. **Gain Access:** Abuse weak/reused passwords, Kerberos misconfigurations, or unpatched software bugs (like buffer overflows) to get a foothold.
> 2. **Escalate Privileges:** Upgrade from a normal user badge to full administrator (`SYSTEM` on Windows, `root` on Linux) by exploiting misconfigured services, tokens, or file permissions.
> 3. **Maintain Access:** Plant quiet ways to come back after a reboot (scheduled tasks, services, registry entries, SSH keys, or stealthy rootkits).
> 4. **Clear Tracks:** Try to erase local logs or fake timestamps — which is exactly why defenders **stream logs immediately to an off-host, immutable SIEM** (and clearing the Windows Security log fires **Event ID 1102** anyway!).
>
> *Scope note: All material below is strictly conceptual and educational for exam preparation and defense engineering — no exploit payloads, attack scripts, or weaponized commands are included.*

---

## Exam Blueprint Snapshot

| Blueprint Field | CEH v13 Details |
| :--- | :--- |
| **Exam Domain** | **Domain 3 — Vulnerability Analysis & System Hacking** |
| **Exam Weight** | **`15% | ~19 Qs`** (shared across Domain 3 topics in the 125-question 312-50 exam) |
| **Practical Relevance** | Essential mental model for incident responders, SOC analysts, AD security architects, and blue/red team defenders investigating host compromises |
| **High-Yield Keywords** | `LM vs. NTLM`, `Kerberos TGT/TGS/SPN`, `SAM`, `LSASS`, `/etc/shadow`, `Salts`, `Rainbow Table`, `Password Spraying`, `Credential Stuffing`, `Kerberoasting`, `AS-REP Roasting`, `Golden vs. Silver Ticket`, `Buffer Overflow`, `ASLR`, `DEP/NX`, `Canaries`, `Vertical vs. Horizontal PrivEsc`, `SUID`, `Rootkit / DKOM`, `NTFS ADS`, `Steganography (LSB)`, `Timestomping (MACB)`, `Event ID 1102` |
| **CEH v13 AI Theme** | AI-assisted password pattern modeling vs. AI-driven behavioral UEBA, anomalous authentication detection, automated EDR containment, and attack-path graphs |

---

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. The CEH 4-Stage System Hacking Methodology](#1-the-ceh-4-stage-system-hacking-methodology)
- [2. Password Attack Taxonomy](#2-password-attack-taxonomy)
- [3. Authentication & Credential Storage Concepts](#3-authentication--credential-storage-concepts)
- [4. Password Cracking & Credential Abuse Methods](#4-password-cracking--credential-abuse-methods)
- [5. Active Directory & Kerberos Attack Concepts](#5-active-directory--kerberos-attack-concepts)
- [6. Vulnerability Exploitation & Buffer Overflow Anatomy](#6-vulnerability-exploitation--buffer-overflow-anatomy)
- [7. Privilege Escalation Concepts (Windows & Linux)](#7-privilege-escalation-concepts-windows--linux)
- [8. Maintaining Access: Persistence & Concealment Concepts](#8-maintaining-access-persistence--concealment-concepts)
- [9. Pivoting & Lateral Movement Concepts](#9-pivoting--lateral-movement-concepts)
- [10. Covering Tracks & Immutable SIEM Logging](#10-covering-tracks--immutable-siem-logging)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

---

![CEH v13 Module 06 Quick-Revision Card](../images/cards/module_06_card.png)

---

## 1. The CEH 4-Stage System Hacking Methodology

After reconnaissance (Module 02), scanning (Module 03), enumeration (Module 04), and vulnerability analysis (Module 05), EC-Council models direct host compromise in **four sequential stages**:

```mermaid
flowchart LR
    S1["1. Gaining Access - Auth Attacks & Flaw Exploitation"] --> S2["2. Escalating Privileges - User to Admin/SYSTEM/root"]
    S2 --> S3["3. Maintaining Access - Persistence & Concealment"]
    S3 --> S4["4. Clearing Logs - Anti-Forensics & Timestamp Tampering"]
```

| CEH Stage | Core Objective | Mapped MITRE ATT&CK Tactics | Primary Defender Control |
| :--- | :--- | :--- | :--- |
| **1. Gaining Access** | Obtain an initial foothold via credentials or software flaws | Initial Access, Credential Access, Execution | MFA/passkeys, rapid patching, network segmentation |
| **2. Escalating Privileges** | Expand permissions from standard user to `SYSTEM` / `root` | Privilege Escalation | Least privilege, service hardening, integrity monitoring |
| **3. Maintaining Access** | Survive reboots and blend in with normal OS behavior | Persistence, Defense Evasion | App allow-listing, EDR, baseline diffing of autoruns |
| **4. Clearing Logs** | Hide evidence of intrusion and complicate timelines | Defense Evasion | **Real-time forwarding to immutable SIEM** |

---

## 2. Password Attack Taxonomy

EC-Council organizes password attacks into **four major categories** depending on *whether the attacker talks to the live login service* and *whether technology is involved*:

| Category | How It Works | Examples | Key Defender Signal / Control |
| :--- | :--- | :--- | :--- |
| **Passive Online** | Sniffing or intercepting authentication traffic without actively guessing | Packet sniffing on unencrypted protocols, downgrade/MITM relays | TLS/SSH/HTTPS everywhere, disable cleartext protocols & LLMNR |
| **Active Online** | Submitting guesses directly against a live login endpoint | Password guessing, **password spraying**, **credential stuffing** | MFA, rate-limiting, smart lockouts, impossible-travel alerts |
| **Offline** | Stealing a hash/credential file first, then testing guesses locally at massive speed | Dictionary, brute-force, rule/mask, **rainbow tables**, Kerberoasting | Strong salted slow KDFs (`Argon2id`/`bcrypt`), protecting SAM/LSASS/`/etc/shadow` |
| **Non-Electronic** | No network packets or cracking software involved | Shoulder surfing, dumpster diving, social engineering, written sticky notes | Security awareness, clean-desk policy, screen privacy filters |

---

## 3. Authentication & Credential Storage Concepts

### Windows & Directory Protocols: LM vs. NTLM vs. Kerberos

| Protocol / Hash | How It Works (Conceptual) | Major Weakness / Status | Exam Key Fact |
| :--- | :--- | :--- | :--- |
| **LM (LAN Manager)** | Splits password into two **7-character uppercase** halves (max 14 chars), DES-encrypts each independently | **Deprecated & trivially crackable** (case-insensitive, two tiny halves, unsalted) | Disable completely via Group Policy (`NoLMHash`) |
| **NTLM** | Computes a single unsalted **MD4** hash of the **UTF-16LE** Unicode password | Fast to crack offline; lacks mutual authentication; enables hash-reuse risks | Legacy fallback; minimize in favor of Kerberos |
| **NetNTLMv1 / v2** | Challenge-response proof exchanged across the network during login | Vulnerable to relay/offline cracking if signing isn't enforced (v1 is severely weak) | Cannot be replayed as a direct Pass-the-Hash NT hash |
| **Kerberos (TCP/UDP 88)** | Trusted third-party **KDC** (on the Domain Controller) issues time-limited **encrypted tickets** | Relies on strong service-account passwords and strict pre-authentication | Default, mutual-auth protocol in Active Directory |

```mermaid
sequenceDiagram
    actor User as Client / User
    participant AS as KDC - Authentication Service
    participant TGS as KDC - Ticket Granting Service
    participant Svc as Target Server / Service

    User->>AS: AS-REQ (Identity + pre-auth timestamp)
    AS-->>User: AS-REP (TGT encrypted with KRBTGT key + session key)
    User->>TGS: TGS-REQ (TGT + target SPN + authenticator)
    TGS-->>User: TGS-REP (Service Ticket encrypted with service key)
    User->>Svc: AP-REQ (Service Ticket + authenticator)
    Svc-->>User: Access Granted (mutual authentication)
```

### Where OS Credentials Live (Conceptual)

| OS | Store / Process | What It Holds | Protection Mechanism |
| :--- | :--- | :--- | :--- |
| **Linux** | **`/etc/passwd`** | World-readable user metadata (username, UID, GID, home, shell) — password field holds placeholder `x` | Modern Linux never stores hashes here (legacy systems did) |
| **Linux** | **`/etc/shadow`** | Restricted (`root`-only) password hashes with **unique per-user salt** + aging policy | Prefix shows algorithm: `$1$` MD5 (weak), `$5$` SHA-256, `$6$` SHA-512, `$y$` yescrypt (strong) |
| **Windows (Local)** | **SAM Database** | `%SystemRoot%\System32\config\SAM` — local account names & NTLM hashes | Locked by OS at runtime; encrypted with bootkey stored in `SYSTEM` hive |
| **Windows (Memory)** | **LSASS (`lsass.exe`)** | Active logon session tokens, Kerberos tickets, and cached credentials in RAM | **Credential Guard (VBS)**, **LSA Protection (`RunAsPPL`)**, disabling WDigest plaintext caching |
| **Active Directory** | **`NTDS.dit`** | Central domain database on Domain Controllers holding every domain account & hash | Strict Tier-0 physical/logical isolation & immutable DC backups |

---

## 4. Password Cracking & Credential Abuse Methods

### Offline Cracking Strategies

| Method | Plain-English Concept | Best Suited For | Primary Countermeasure |
| :--- | :--- | :--- | :--- |
| **Dictionary** | Tests words from curated wordlists (common passwords, leaked lists, corporate terms) | Human-chosen real words | Blocklist compromised passwords + MFA |
| **Brute Force** | Exhaustively tries every possible character combination in a chosen alphabet | Very short passwords | Minimum length (14–16+ chars / passphrases) |
| **Hybrid** | Combines a wordlist base with predictable suffixes/prefixes (e.g., word + year + `!`) | `SeasonYear!` corporate habits | Enforce passphrase length over forced complexity |
| **Rule-Based** | Applies transformation rules (capitalize, reverse, leetspeak substitutions) to wordlists | Predictable variations of base words | Reject common mutation patterns + MFA |
| **Mask** | Targets a known **structure/position** (e.g., 1 uppercase + 5 lowercase + 2 digits + 1 symbol) | Policy-conforming predictable shapes | Eliminate rigid seasonal templates + long entropy |
| **Syllable** | Combines pronounceable syllable chunks | Pronounceable non-dictionary words | Use random diceware passphrases or password managers |
| **Rainbow Tables** | Uses pre-computed hash chains (time-memory trade-off via reduction functions) | Fast **unsalted** legacy hashes (LM/NTLM/raw MD5) | **Unique random cryptographic salts** defeat rainbow tables completely |

> [!IMPORTANT]
> **Why Salts Destroy Rainbow Tables:** Adding a unique random value (**salt**) to *each user's* password before hashing means two users with the exact same password produce completely different hashes. An attacker can no longer reuse a single pre-computed table! Pair salts with **memory-hard slow KDFs** (`Argon2id`, `scrypt`, or `bcrypt`) to cripple GPU brute-forcing too.

### Credential Stuffing vs. Password Spraying

| Technique | Pattern Sent | Why Attackers Use It | Key Detection Cue |
| :--- | :--- | :--- | :--- |
| **Classic Brute Force** | **Many passwords → 1 account** | Exhaustive guessing on a known target | Rapid account lockouts on a single username |
| **Password Spraying** | **1 common password → many accounts** | Stays **below lockout thresholds** ("low and slow") | Uniform failed-logon (`4625`) bursts across dozens of users from one/few IPs |
| **Credential Stuffing** | **Known breach `(email, password)` pairs → new site** | Exploits human **password reuse** across sites | Automated login spikes with diverse usernames, unusual user agents, high failure rate |

---

## 5. Active Directory & Kerberos Attack Concepts

Because Active Directory governs identity for most enterprises, CEH v13 tests conceptual familiarity with how Kerberos trust can be abused:

- **Kerberoasting (Concept):** Any authenticated domain user can legitimately ask the KDC for a **Service Ticket (TGS)** tied to an account with a **Service Principal Name (SPN)**. Because that ticket is encrypted with the service account's password hash, an attacker who pulls it offline can attempt to guess a *weak* service password with zero further noise toward the DC.  
  *Defense:* Use **Group Managed Service Accounts (gMSA)** or 25+ char random passwords and enforce AES-256 encryption.
- **AS-REP Roasting (Concept):** If a user account has the unsafe setting *"Do not require Kerberos preauthentication"* enabled, the KDC hands back an initial encrypted AS-REP without proving identity first — enabling offline password guessing against that account.  
  *Defense:* Audit and require Kerberos pre-authentication on every account.
- **LLMNR / NBT-NS Poisoning (Concept):** When DNS lookup fails on a local subnet, legacy Windows hosts may fall back to broadcast **LLMNR (UDP 5355)** or **NBT-NS (UDP 137)** asking *"Who is that server?"* A rogue listener on the LAN can answer falsely and capture challenge-response authentication hashes.  
  *Defense:* Disable LLMNR and NetBIOS over TCP/IP; enforce SMB/LDAP signing.
- **Credential Replay / Memory Exposure (Concept):** Unprotected `lsass.exe` memory or reused local admin hashes enable horizontal movement (*Pass-the-Hash*) across identically configured workstations.  
  *Defense:* **Windows LAPS** (unique random local admin passwords per machine), **Credential Guard**, and **Tiered Administration**.

### Golden Ticket vs. Silver Ticket (Classic Exam Distinction)

| Attribute | Golden Ticket | Silver Ticket |
| :--- | :--- | :--- |
| **Forged Artifact** | Forged **TGT** (Ticket Granting Ticket) | Forged **TGS** (Service Ticket) |
| **Secret Required** | Hash/key of the domain **`KRBTGT`** account | Hash/key of **one specific service account** |
| **Effective Scope** | Broad **domain-wide** impersonation (potentially any resource) | Scoped to **that single target service** only (e.g., one SQL or file share) |
| **KDC Interaction** | Contacts TGS, bypassing initial AS check | **Bypasses both AS and TGS** — goes straight to target service |
| **Key Mitigation** | Double-reset `KRBTGT` (with replication gap) after Tier-0 breach; protect DCs | Rotate service keys / use gMSAs; enable PAC validation & service-level logging |

---

## 6. Vulnerability Exploitation & Buffer Overflow Anatomy

When software written in memory-unsafe languages (like C or C++) copies untrusted input without verifying its size, excess data can spill past the allocated **buffer** and overwrite neighboring memory control data — a **Buffer Overflow**.

- **Stack Overflow:** Occurs on the **call stack** (temporary, LIFO per-function memory holding local variables, saved frame pointers, and **return addresses**). Overwriting the saved return address redirects CPU control flow when the function finishes.
- **Heap Overflow:** Occurs on the **heap** (dynamically allocated long-lived memory) and can corrupt application data structures, object vtables, or allocator metadata.

```mermaid
flowchart TD
    H["High Memory - Function Arguments"] --> RET["Return Address / EIP (x86) or RIP (x64) - Next CPU Instruction"]
    RET --> FP["Saved Frame Pointer / EBP or RBP"]
    FP --> BUF["Local Fixed-Size Buffer (e.g., input array) - Overflow writes toward Return Address"]
    BUF --> SP["Low Memory - Stack Pointer / ESP or RSP"]
```

- **Key Conceptual Terms on the Exam:**
  - **Return Address (`EIP`/`RIP`):** Register tracking the *next* instruction the CPU executes; the ultimate target in classic control-flow hijacking.
  - **NOP Sled (Concept):** A conceptual padding sequence of "no-operation" instructions placed ahead of a target region to widen the landing area for control-flow redirection.
  - **Format String & Integer Overflow:** Related memory-safety classes where uncontrolled format specifiers or arithmetic wraparound leak addresses or bypass allocation size checks.

### Modern Exploit Mitigations (How Operating Systems Defend Memory)

| Mitigation | How It Protects Memory | Conceptual Impact |
| :--- | :--- | :--- |
| **Stack Canaries / Cookies (`/GS`)** | Places a secret random value between local buffers and the saved return address; verified before returning | Detects sequential stack smashing and aborts the process before hijacking occurs |
| **DEP / NX (Data Execution Prevention / No-Execute)** | Uses CPU hardware flags to mark stack and heap data pages **non-executable** | Stops injected data in buffers from executing directly as CPU instructions (forces defenders/testers to account for code-reuse chains like ROP) |
| **ASLR (Address Space Layout Randomization)** | Randomizes base load addresses of executables (**PIE**), libraries, stack, and heap on each run/boot | Breaks hardcoded jump addresses unless an attacker finds a separate memory-leak flaw or non-ASLR module |
| **CFG / SafeSEH / Memory-Safe Languages** | Control Flow Guard restricts valid indirect call targets; Rust/Go/Java/C# eliminate raw buffer bugs by design | Removes entire classes of memory corruption at compile or runtime |

---

## 7. Privilege Escalation Concepts (Windows & Linux)

Initial access usually lands inside a low-privilege user or service context. Escalation moves **sideways** or **upward**:

- **Horizontal Privilege Escalation:** Moving to a *different* user account at the **same privilege tier** (e.g., reading another coworker's email or files).
- **Vertical Privilege Escalation:** Rising to a **higher privilege tier** (e.g., standard user or web service account → `NT AUTHORITY\SYSTEM` on Windows or `root` on Linux).

### Windows Escalation Concepts

| Vector Concept | What Goes Wrong | Hardening Fix |
| :--- | :--- | :--- |
| **Token Impersonation (`SeImpersonatePrivilege`)** | Service accounts holding impersonation rights can abuse local authentication callbacks (the conceptual **"Potato" family**) to assume a privileged token | Strip unnecessary rights from service accounts; keep OS patched; restrict local RPC/spooler exposure |
| **Unquoted Service Paths** | A service binary path containing spaces lacks quotation marks, letting Windows probe intermediate filenames in writable folders first | Always enclose service paths in quotes; enforce strict ACLs on `C:\` and program directories |
| **Weak Service / DLL Permissions** | Standard users can overwrite a service executable, alter its config, or drop a missing DLL searched earlier in the lookup order | Enforce least-privilege ACLs, enable Safe DLL Search Mode, sign binaries |
| **AlwaysInstallElevated Misconfig** | Both HKCU & HKLM Installer policy keys allow any user to run installer packages as `SYSTEM` | Keep policy disabled (`0` / not configured) across Group Policy |
| **Stored Credentials & Vulnerable Drivers** | Plaintext creds left in scripts/unattend files, or outdated signed kernel drivers (BYOVD) | Secret vaults, remove leftover deployment files, Microsoft Vulnerable Driver Blocklist |

### Linux Escalation Concepts

| Vector Concept | What Goes Wrong | Hardening Fix |
| :--- | :--- | :--- |
| **SUID / SGID Binaries** | Files marked with SetUID/SetGID run with the **owner's** privileges (often `root`) rather than the caller's | Regularly audit SUID/SGID files; remove unneeded bits (`chmod`) |
| **Overly Permissive `sudo` Rules** | Granting passwordless `sudo` to editors, interpreters, or file tools enables unintended shell escapes (commonly cataloged conceptually by **GTFOBins**) | Never grant `NOPASSWD` to general-purpose utilities; scope exact arguments |
| **Writable System Files & Cron Jobs** | World-writable `/etc/passwd`, cron scripts, or unsafe `PATH` ordering allow unauthorized command injection as `root` | Strict permissions (`644`/`600`), root-owned cron dirs, absolute paths |
| **Unpatched Kernel / Capabilities** | Legacy kernel flaws or excessive Linux capabilities (e.g., `cap_setuid`) grant full privilege takeover | Rapid kernel patching, minimal capabilities, AppArmor/SELinux, container non-root policies |

---

## 8. Maintaining Access: Persistence & Concealment Concepts

Once attackers gain high privilege, they aim to **survive reboots** and **avoid notice**. Knowing every mechanism lets defenders audit and alert on them reliably.

### OS Persistence Mechanisms (Conceptual)

| Mechanism | Platform | Why It Persists | Defender Audit Point |
| :--- | :--- | :--- | :--- |
| **Scheduled Tasks / Cron & systemd timers** | Windows / Linux | Re-runs a chosen program on a schedule or at logon/boot | Windows Event `4698`, Autoruns, `/etc/cron*`, `systemctl list-timers` |
| **Services / Daemons** | Windows / Linux | Launches automatically in background with elevated privileges | Windows Event `7045`, Sysmon `12/13`, unit file integrity checks |
| **Registry Run / RunOnce Keys** | Windows | Triggers automatically under `HKLM` / `HKCU` CurrentVersion Run hives at login | Sysmon `12/13/14`, EDR autorun diffs |
| **SSH `authorized_keys`** | Linux (and Win OpenSSH) | Drops an attacker's public key so they log back in without knowing the password | File Integrity Monitoring (FIM) on `~/.ssh/authorized_keys` |
| **WMI Event Subscriptions & Accessibility Hooks** | Windows | Fileless WMI triggers or pre-logon accessibility-binary tampering (e.g., Sticky Keys concept) | SFC/file-hash checks on `System32` binaries, Sysmon `19/20/21` |

### Stealth & Concealment Techniques (Conceptual)

```mermaid
flowchart TD
    R0["Ring 0 - Kernel Mode: OS Kernel & Drivers (Kernel Rootkits, SSDT Hooking, DKOM)"] --> R3["Ring 3 - User Mode: Apps & APIs (User-Mode Rootkits, API Hooking, Spyware & Keyloggers)"]
```

- **Rootkits (User-Mode vs. Kernel-Mode):**
  - *Ring 3 (User-Mode):* Hooks standard APIs so tools display filtered/fake process or file lists. Easier for EDR/integrity scanners to spot.
  - *Ring 0 (Kernel-Mode):* Operates inside the OS kernel itself (e.g., system-call table interception or **DKOM — Direct Kernel Object Manipulation**, which unlinks a process from the kernel's doubly-linked `ActiveProcessLinks` inside its `EPROCESS` structure so Task Manager cannot list it). Prevented largely by **Secure Boot**, **Driver Signature Enforcement**, and kernel-integrity protection (**HVCI**).
- **Spyware, RATs & Keyloggers:** Remote Access Trojans maintain encrypted command channels; keyloggers capture keystrokes either via **software hooks** (detectable by EDR/AV) or **physical hardware inline devices** between keyboard and PC (require physical inspection).
- **NTFS Alternate Data Streams (ADS):** Windows NTFS files support multiple named `$DATA` streams attached to a single innocent file — hidden data does not change the file's normally displayed size. Defenders inspect streams via NTFS-aware tooling (e.g., `dir /r` or EDR file-stream telemetry).
- **Steganography (LSB Concept):** Hides secret payloads or messages inside ordinary media files (images, audio, whitespace). **Least Significant Bit (LSB)** encoding flips the lowest-value bit of pixel RGB bytes — visually invisible to human eyes, though detectable statistically (*steganalysis*).

---

## 9. Pivoting & Lateral Movement Concepts

Compromising one laptop is rarely the endgame — attackers **pivot** from a reachable host into segmented internal networks holding databases, backups, and Domain Controllers.

```mermaid
flowchart LR
    EXT["External Attacker"] --> DMZ["1. Initial Foothold (Internet-Facing Host / Laptop)"]
    DMZ --> PIV["2. Pivot / Tunneling Relay (Dual-Homed Host)"]
    PIV --> INT["3. Lateral Movement via Admin Protocols (SMB/WinRM/SSH/RDP)"]
    INT --> DC["4. Target Asset (Database / Domain Controller / Backup)"]
```

- **Living-off-the-Land Lateral Movement:** Reusing legitimate built-in admin protocols (RDP, SSH, WinRM, WMI, SMB) with stolen or valid credentials blends right into daily IT operations.
- **Tunneling / Port Forwarding (Concept):** Wrapping internal traffic inside an allowed encrypted outbound channel (e.g., SSH/HTTPS) lets a remote operator reach non-routable internal subnets through a compromised relay.
- **How Defenders Stop It:** **Micro-segmentation** (block workstation-to-workstation SMB/RDP), **unique local admin passwords (LAPS)**, **MFA on remote admin protocols**, and **egress filtering** prohibiting unexpected outbound tunnels.

---

## 10. Covering Tracks & Immutable SIEM Logging

Attackers routinely attempt **anti-forensics** — disabling audit policies, clearing Windows Event Logs, truncating Linux shell history/auth logs, or **timestomping** (forging NTFS **MACB** timestamps: **M**odified, **A**ccessed, **C**reated/MFT Changed, **B**orn to blend in with older OS files; forensic analysts compare `$STANDARD_INFORMATION` against kernel-maintained `$FILE_NAME` timestamps to spot tampering!).

### Why Defenders ALWAYS Use Immutable / Remote SIEM Forwarding

> [!WARNING]
> **Golden Rule of Security Logging:** *Never trust logs stored only on the host being protected.* Once an attacker reaches `SYSTEM` or `root`, they can alter or delete local log files at will. Real-time forwarding to a **central, remote, append-only / WORM (Write-Once-Read-Many) immutable SIEM** ensures earlier attacker footsteps remain permanently intact — and any sudden silence (**missing heartbeat**) itself triggers a high-severity alert!

### Essential Detection Telemetry Reference

| Platform | Event / Source | Meaning | Why Analysts Watch It |
| :--- | :--- | :--- | :--- |
| **Windows Security** | **`4624`** | Successful logon | Check Logon Type (`3` Network, `10` RDP, `9` NewCredentials) for anomalies |
| **Windows Security** | **`4625`** | Failed logon | Detects brute force, **password spraying**, and credential stuffing |
| **Windows Security** | **`4672`** | Special privileges assigned to new logon | Flags admin/high-priv sessions (including `SeImpersonatePrivilege`/`SeDebugPrivilege`) |
| **Windows Security** | **`1102`** | **The audit log was cleared** | High-confidence indicator of deliberate anti-forensics tampering |
| **Windows System/Sec** | **`4698` / `7045`** | Scheduled task created / New service installed | Classic Windows persistence alerts |
| **Sysmon (Free MS)** | **`1`, `3`, `10`, `11`, `12/13`, `22`** | Process creation (with cmdline/hashes), network connections, **process access (e.g., reading LSASS)**, file creates, registry writes, DNS queries | Far richer visibility than default Windows logs |
| **Linux (`auditd` / Journal)** | **`/var/log/audit/audit.log`**, `/var/log/auth.log` | Tracks `execve`, privileged `sudo`, `SUID` execution, SSH auth, writes to `/etc/passwd`, `/etc/shadow`, `~/.ssh/authorized_keys` | Forward off-host via `rsyslog`/`journald`/OTel to stop local tampering |

---

## CEH v13 AI Perspective

AI changes **both sides** of System Hacking in modern enterprise environments:

- **Adversary Side (Risks):** ML-assisted password-cracking models generate far more realistic human mutation candidates than static rules; AI helps automate reconnaissance-to-exploit triage, phishing pretexts for credential harvesting, and living-off-the-land scripting.
- **Defender Side (Advantages):**
  - **UEBA (User & Entity Behavior Analytics):** Learns normal user logon hours, hosts, and protocols — catching *low-and-slow* password spraying, impossible travel, or rare lateral movement with valid credentials.
  - **Identity & Attack-Path Graphs:** AI/graph tools visualize hidden multi-hop privilege escalation paths in Active Directory and cloud IAM *before* attackers discover them.
  - **Autonomous EDR Containment:** Detects suspicious memory access patterns, behavioral rootkit indicators, or sudden log-clearing bursts and isolates hosts in seconds.

---

## Defense, Hardening & Detection Engineering

1. **Identity First:** Mandate phishing-resistant **MFA (FIDO2 / WebAuthn passkeys)** everywhere; enforce long passphrases + breached-password blocklists; hash app passwords with **salted `Argon2id`/`bcrypt`**.
2. **Active Directory Hygiene:** Eliminate LM/NTLMv1, enforce **SMB & LDAP signing**, enable **Kerberos pre-auth**, deploy **gMSAs**, **Windows LAPS**, **Credential Guard**, **LSA `RunAsPPL`**, and **Tier-0 DC isolation**.
3. **Memory & Endpoint Hardening:** Keep OS/drivers patched, verify **ASLR, DEP/NX, Stack Canaries, CFG, Secure Boot, HVCI**, and Microsoft's Vulnerable Driver Blocklist remain enabled; apply **AppLocker / WDAC** allow-listing.
4. **Least Privilege & Segmentation:** Audit SUID/SGID/`sudo` rules, unquoted service paths, service ACLs, and workstation-to-workstation network isolation.
5. **Tamper-Proof Telemetry:** Ship Windows Security + **Sysmon** + Linux **`auditd`** logs in real time to an **immutable, append-only SIEM** with dedicated alerts on `1102`, `auditd` stops, and missing log heartbeats.

---

## High-Yield Exam Traps & Quick Distinctions

| Concept | Common Exam Distractor | Verified Fact |
| :--- | :--- | :--- |
| **Rainbow Table Defense** | Longer hashing rounds alone or hiding algorithm | **Unique random cryptographic salts** render pre-computed rainbow tables useless |
| **Golden vs. Silver Ticket** | Thinking both require `KRBTGT` | **Golden Ticket** = forged **TGT** via **`KRBTGT`** hash (domain-wide); **Silver Ticket** = forged **TGS** via **service account** hash (bypasses KDC completely!) |
| **Horizontal vs. Vertical PrivEsc** | Mixing peer access with admin access | **Horizontal** = another user at the **same** privilege level; **Vertical** = standard user up to **`SYSTEM`/`root`** |
| **DEP/NX vs. ASLR** | Swapping memory protections | **DEP/NX** marks stack/heap **non-executable**; **ASLR** **randomizes** memory load addresses |
| **Password Spraying vs. Stuffing** | Treating them as identical | **Spraying** = 1 common password across many accounts (avoids lockouts); **Stuffing** = leaked username/password pairs reused on another site |
| **Event ID 1102** | Thinking wiping logs leaves zero trace | Clearing the Windows Security log immediately records **Event ID 1102 ("The audit log was cleared")** |
| **DKOM Rootkits** | Scanning only user-mode APIs | **DKOM** operates in **Ring 0** and unlinks processes from `ActiveProcessLinks` in `EPROCESS` so Task Manager hides them |
| **NTFS ADS** | Expecting file size to grow in Explorer | Alternate Data Streams attach hidden data to `$DATA` streams without changing the visible file size |

---

## Practice Check (3 Original 312-50-Style Questions)

**Q1.** A blue-team analyst notices that a single external IP tried the exact password `Summer2026!` once against 400 employee accounts over two hours, avoiding any account lockouts. Which attack is this?
- A. Credential stuffing
- B. Rainbow table attack
- C. Password spraying
- D. Kerberoasting

<details>
<summary>Show Answer & Explanation</summary>

**Answer: C — Password spraying.**  
Trying **one (or a few) common passwords across many accounts** specifically stays beneath lockout thresholds. **Credential stuffing** replays unique leaked `(email, password)` pairs, **rainbow tables** work offline, and **Kerberoasting** targets AD SPN service tickets offline.

</details>

**Q2.** An incident responder finds that an attacker forged an Active Directory Service Ticket for a specific SQL Server instance and accessed it directly without communicating with the Domain Controller's AS or TGS services. Which ticket attack occurred, and which secret did the attacker compromise?
- A. Golden Ticket; `KRBTGT` account hash
- B. Silver Ticket; target SQL service account hash
- C. AS-REP Roasting; standard user hash without pre-auth
- D. Pass-the-Hash; local `SAM` bootkey

<details>
<summary>Show Answer & Explanation</summary>

**Answer: B — Silver Ticket; target SQL service account hash.**  
A **Silver Ticket** is a forged **TGS** encrypted with the target service account's key, letting the attacker contact that single service directly while bypassing both AS and TGS on the KDC. A **Golden Ticket** requires the **`KRBTGT`** hash and forges a **TGT**.

</details>

**Q3.** After gaining elevated privileges on a Windows server, an intruder clears the Windows Security Event Log. What happens locally, and what architectural defense guarantees prior evidence still survives?
- A. Nothing is recorded; rely on longer local log retention
- B. Event ID `4625` is generated; disable remote log forwarding
- C. Event ID `1102` is generated; forward logs in real time to an immutable off-host SIEM
- D. Event ID `4672` is generated; enable NTFS Alternate Data Streams

<details>
<summary>Show Answer & Explanation</summary>

**Answer: C — Event ID `1102` is generated; forward logs in real time to an immutable off-host SIEM.**  
Clearing the Windows Security log automatically emits **Event ID 1102** (*The audit log was cleared*). Real-time forwarding to an **append-only / immutable remote SIEM** guarantees that earlier compromise events cannot be erased by a local `SYSTEM` attacker.

</details>

---

## Related Repository Resources

- [🧰 Hashcat Guide](../../tools/Hashcat/README.md) — GPU-accelerated password-auditing fundamentals & defensive benchmarking
- [🧰 John the Ripper Guide](../../tools/John%20the%20ripper/README.md) — Hash auditing concepts & rule-based strength testing
- [🧰 Kerberos Guide](../../tools/Kerberos/README.md) — Deep dive into KDC, TGT, TGS, SPNs & ticket security
- [🧰 Metasploit Guide](../../tools/Metasploit/README.md) — Authorized vulnerability-validation framework concepts
- [📋 Module 06 PDF Part 1](./CEHv13%20-%20Module%2006%20-%20System%20Hacking%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2006%20-%20System%20Hacking%20Part%202.pdf) • [Part 3](./CEHv13%20-%20Module%2006%20-%20System%20Hacking%20Part%203.pdf)
- [⬅️ Module 05 — Vulnerability Analysis](../Module%2005/README.md) • [➡️ Module 07 — Malware Threats](../Module%2007/README.md)
- [🎯 CEH v13 Exam Pattern & Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

<div align="center">

[⬅️ Previous: Module 05 — Vulnerability Analysis](../Module%2005/README.md) • [📚 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [Next: Module 07 — Malware Threats ➡️](../Module%2007/README.md)

</div>
