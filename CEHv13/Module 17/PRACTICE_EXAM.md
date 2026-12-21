<div align="center">

# 🎯 CEH v13 — Module 17: Hacking Mobile Platforms Practice Examination
### 30 Original Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational questions** align with **CEH Exam Blueprint v5.0 — Domain 7: Mobile Platform, IoT, and OT Hacking (`12 / 125`, `9.6%`, Medium Priority, shared across Modules 17–18)**. Attempt every item before reading the conceptual review at the end. All example addresses use reserved **RFC 5737** ranges.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** How does **Android** enforce baseline isolation between separate installed applications?
- A) Sharing one global admin folder for all apps
- B) Assigning each app a unique Linux User Identifier (`UID`) sandbox
- C) Disabling filesystem permissions entirely
- D) Running all apps inside one browser tab

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Android's Linux kernel assigns distinct UIDs per application so apps cannot read each other's private storage by default.

</details>

**Q2.** Which dedicated Apple hardware chip safeguards cryptographic keys and biometric data on modern iOS devices?
- A) Secure Enclave Processor (SEP)
- B) Open DNS Cache
- C) Legacy Floppy Controller
- D) Public Wi-Fi Radio

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Apple's Secure Enclave Processor isolates cryptographic keys and biometrics inside dedicated tamper-resistant hardware.

</details>

**Q3.** Which hardware-backed API stores sensitive cryptographic keys safely on Android?
- A) Plaintext `strings.xml`
- B) Android Keystore / StrongBox (Trusted Execution Environment)
- C) Public SD card folder
- D) Unencrypted logcat buffer

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Android Keystore/StrongBox protects cryptographic material outside regular app data files.

</details>

**Q4.** Which file inside an Android **APK** declares permissions, application components, and `exported` flags?
- A) `AndroidManifest.xml`
- B) `README.txt`
- C) `robots.txt`
- D) `index.css`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** `AndroidManifest.xml` acts as the control descriptor listing permissions, components, intent filters, and export exposure.

</details>

**Q5.** What is the primary risk of setting `android:exported="true"` unnecessarily on a sensitive Android Activity or Content Provider?
- A) Lower screen brightness
- B) Other apps installed on the device can invoke or read that component without intended authorization
- C) Automatic battery drain only
- D) Slower cellular speeds

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Exporting internal components needlessly allows unrelated apps on the same phone to interact with sensitive workflows.

</details>

**Q6.** Under **OWASP Mobile Top 10 (2024)**, why is **hardcoding an API secret inside a mobile app binary** (`M1`) always unsafe?
- A) Client binaries shipped to user devices can be decompiled and inspected easily
- B) Mobile apps cannot read strings over 16 characters
- C) TLS breaks hardcoded values
- D) App stores delete all strings automatically

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Reverse engineering recovers anything shipped inside client packages; privileged secrets belong strictly on backend servers.

</details>

**Q7.** What is the primary security risk of **rooting (Android)** or **jailbreaking (iOS)** corporate devices?
- A) Disables touchscreen calibration
- B) Breaks OS app sandboxing, code-signing checks, and trust boundaries
- C) Turns Wi-Fi into Bluetooth
- D) Permanently deletes DNS records

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Privilege-boundary removal lets untrusted code bypass sandboxes, tamper with apps, and access protected stores.

</details>

**Q8.** Which **certificate defense** ensures a mobile app rejects rogue Certificate Authorities even if installed on a device?
- A) TLS certificate / public-key pinning (with safe rotation planning)
- B) Disabling HTTPS checks entirely
- C) Base64-encoding JSON traffic
- D) Using plaintext HTTP port `80`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Certificate/public-key pinning verifies exact expected server identity beyond default system trust stores.

</details>

**Q9.** Which storage location risks exposing sensitive tokens on Android when written without encryption (`M9`)?
- A) Plaintext `SharedPreferences`, unencrypted SQLite databases, logs, or external cache
- B) Hardware StrongBox Keystore
- C) Server-side KMS vault
- D) Offline encrypted backups

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Unencrypted local files, logs, and caches expose secrets to backups, compromised devices, or root inspection.

</details>

