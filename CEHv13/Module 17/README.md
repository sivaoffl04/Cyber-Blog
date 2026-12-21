<div align="center">

![CEH v13 Module 17 Banner](../images/banners/module_17_banner.jpg)

# 🛡️ CEH v13 — Module 17: Hacking Mobile Platforms
### Phase 3 (Web, Wireless & Modern Tech) • Blueprint Domain 7 (10% | ~12 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-17%20of%2020-06b6d4?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-3%20%7C%20Web%20%26%20Modern-6366f1?style=for-the-badge)](../README.md#4-all-20-modules-index-notes-cards--pdfs)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%207-f59e0b?style=for-the-badge)](#exam-blueprint-snapshot)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>A clear, beginner-friendly study guide for CEH v13 Module 17 covering Android and iOS security architectures, the OWASP Mobile Top 10 (2024), APK/IPA anatomy, common mobile risk patterns, and authorized static and dynamic assessment workflows. It also maps enterprise defenses including MDM/UEM/MAM, hardware-backed key storage, platform attestation, and containerization.</b>
</p>

[🏠 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Reference](./CEHv13%20-%20Module%2017%20-%20Hacking%20Mobile%20Platforms.pdf) • [🗺️ Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 17 Is Really About**
> A smartphone is a pocket computer packed with sensitive tokens, biometrics, GPS sensors, and corporate email. Apps run inside locked rooms called **sandboxes**, and mobile security breaks down when apps accidentally leave doors open (like exported Android components), write secrets on sticky notes (plaintext storage or hardcoded keys), or skip checking who is on the other end of a connection (weak TLS or missing certificate pinning). This module teaches how Android and iOS lock apps down, where weaknesses appear, and how defenders verify and manage enterprise devices safely.

## Exam Blueprint Snapshot

| Field | CEH v13 Exam Detail |
| :--- | :--- |
| **Blueprint Domain** | Domain 7 — Mobile, IoT & OT Hacking *(shared with Module 18)* |
| **Exam Weight** | `10%` (~12 Qs) on Knowledge Exam `312-50` *(125 MCQs total)* |
| **Practical Relevance** | Mobile package inspection, configuration review, and TLS/auth hygiene checks |
| **Top Focus Areas** | Android vs. iOS sandboxing, OWASP Mobile Top 10 (2024), APK/IPA structure, MDM/UEM/MAM |

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Mobile Threat Landscape and OS Comparison](#1-mobile-threat-landscape-and-os-comparison)
- [2. OWASP Mobile Top 10 (2024)](#2-owasp-mobile-top-10-2024)
- [3. Android APK Anatomy and Signing Schemes](#3-android-apk-anatomy-and-signing-schemes)
- [4. Android Security Concepts](#4-android-security-concepts)
- [5. iOS Security Concepts](#5-ios-security-concepts)
- [6. Common Mobile Attack Vectors](#6-common-mobile-attack-vectors)
- [7. Static vs Dynamic Assessment Overview](#7-static-vs-dynamic-assessment-overview)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

![CEH v13 Module 17 Quick-Revision Card](../images/cards/module_17_card.png)

---

## 1. Mobile Threat Landscape and OS Comparison

Mobile apps face risks desktop software rarely sees: untrusted public Wi-Fi, physical device loss, carrier-level social engineering, side-loaded packages, and mixed personal/work use (BYOD). Both major mobile operating systems isolate apps heavily, but they differ in kernel base, hardware roots of trust, and distribution control.

```mermaid
flowchart TD
    subgraph Android["Android OS Stack"]
        A1["System and User Apps"]
        A2["Java API Framework (Activities, Providers, Intents)"]
        A3["Android Runtime (ART) and HAL"]
        A4["Native C/C++ Libraries (SQLite, BoringSSL)"]
        A5["Modified Linux Kernel (UID Sandbox, SELinux, Binder IPC)"]
        A1 --> A2 --> A3 --> A4 --> A5
    end

    subgraph iOS["iOS Stack"]
        I1["App Store and Enterprise Apps"]
        I2["Cocoa Touch and System Frameworks"]
        I3["Media and Core Services (Keychain, Data Protection)"]
        I4["Darwin / XNU Kernel (Mandatory Code Signing, Sandbox)"]
        I5["Hardware BootROM and Secure Enclave Processor (SEP)"]
        I1 --> I2 --> I3 --> I4 --> I5
    end
```

| Dimension | Android | iOS |
| :--- | :--- | :--- |
| **Kernel & Runtime** | Modified Linux kernel with **ART** running `.dex` bytecode | **Darwin / XNU** (Mach) kernel running **Mach-O** native binaries |
| **App Sandboxing** | Unique Linux UID per app plus **SELinux** mandatory access control | Containerized directories enforced by kernel sandbox profiles |
| **App Distribution** | Google Play, OEM stores, enterprise stores, and sideloading | Primarily App Store; strict Apple code signing and FairPlay DRM |
| **Hardware Key Isolation** | **Android Keystore** backed by TEE or StrongBox secure element | **Secure Enclave Processor (SEP)** dedicated cryptographic coprocessor |
| **Update Consistency** | Fragmented across OEMs and carriers (mitigated partly by Project Mainline) | Centralized updates directly from Apple across supported hardware |

---

## 2. OWASP Mobile Top 10 (2024)

The **OWASP Mobile Top 10 (2024)** replaces the 2016 edition and reflects modern supply-chain, credential, and privacy risks.

| ID | Risk Category (2024) | Core Weakness | Primary Defensive Control |
| :--- | :--- | :--- | :--- |
| **M1** | **Improper Credential Usage** | Hardcoded API keys, tokens, or credentials inside app packages | Backend token exchange and short-lived secrets |
| **M2** | **Inadequate Supply Chain Security** | Vulnerable third-party SDKs, tampered build pipelines, untrusted libraries | SBOM tracking, signed builds, SDK vetting |
| **M3** | **Insecure Authentication/Authorization** | Weak session checks or client-side-only access decisions | Server-side enforcement and strong MFA |
| **M4** | **Insufficient Input/Output Validation** | Unvalidated Intent, deep-link, WebView, or API inputs | Strict server and client schema validation |
| **M5** | **Insecure Communication** | Cleartext traffic, weak TLS settings, missing hostname/certificate checks | TLS 1.3, ATS/Network Security Config, pinning |
| **M6** | **Inadequate Privacy Controls** | Over-collection of PII, location, contacts, or silent telemetry leaks | Data minimization, consent prompts, least privilege |
| **M7** | **Insufficient Binary Protections** | Unprotected binaries easy to inspect or tamper with offline | Code shrinking/obfuscation, integrity attestation |
| **M8** | **Security Misconfiguration** | Debug flags enabled, permissive exports, insecure backups left on | Hardened release builds and manifest audits |
| **M9** | **Insecure Data Storage** | Plaintext tokens or personal records in preferences, SQLite, or logs | Keystore/Keychain encryption and log redaction |
| **M10** | **Insufficient Cryptography** | Weak algorithms, static keys, or unsafe cipher modes | Platform-vetted AEAD cryptography and CSPRNGs |

---

## 3. Android APK Anatomy and Signing Schemes

An **Android Package (`.apk`)** is a ZIP archive that bundles executable bytecode, resources, native code, metadata, and cryptographic signatures.

```mermaid
flowchart LR
    APK["app.apk (ZIP Archive)"] --> M["AndroidManifest.xml (Permissions and Components)"]
    APK --> D["classes.dex (ART / Dalvik Bytecode)"]
    APK --> R["res/ and resources.arsc (Layouts, Strings, Assets)"]
    APK --> L["lib/ (Native .so by CPU ABI)"]
    APK --> S["META-INF/ (Signing Metadata and Certs)"]
```

| APK Component | Purpose | Security Review Focus |
| :--- | :--- | :--- |
| **`AndroidManifest.xml`** | Declares package name, permissions, SDK targets, and app components | Excessive permissions, `android:exported`, `debuggable`, `allowBackup` |
| **`classes.dex`** | Compiled Java/Kotlin bytecode executed by ART | Hardcoded secrets, auth logic, crypto usage, WebView settings |
| **`res/` & `resources.arsc`** | XML layouts, string tables, icons, and network security config | Embedded URLs/keys in `strings.xml`, permissive cleartext config |
| **`lib/`** | Native C/C++ shared libraries (`arm64-v8a`, `armeabi-v7a`, `x86_64`) | Memory safety, embedded keys, native integrity checks |
| **`META-INF/`** | v1 signature files (`MANIFEST.MF`, `CERT.SF`, `CERT.RSA`) | Valid signing certificate and release vs. debug key identity |

### Android APK Signing Schemes (v1–v4)

| Scheme | Introduced | What It Protects | Key Exam Trait |
| :--- | :--- | :--- | :--- |
| **v1 (JAR Signing)** | Android 1.0 | Individual file entries listed in `META-INF/` | Does not protect ZIP metadata/unlisted archive sections |
| **v2 (Full APK Signature)** | Android 7.0 | Entire APK binary block except the signing block | Faster verification; detects archive tampering |
| **v3 (Key Rotation)** | Android 9 | Full APK plus proof-of-rotation chain | Allows safe signing-key rotation over time |
| **v4 (Streaming)** | Android 11 | Generates separate `.idsig` signature file | Enables incremental ADB installs for large packages |

---

## 4. Android Security Concepts

| Concept | Plain-English Definition | Key Security Risk |
| :--- | :--- | :--- |
| **Rooting** | Gaining privileged `root` access (traditional `/system` edits or **systemless** tools like **Magisk** patching boot images) | Breaks app sandbox assumptions and enables inspection of private app storage |
| **ADB (Android Debug Bridge)** | Developer bridge over USB/TCP used to install packages, view logs, and pull permitted files | Leaving USB/wireless debugging enabled exposes devices to unauthorized access |
| **Exported Components** | Activities, Services, Broadcast Receivers, or Content Providers with `android:exported="true"` | Any installed app can invoke exposed components lacking permission checks |
| **Intents** | Messaging objects routing actions inside an app or across apps (**explicit** targets a class; **implicit** matches an action) | Implicit Intents can leak sensitive data to unintended receivers or trigger spoofed actions |
| **Content Providers** | Structured URI-based interfaces (`content://`) sharing data between apps | Improperly scoped queries or file handlers risk unauthorized data access |
| **WebView Risks** | Embedded browser views rendering web content inside native apps | Enabling unnecessary JavaScript bridges, broad file access, or untrusted URLs widens exposure |
| **SharedPreferences & SQLite** | Local XML key-value files and embedded relational databases inside `/data/data/<pkg>/` | Storing session tokens or PII in plaintext exposes data on rooted devices or backups |

> [!NOTE]
> Starting in **Android 12 (API 31)**, any component declaring an `<intent-filter>` must explicitly set `android:exported="true"` or `"false"`, reducing accidental component exposure.

---

## 5. iOS Security Concepts

| Security Feature | Role in iOS | Exam / Defender Takeaway |
| :--- | :--- | :--- |
| **Secure Enclave Processor (SEP)** | Isolated hardware coprocessor with its own microkernel and encrypted memory | Processes Face ID/Touch ID and protects hardware-bound keys even if the main OS is compromised |
| **Keychain** | Encrypted database storing passwords, certificates, and tokens | Accessibility flags (e.g., unlocked-only vs. after-first-unlock) govern exposure while locked |
| **Data Protection Classes** | Per-file hardware-wrapped encryption tied to device passcode state | `Complete` locks data whenever screen locks; `Protected Until First User Auth` persists after first unlock; `No Protection` omits passcode-tied locking |
| **Jailbreaking** | Removing OS code-signing and sandbox restrictions for `root` access | **Untethered** (persists across reboot), **Semi-Untethered** (reboot clears it; re-applied via on-device app), **Tethered** (requires PC to boot) |
| **Hardware BootROM Flaw** | **Checkm8** affects read-only BootROM in Apple **A5–A11** chips | Because BootROM is fused in silicon, OS updates cannot patch it on those older devices |
| **App Store Signing & FairPlay** | Mandatory kernel-verified signatures plus DRM encryption on App Store downloads | Unsigned/unauthorized binaries will not launch on non-jailbroken devices |
| **`.ipa` & `Info.plist` Inspection** | `.ipa` ZIP holds `Payload/<App>.app/`, Mach-O binary, and `Info.plist` | Auditors inspect `Info.plist` for App Transport Security (`NSAppTransportSecurity`) exemptions, URL schemes, and privacy usage strings |

---

## 6. Common Mobile Attack Vectors

| Attack Vector | How It Happens (Conceptual) | Real-World Impact |
| :--- | :--- | :--- |
| **Hardcoded Secrets** | API tokens, cloud keys, or static encryption keys left inside app bundles | Unauthorized backend or cloud access |
| **Weak TLS / No Pinning** | Cleartext HTTP, disabled cert validation, or missing pinning/ATS rules | Interception of sensitive traffic on untrusted networks |
| **Insecure Local Storage** | Tokens, PII, or PII-bearing logs written unencrypted to disk or backups | Account takeover after device loss or compromise |
| **Malicious Apps & Overlay Attacks** | Sideloaded or trojanized apps abusing accessibility/overlay permissions | Fake login screens capturing credentials or OTPs |
| **Smishing & SIM Swapping** | Deceptive SMS links or carrier social engineering transferring a victim's number | Credential phishing and SMS-based MFA interception |
| **Malicious Profiles & MDM Bypass** | Phished `.mobileconfig` profiles routing traffic through rogue proxies/VPNs, or device tampering evading client checks | Traffic interception and loss of corporate policy compliance |

---

## 7. Static vs Dynamic Assessment Overview

Authorized mobile assessments combine **static review** (inspecting the packaged app at rest) with **dynamic testing** (observing behavior and network traffic while it runs in a controlled lab).

```mermaid
flowchart LR
    S["1. Static Analysis (At Rest)"] --> D["2. Dynamic Analysis (In Lab Runtime)"]
    D --> N["3. API and Network Review"]
    N --> F["4. Hardening and Retest"]
```

| Stage | Representative Tools | Conceptual Purpose |
| :--- | :--- | :--- |
| **Automated Static Audit** | **MobSF** | Scans APK/IPA manifests, permissions, weak crypto indicators, and embedded strings automatically |
| **Decompilation & Code Review** | **JADX-GUI**, **apktool** | `JADX-GUI` reconstructs readable Java/Kotlin for review; `apktool` decodes resources and Smali representation |
| **IPC & Manifest Review** | **Drozer** (conceptual) | Maps exported Android components and permission boundaries during authorized lab audits |
| **Runtime Observation** | **Frida**, **Objection** (conceptual) | Instruments authorized test apps in memory to validate whether client-side integrity and TLS checks behave as designed |
| **Transport Interception** | **Burp Suite** | Reviews HTTPS API authentication, authorization, input validation, and session handling through a trusted lab proxy |

---

## CEH v13 AI Perspective

- **AI for Defenders:** Automated triage flags risky SDK updates, anomalous permission combinations, phishing SMS patterns (on-device smishing filtering), and runtime risk signals for adaptive access decisions.
- **AI Risks on Mobile:** Attackers use generative tools to craft persuasive, localized smishing lures and clone legitimate app UI wording faster—making **phishing-resistant MFA (FIDO2/Passkeys)** essential over SMS OTPs.

---

## Defense, Hardening & Detection Engineering

High-level defensive alignment maps to three core priorities: **preventing untrusted code execution**, **protecting data and communications**, and **monitoring device and API anomalies**.

| Control Layer | Recommended Engineering Practice |
| :--- | :--- |
| **Enterprise Management** | Deploy **MDM** (device policy & OS updates), **UEM** (unified laptop/mobile governance), and **MAM** (app-level PINs, copy/paste blocks, encrypted corporate data without touching personal apps) |
| **Hardware-Backed Keys** | Store tokens and keys inside **Android Keystore** or **iOS Keychain / Secure Enclave**—never in plaintext preferences, SQLite, or logs |
| **Device & App Attestation** | Enforce **Google Play Integrity API** and **Apple App Attest** on backend servers rather than trusting client-side boolean checks alone |
| **Transport Security** | Require **TLS 1.2/1.3**, disable cleartext traffic via Network Security Config / ATS, and use **certificate pinning** with planned backup pins and rotation |
| **BYOD & Loss Response** | Separate corporate apps via **Android Work Profile / iOS managed containers**; enable **selective corporate wipe** for BYOD and full **remote wipe** for company-owned devices |
| **Runtime & API Monitoring** | Monitor backend APIs for impossible travel, replayed tokens, outdated app versions, and failed attestation verdicts |

---

## High-Yield Exam Traps & Quick Distinctions

| Trap / Pair | Quick Distinction |
| :--- | :--- |
| **`apktool` vs. `JADX-GUI`** | `apktool` decodes resources and **Smali**; `JADX-GUI` decompiles readable **Java/Kotlin** source for human inspection. |
| **MDM vs. MAM vs. UEM** | **MDM** controls the *whole device*; **MAM** protects *only corporate apps/data* (ideal for BYOD); **UEM** unifies mobile and desktop management. |
| **Untethered vs. Semi-Untethered vs. Tethered** | **Untethered** survives reboot on its own; **Semi-Untethered** re-applies via an on-device app after reboot; **Tethered** needs a computer to boot. |
| **Checkm8 Scope** | Unpatchable **BootROM** hardware flaw on Apple **A5–A11** chips only (fixed in A12+ silicon). |
| **APK v1 vs. v2 Signing** | **v1** signs individual JAR entries; **v2** signs the *entire APK archive* for stronger tamper detection. |
| **Data Protection Classes** | `Complete` requires an unlocked device; `Protected Until First User Auth` permits access after first unlock post-boot. |

---

## Practice Check (3 Original 312-50-Style Questions)

**Q1.** A security analyst reviews a decompiled Android release package and wants to check whether any Activities or Content Providers can be invoked by unrelated apps on the same device without holding a custom permission. Which file should be inspected first?
- A. `resources.arsc`
- B. `AndroidManifest.xml`
- C. `META-INF/CERT.RSA`
- D. `lib/arm64-v8a/`

<details>
<summary>Conceptual Walkthrough</summary>

`AndroidManifest.xml` declares all four Android application components along with their `android:exported` attribute and required permissions. Auditing exported flags and intent filters there is always the starting point for identifying unintended cross-app exposure before deeper code review.

</details>

**Q2.** An enterprise wants employees to access corporate email and documents on personal smartphones (BYOD) with encrypted separation, app-level PINs, and the ability to erase *only* company data when someone leaves—without wiping personal photos. Which approach best fits?
- A. Disabling Screen Locks globally
- B. MAM with containerization and selective wipe
- C. Full factory remote wipe only
- D. Relying solely on SMS OTP codes

<details>
<summary>Conceptual Walkthrough</summary>

Mobile Application Management (MAM) combined with containerization isolates corporate apps and data inside an encrypted workspace separate from personal apps. Selective wipe removes only that managed container while respecting employee privacy on personal devices.

</details>

**Q3.** Why can Apple not eliminate the Checkm8 vulnerability on older A5–A11 iOS devices using a standard software update?
- A. It resides in the user's `Info.plist` file
- B. It resides in immutable read-only BootROM silicon code
- C. It is caused by a weak Wi-Fi password
- D. It exists only in App Store applications

<details>
<summary>Conceptual Walkthrough</summary>

BootROM is the initial hardware root-of-trust code burned into read-only memory during chip fabrication. Because it cannot be rewritten after manufacturing, flaws in BootROM require revised hardware silicon rather than software patches.

</details>

---

## Related Repository Resources

- [Android Pentesting Part 1 — Introduction, APK Analysis, JADX & MobSF](../../Android_pentest/Introduction,%20APK%20Analysis,%20JADX%20&%20MobSF/README.md)
- [Android Pentesting Part 4 (Frida & SSL Pinning)](../../Android_pentest/Android%20Pentesting%20Part%204%20System%20Certificates,%20Rooted%20Interception%20and%20Bypassing%20SSL%20Pinning%20with%20Frida/README.md)
- [CEH v13 Exam Pattern & Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
- [CEH v13 Module Hub](../README.md)

---

<div align="center">

[⬅️ Previous: Module 16 — Hacking Wireless Networks](../Module%2016/README.md) • [🏠 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [Next: Module 18 — IoT and OT Hacking ➡️](../Module%2018/README.md)

</div>
