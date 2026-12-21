<div align="center">

# ⭐ CEH v13 — Module 17: Important & Commonly Tested Questions
### Hacking Mobile Platforms • High-Yield Blueprint Concepts • Exam Traps • Quick Checklist

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 7 — Mobile Platform, IoT, and OT Hacking (`12 / 125 questions` • `9.6%` • Medium Priority)**, shared across Modules 17–18. Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **Android Sandbox** | Unique Linux **`UID`** per app • Packages = `.apk` / `.aab` (`AndroidManifest.xml`, `classes.dex`) |
| **iOS Security** | Kernel sandbox + code signing • Packages = `.ipa` (`Info.plist`) • **SEP** (Secure Enclave) + Keychain |
| **Android Keystore / StrongBox** | Hardware-backed key storage (TEE) — *never* plain `SharedPreferences` |
| **Rooting vs. Jailbreaking** | Removes OS sandbox & trust boundaries on Android vs. iOS |
| **OWASP Mobile `M1`** | Improper credential usage — **never hardcode API secrets in client apps** |
| **OWASP Mobile `M8` / `M9`** | Misconfigs (exported components / debug flags) & Insecure data storage |
| **TLS Pinning** | Rejects unexpected CAs even if installed on the device |
| **Core Assessment Tools** | `MobSF` (auto SAST/DAST), `JADX-GUI` (DEX decompile), `ADB` (debug bridge), `Frida` (runtime) |
| **MDM vs. MAM** | Full-device management vs. work-app-only containers (BYOD friendly) |
| **Attestation** | Google **Play Integrity** & Apple **App Attest** verify genuine untampered devices |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **Why is hardcoding secrets inside an APK/IPA never safe even if Base64-encoded?**  
   Anyone can decompile the package with `JADX-GUI` or unzip it; privileged secrets belong strictly on a backend server.
2. **What is the core security risk of rooting or jailbreaking a managed phone?**  
   It breaks OS sandboxing and code-signing boundaries, letting untrusted apps tamper with protected data and MDM controls.
3. **Which file lists Android permissions and exported components?**  
   **`AndroidManifest.xml`** — always audit `android:exported="true"` flags carefully.
4. **Compare Android Keystore vs. plain `SharedPreferences`.**  
   Keystore uses hardware/TEE-backed isolation; plain `SharedPreferences` writes readable XML files in app storage.
5. **What is the Apple hardware equivalent protecting keys and biometrics?**  
   **Secure Enclave Processor (SEP)** paired with Keychain Data Protection classes.
6. **What is the difference between MDM and MAM on BYOD phones?**  
   MDM controls the entire device; MAM secures only **corporate apps/containers** while respecting personal privacy.
7. **When should teams use selective wipe vs. full device wipe?**  
   **Selective wipe** on personal BYOD phones; **full wipe** on lost/retired company-owned devices.
8. **Why do mobile banking apps deploy TLS certificate pinning?**  
   To prevent MitM interception even when rogue CAs are trusted inside the OS store.
9. **What does `MobSF` do in mobile security reviews?**  
   Automates static and dynamic inspection of Android `.apk` and iOS `.ipa` binaries.
10. **What risk does an unsafe Android `WebView` JavaScript bridge pose?**  
    Untrusted web scripts inside the `WebView` may invoke exposed native app methods unexpectedly.
11. **What verifies a mobile app is running on a genuine, untampered device?**  
    **Google Play Integrity API** (Android) and **Apple App Attest** (iOS).
12. **What happens if sensitive auth tokens appear in `logcat`?**  
    Co-located debugging tools or backups can expose active session credentials; strip secrets from production logs.

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Encoding/obfuscating secrets inside APKs | Move privileged keys **strictly server-side** |
| Thinking `android:exported="true"` is harmless | Exposes sensitive components to other installed apps |
| Using full wipe on personal BYOD phones unnecessarily | Use **MAM + selective corporate wipe** |
| Disabling TLS validation in release builds | Always enforce valid TLS (+ rotation-safe pinning) |
| Assuming obfuscation stops dynamic analysis | Runtime tools verify behavior regardless of renaming |

---

## 4. Must-Memorize Quick Checklist

- [ ] **Android:** `.apk` • `AndroidManifest.xml` • `classes.dex` • `UID` sandbox • **Keystore/TEE** • `ADB`/`JADX-GUI`
- [ ] **iOS:** `.ipa` • `Info.plist` • **SEP / Keychain** • Jailbreak risk
- [ ] **Enterprise:** `MDM` / `UEM` / `MAM` • Selective wipe • **Play Integrity / App Attest**

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