**Q10.** Which Android utility lets authorized testers inspect devices, install lab packages, pull logs (`logcat`), and open shells over USB or emulator links?
- A) Android Debug Bridge (`ADB`)
- B) `snmpwalk`
- C) `tracert`
- D) `showmount`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** ADB serves as the standard diagnostic bridge for Android device/emulator inspection in authorized testing.

</details>

**Q11.** Which automated platform performs **static and dynamic security analysis** on uploaded APK and IPA mobile packages?
- A) Mobile Security Framework (`MobSF`)
- B) `tcpdump`
- C) `dig`
- D) `whois`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** MobSF automates initial static and dynamic review workflows across Android and iOS builds.

</details>

**Q12.** Which tool decompiles Android **DEX** bytecode inside an APK into readable Java-like source for authorized code review?
- A) `JADX-GUI`
- B) `nslookup`
- C) `nbtstat`
- D) `smtp-user-enum`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** JADX-GUI reconstructs readable source views from Android DEX bytecode for static auditing.

</details>

**Q13.** What role do **dynamic instrumentation frameworks** (such as Frida) play in authorized mobile assessments?
- A) Test runtime behavior, certificate pinning, and tamper resilience inside live lab apps
- B) Assign DHCP IP addresses
- C) Print physical badges
- D) Replace backend databases

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Runtime instrumentation validates how apps defend against pinning bypasses and client-side tampering during authorized reviews.

</details>

**Q14.** Which enterprise solution manages **corporate policies, compliance, encryption, and remote wipe** across company or BYOD smartphones?
- A) MDM / UEM (Mobile Device / Unified Endpoint Management)
- B) Open guest Wi-Fi
- C) Plaintext FTP
- D) Public DNS resolvers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** MDM/UEM centralizes policy enforcement, compliance verification, patching, and remote wipe across fleets.

</details>

**Q15.** What distinguishes **Mobile Application Management (MAM)** from full device **MDM** in BYOD environments?
- A) MAM isolates and manages only the *work apps and data* rather than controlling the entire personal phone
- B) MAM disables cellular calling
- C) MDM cannot wipe corporate data
- D) Both are identical hardware routers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** App-level management keeps BYOD personal privacy intact while still protecting containerized business data.

</details>

**Q16.** Which platform attestation services verify whether an app runs on an untampered, genuine device OS?
- A) Google Play Integrity API and Apple App Attest
- B) Public `robots.txt` files
- C) Unauthenticated WHOIS records
- D) Legacy WEP keys

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Platform attestation confirms device integrity and genuine app binaries to backend APIs.

</details>

**Q17.** What security hazard arises when an Android **`WebView`** enables JavaScript and exposes bridges to untrusted web content?
- A) Faster image loading only
- B) Cross-site script risk escalating into unintended native app method exposure
- C) Automatic DNSSEC signing
- D) Lower cellular latency

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Unchecked `WebView` bridges expose native functionality to untrusted web scripts loaded inside the container.

</details>

**Q18.** Why should mobile apps **never disable TLS hostname or certificate validation** in production builds?
- A) Allows trivial Man-in-the-Middle interception of credentials and API data on untrusted networks
- B) Breaks JPEG rendering
- C) Disables push notifications
- D) Prevents screen rotation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Weakened TLS validation enables silent interception of logins and tokens on public or shared networks.

</details>

**Q19.** Which **iOS package** format contains compiled Mach-O executables and `Info.plist` metadata?
- A) `.ipa`
- B) `.msi`
- C) `.exe`
- D) `.bat`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** iOS applications ship as signed `.ipa` archives housing Mach-O binaries and `Info.plist` configuration.

</details>

**Q20.** Why is **selective corporate wipe** preferred on employee-owned **BYOD** devices when staff resign?
- A) Removes *only corporate apps, keys, and email containers* while preserving personal photos and messages
- B) Leaves corporate secrets accessible forever
- C) Publishes personal contacts online
- D) Disables device encryption

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Selective wipe clears corporate containers cleanly upon offboarding without touching employees' personal content.

</details>

---

## Part B — 5 Scenario-Based Questions

**Q21.** During an authorized APK review, an engineer finds a cloud storage secret key stored inside `strings.xml` after Base64 encoding. What remediation resolves the vulnerability?
- A) Base64-encode it twice
- B) Move privileged credentials strictly to a trusted backend API and issue short-lived per-user tokens
- C) Rename `strings.xml` to `notes.xml`
- D) Lower the app font size

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Encoding offers no secrecy; moving privileged credentials server-side eliminates client-side key leakage permanently.

</details>

**Q22.** A bank's mobile app allows sensitive requests on a lab device (`192.0.2.0/24`) even when a custom untrusted CA is installed and TLS checks are disabled in QA code left inside production. What fixes apply?
- A) Enforce strict TLS verification, strip debug/QA overrides from release builds, and consider certificate pinning with rotation
- B) Switch to plaintext HTTP
- C) Disable login timeouts
- D) Store passwords in `logcat`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Release builds must enforce full certificate validation without QA bypasses, optionally adding rotation-safe pinning.

</details>

**Q23.** An employee loses a personal BYOD phone containing a corporate email app. Which pre-configured control protects company data cleanly without wiping personal family photos?
- A) MAM containerization with **selective remote corporate wipe**
- B) Ignoring the loss permanently
- C) Turning off corporate MFA
- D) Sharing the email password internally

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Containerized MAM plus selective wipe resolves lost-BYOD risk while respecting personal privacy.

</details>

**Q24.** Auditors discover an Android app stores auth tokens unencrypted inside `SharedPreferences` and logs full API headers via `logcat`. Which two fixes resolve both defects?
- A) Store tokens via **Android Keystore**-backed encryption and strip sensitive fields from production logs
- B) Move tokens to the public SD card
- C) Keep logging enabled for debugging forever
- D) Add comments warning attackers not to read logs

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Hardware-backed encrypted storage and log hygiene eliminate local plaintext exposure of session tokens.

</details>

**Q25.** A mobile team finds their healthcare app leaves an exported Content Provider accessible to any co-installed app without permission guards. What change closes the exposure?
- A) Set `android:exported="false"` (or enforce strict signature-level permissions) and validate queries
- B) Grant full storage permissions globally
- C) Switch the backend to Telnet
- D) Disable device passcodes

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Marking internal providers non-exported (or requiring signature-level permissions) closes cross-app data leakage.

</details>

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How does **rooting (Android)** differ from **jailbreaking (iOS)**?
- A) Both remove OS security boundaries—rooting elevates privileges on Linux-based Android; jailbreaking bypasses Apple code-signing and sandboxing on iOS
- B) Rooting protects data; jailbreaking encrypts Wi-Fi
- C) Jailbreaking applies only to Windows laptops
- D) Neither affects app sandboxing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Both dismantle OS isolation guarantees on their respective Android and iOS platforms.

</details>

**Q27.** How does **MDM** differ from **MAM**?
- A) MDM governs the entire device (OS policies, full wipe); MAM governs strictly work apps and containerized corporate data
- B) MAM controls router VLANs only
- C) MDM inspects SQL queries only
- D) Both disable mobile encryption

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Scope differentiates full-device MDM control from app-containerized MAM governance.

</details>

**Q28.** How does **static mobile analysis** differ from **dynamic mobile analysis**?
- A) Static inspects decompiled APK/IPA files without running the app; dynamic observes live behavior, memory, and traffic while running
- B) Static runs strictly in production app stores
- C) Dynamic cannot inspect network traffic
- D) Both are identical processes

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Offline package inspection defines static review; observing live execution defines dynamic testing.

</details>

**Q29.** How does **Android Keystore** compare to **`SharedPreferences`** for secret storage?
- A) Keystore isolates keys in hardware-backed/TEE storage; plain `SharedPreferences` writes readable XML files inside app storage
- B) `SharedPreferences` encrypts inside dedicated hardware chips automatically
- C) Keystore saves data onto public SD cards
- D) Both offer identical tamper resistance

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Hardware-isolated key storage protects secrets far more strongly than plaintext preference XML files.

</details>

**Q30.** How does **full device wipe** differ from **selective corporate wipe**?
- A) Full wipe erases the entire phone (ideal for company-owned devices); selective wipe removes only enterprise apps and data (ideal for BYOD)
- B) Selective wipe deletes personal photos only
- C) Full wipe affects only browser bookmarks
- D) Both leave corporate email intact

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Device ownership determines wipe scope: company-owned hardware uses full wipe; BYOD uses selective wipe.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[⬅️ Module 16 Exam](../Module%2016/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [➡️ Module 18 Exam](../Module%2018/PRACTICE_EXAM.md)**

</div>
