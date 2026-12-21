# CEH v13 — Module 07: Malware Threats — Practice Exam

[Module 07 Guide](./README.md) • [Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [CEH v13 Hub](../README.md) • [Exam Pattern & Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

> **Scope & Safety Note:** All 30 items below are original educational questions aligned with **Certified Ethical Hacker (CEH) v13 (312-50) Blueprint v5.0 — Domain 3 (System Hacking Phases & Attacks): 19 / 125 questions (15.2% / ~15% rounded), HIGH Priority** (shared across Modules 05–07). Any example addresses follow **Request for Comments (RFC) 5737** documentation ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`). No live malware artifacts or attack signatures appear in this document.

---

## Part A — Multiple-Choice Questions (`Q1`–`Q20`)

### Q1
Which characteristic most clearly separates a **worm** from a traditional **virus**?

- A) A worm attaches itself inside a legitimate host executable and waits for a user to open it
- B) A worm operates as a standalone program capable of spreading autonomously across networks without user interaction
- C) A worm relies strictly on hardware keystroke interception rather than network connectivity
- D) A worm never consumes network bandwidth or system memory during propagation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Traditional viruses rely on attaching to host files and typically require human execution to propagate, whereas worms are standalone programs that spread autonomously across networks and frequently cause traffic congestion.

</details>

### Q2
A utility advertised as a free PDF converter secretly opens an unauthorized backdoor when installed, yet it never replicates itself into other files or across the subnet. How is this threat classified?

- A) Trojan horse
- B) Boot-sector virus
- C) Autonomous worm
- D) Cryptojacker

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Trojans conceal hostile functionality behind apparently legitimate software using social engineering and do not self-replicate like viruses or worms.

</details>

### Q3
An incident responder investigates a compromised endpoint exhibiting unauthorized interactive screen access, remote file browsing, and webcam activation directed over an outbound Command-and-Control (C2) channel. Which malware category matches this behavior?

- A) Adware
- B) Remote Access Trojan (RAT)
- C) Logic bomb
- D) Cavity virus

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Remote Access Trojans (RATs) establish an interactive client-server C2 session allowing full remote desktop, file-system, and peripheral control over compromised endpoints.

</details>

### Q4
Why does modern **ransomware** typically combine symmetric encryption (such as Advanced Encryption Standard, AES) with asymmetric encryption (such as Rivest-Shamir-Adleman, RSA) in a hybrid model?

- A) Symmetric encryption avoids the need for decryption keys during recovery
- B) Asymmetric encryption runs faster across terabytes of local files than symmetric ciphers
- C) Symmetric encryption processes large volumes of files rapidly while asymmetric encryption protects the symmetric session key
- D) Hybrid encryption prevents operating systems from logging file-access metadata

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Hybrid encryption pairs high-speed symmetric ciphers for bulk file processing with asymmetric public-key protection over the per-session key so decryption remains restricted without slowing encryption.

</details>

### Q5
In a **double extortion** ransomware incident, what additional pressure tactic do threat actors apply beyond encrypting endpoint and server files?

- A) Deleting only temporary browser cache entries prior to encryption
- B) Exfiltrating sensitive organizational data before encryption and threatening public release
- C) Upgrading endpoint firmware to disable physical power buttons
- D) Flooding internal printers with ransom instructions via Simple Mail Transfer Protocol (SMTP)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Double extortion layers prior data exfiltration and leak threats onto file encryption so victims face reputational and regulatory pressure even when clean backups exist.

</details>

### Q6
Which statement accurately contrasts a **User-Mode (Ring 3) rootkit** with a **Kernel-Mode (Ring 0) rootkit**?

- A) Ring 3 rootkits intercept standard Application Programming Interface (API) calls in user space, while Ring 0 rootkits alter privileged operating system (OS) kernel structures
- B) Ring 3 rootkits load from Unified Extensible Firmware Interface (UEFI) flash storage before power-on self-test completes
- C) Ring 0 rootkits cannot conceal running processes or network sockets from user-space utilities
- D) Ring 3 rootkits require physical access to the motherboard to remain active

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Privilege boundaries separate Ring 3 user-mode interception of application APIs from Ring 0 kernel-mode alteration of core OS structures, making kernel tampering deeper and harder to inspect from standard tools.

</details>

### Q7
What defines a **bootkit** compared with an ordinary OS-level rootkit?

- A) It runs solely inside web browser extension sandboxes
- B) It infects the Master Boot Record (MBR), Volume Boot Record (VBR), or UEFI firmware to initialize before the OS and endpoint security agents start
- C) It distributes pop-up advertisements without modifying disk records
- D) It is limited to removable USB storage devices running legacy file allocation tables

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Bootkits persist in MBR, VBR, or UEFI firmware so they initialize ahead of the OS kernel and weaken OS-resident detection controls from startup onward.

</details>

### Q8
A former administrator planted dormant code in a payroll script scheduled to execute only when their user account status flips to inactive. It makes no copies of itself. Which threat type is this?

- A) Multipartite virus
- B) Logic bomb
- C) Macro worm
- D) Spyware

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Logic bombs remain dormant until a specific condition or insider-defined trigger occurs, and unlike viruses or worms they do not self-replicate.

</details>

### Q9
Why do traditional hash- and file-signature antivirus scanners frequently miss **fileless malware** using **Living-off-the-Land Binaries (LOLBins)**?

- A) Fileless malware requires disabling the central processing unit (CPU) cache before launching
- B) It operates primarily in random-access memory (RAM) and repurposes legitimate, digitally signed OS utilities without dropping a conventional executable file
- C) Signed OS binaries are excluded from operating system process auditing and network logs
- D) LOLBins bypass Transport Layer Security (TLS) certificate validation automatically

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Fileless threats reside primarily in memory or script stores and repurpose signed native OS utilities (LOLBins), minimizing on-disk artifacts visible to traditional file-signature engines.

</details>

### Q10
Which set of assets is the primary collection target of a typical **infostealer**?

- A) Disk partition tables and router routing caches
- B) Browser session cookies, saved passwords, cryptocurrency wallets, and authentication tokens
- C) Printer spool metadata and Dynamic Host Configuration Protocol (DHCP) pool timers
- D) Physical hardware serial numbers etched onto power supplies

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Infostealers prioritize high-value session and authentication artifacts—such as cookies, saved credentials, tokens, and wallet stores—to facilitate rapid account takeover.

</details>

### Q11
A host cleaned only of infected `.exe` files repeatedly becomes reinfected after every reboot until the disk boot record is also remediated. Which virus classification explains this behavior?

- A) Companion virus
- B) Sparse infector
- C) Multipartite virus
- D) Cluster virus

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Multipartite viruses target both boot-sector structures and executable files simultaneously, so incomplete cleanup of only one layer allows reinfection after restart.

</details>

### Q12
Why can a **cavity (spacefiller) virus** evade naive file-integrity monitors that check only file size?

- A) It stores itself inside unused slack or null regions inside the host binary without expanding the total byte count
- B) It compresses the operating system kernel to shrink every directory listing
- C) It deletes older backups whenever a host file grows larger
- D) It executes exclusively from the Domain Name System (DNS) resolver cache

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Cavity (spacefiller) viruses occupy unused padding or slack space inside a host binary, keeping total file length unchanged and bypassing simple size-based anomaly checks.

</details>

### Q13
Analysts notice that every infected workstation stores a sample with a different disk hash, yet memory dumps taken after runtime unpacking show an identical core payload across all hosts. What mutation technique is in use?

- A) Metamorphic transformation
- B) Polymorphic mutation
- C) Sparse infection
- D) Directory pointer swapping

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Polymorphic variants rotate encryption keys and decryptor stubs to vary on-disk hashes while reconstructing an identical unpacked payload in memory during execution.

</details>

### Q14
How does a **metamorphic virus** achieve signature evasion differently from a polymorphic virus?

- A) It encrypts the payload using a hardware Trusted Platform Module (TPM) key
- B) It avoids encryption and rewrites its own instructions and structural layout on each generation
- C) It conceals its code exclusively inside unallocated hard-drive clusters
- D) It forwards execution decisions to an external DNS server

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Metamorphic malware dispenses with encryption wrappers and instead rewrites its underlying instructions and control layout per generation, complicating static signature matching.

</details>

### Q15
Which attribute reliably distinguishes a **downloader** from a **dropper**?

- A) A downloader embeds the full second-stage executable internally, whereas a dropper stays empty
- B) A downloader is a compact stub that retrieves a later stage over the network, whereas a dropper carries the hidden payload within itself
- C) A downloader only functions on air-gapped networks without Internet Protocol (IP) connectivity
- D) A dropper requires user-mode browser plug-ins to decompress its payload

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Downloaders act as minimal stubs that fetch subsequent stages across a network, whereas droppers package the hidden payload inside the initial file itself.

</details>

### Q16
An attacker bundles a benign calculator application together with a hidden malicious component so launching the visible utility silently starts both. What staging mechanism is this?

- A) Wrapper (binder)
- B) Crypter
- C) Virtualization hypervisor
- D) Fuzzy hasher

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Wrappers (binders) combine a benign decoy program with a secondary payload so both initiate when the user launches the visible application.

</details>

### Q17
During static triage of a Portable Executable (PE) file, a section displays a **Shannon entropy** score of `7.8` bits per byte. What is the most accurate conclusion?

- A) The binary is definitively confirmed to be active ransomware
- B) The section is strongly random—consistent with encryption or compression—and warrants further inspection rather than automatic attribution
- C) The file contains uncompiled plain-text source code and comments
- D) The executable cannot run on 64-bit Windows architectures

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Shannon entropy quantifies byte randomness on a 0–8 scale; elevated values indicate possible compression or encryption and serve strictly as a triage clue rather than conclusive evidence of malice.

</details>

### Q18
A threat hunter wants to measure the percentage **similarity** between two slightly altered samples from the same malware family rather than checking exact byte identity. Which hash type fits best?

- A) Secure Hash Algorithm 256-bit (SHA-256)
- B) Message Digest 5 (MD5)
- C) Context Triggered Piecewise Hashing (CTPH / SSDEEP) fuzzy hash
- D) Cyclic Redundancy Check 32-bit (CRC-32)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Cryptographic hashes change completely after single-bit alterations, whereas fuzzy hashing (such as CTPH/SSDEEP) estimates structural similarity across closely related sample variants.

</details>

### Q19
Which trait best characterizes an **Advanced Persistent Threat (APT)** compared with opportunistic commodity malware?

- A) Mass, untargeted email blasts seeking immediate small payouts within minutes
- B) Well-resourced, targeted, patient operations featuring prolonged dwell time and stealthy trade craft
- C) Reliance solely on visible pop-up advertisements for monetization
- D) Absence of any defined reconnaissance or post-compromise objective

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Advanced Persistent Threats emphasize targeted reconnaissance, sustained funding, stealthy dwell time, and strategic long-term objectives rather than noisy opportunistic smash-and-grab runs.

</details>

### Q20
In the **3-2-1-1-0 backup rule** for ransomware resilience, what do the final **`1`** and **`0`** represent?

- A) One local disk mirror and zero encryption keys stored offline
- B) At least one immutable or air-gapped off-site copy and zero verified restore errors
- C) One cloud region copy and zero scheduled backup rotations
- D) One Redundant Array of Independent Disks (RAID) parity drive and zero user notifications

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Extending traditional 3-2-1 backups with an immutable or air-gapped copy (`1`) and verified error-free restore testing (`0`) protects recovery even when production credentials are abused.

</details>

---

## Part B — Scenario-Based Questions (`Q21`–`Q25`)

### Q21
A Security Operations Center (SOC) receives a suspicious attachment reported by finance staff. Before allowing any execution, the analyst records its SHA-256 digest, parses readable strings, inspects PE section headers, and reviews imported library names inside an offline workstation. Which analytical phase is occurring, and why should it precede execution?

- A) Dynamic analysis; to force immediate C2 beaconing toward `198.51.100.10`
- B) Static analysis; to safely map metadata, structure, and capabilities without triggering potentially destructive runtime behavior
- C) Hybrid debugging; to verify live firewall throughput on production switches
- D) Network sniffing; to test promiscuous mode on the corporate core router

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Static triage inspects metadata, hashes, headers, imports, and readable strings safely offline before any execution, informing whether isolated dynamic investigation is warranted.

</details>

### Q22
An analyst preparing a controlled sandbox run takes a baseline system snapshot, detonates an unknown installer inside an isolated virtual machine (VM), and takes a second snapshot to diff newly added or altered Windows registry keys. Which utility matches that snapshot-comparison workflow?

- A) RegShot
- B) Wireshark
- C) Ghidra
- D) Open Secure Shell (SSH)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Differential state-comparison tools capture pre- and post-execution snapshots of operating system configuration stores so analysts can isolate persistence changes introduced during controlled lab runs.

</details>

### Q23
When executed inside an automated sandbox with a two-minute timeout, a suspicious file remains completely idle and generates no network alerts. When tested later on a workstation with normal uptime, larger RAM, and user input activity, it contacts `203.0.113.45`. Which concept explains this discrepancy?

- A) Anti-analysis sandbox evasion using environment checks and execution delays
- B) Hardware failure in the corporate DHCP server
- C) Collision domain saturation on a Layer-1 hub
- D) Automatic signature retirement inside the endpoint firewall

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Anti-analysis logic probes runtime constraints such as short timeouts, minimal memory, or absent user interaction to suppress overt behavior inside automated sandboxes.

</details>

### Q24
Following a review of recent living-off-the-land incidents, an engineering team wants to stop unauthorized unsigned scripts and binaries launched from user-writable folders while keeping approved administrative tools monitored. Which layered defensive pairing directly addresses this risk?

- A) Disabling all endpoint logging and trusting file extensions alone
- B) Application allowlisting (such as Windows Defender Application Control, WDAC) combined with script-logging and behavioral Endpoint Detection and Response (EDR)
- C) Replacing all switches with unmanaged hubs for passive visibility
- D) Raising the Shannon entropy threshold of email gateways to `8.0`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Pairing application allowlisting with script auditing and behavioral EDR limits unauthorized execution while preserving visibility into abuse of legitimate signed utilities.

</details>

### Q25
A healthcare provider faces a ransomware incident involving encrypted shared volumes, stolen patient exports leaked externally, and threatened Distributed Denial-of-Service (DDoS) disruption against its portal—classic **triple extortion**. After isolating affected segments, which recovery foundation ensures core operations can rebuild safely even if privileged domain accounts were compromised?

- A) Formatting production arrays and rebuilding solely from online Network-Attached Storage (NAS) snapshots linked to the same directory credentials
- B) Restoring from verified, immutable, air-gapped backups outside the compromised administrative blast radius after confirming root-cause eradication
- C) Relying exclusively on RAID-6 parity rebuilds to reverse file encryption
- D) Leaving compromised hosts online to negotiate faster decryption

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Triple extortion combines encryption, data leaks, and secondary disruption; recovery depends on verifying eradication and restoring from isolated immutable backups outside compromised identity boundaries.

</details>

---

## Part C — Concept-Differentiation Questions (`Q26`–`Q30`)

### Q26
Which pairing correctly differentiates **static analysis**, **dynamic analysis**, and **hybrid analysis**?

- A) Static executes code live; dynamic reads hashes only; hybrid disables all sandboxing
- B) Static inspects files without execution; dynamic observes runtime behavior in isolation; hybrid combines both structural and behavioral findings
- C) Static requires active Internet access; dynamic runs without an OS; hybrid inspects only network cables
- D) Static detects all zero-day fileless threats; dynamic misses all C2 traffic; hybrid replaces incident response

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Static methods examine artifacts without execution, dynamic methods capture runtime actions inside containment, and hybrid workflows fuse both perspectives to reduce blind spots.

</details>

### Q27
Compare **signature-based**, **heuristic**, and **behavioral / EDR** detection engines. Which statement is most accurate?

- A) Signature checks known indicators; heuristics flag suspicious traits such as packing or anomalous headers; behavioral/EDR monitors live runtime actions
- B) Signature stops unknown metamorphic variants automatically; behavioral monitoring ignores process lineage
- C) Heuristics guarantee zero false positives; signatures cannot detect known unchanged files
- D) Behavioral/EDR operates exclusively before files are written or loaded into memory

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Signature, heuristic, and behavioral/EDR layers complement each other across known indicators, structural risk traits, and live runtime execution telemetry.

</details>

### Q28
How do a **packer**, a **crypter**, and an **obfuscator** differ conceptually?

- A) A packer compresses executables with an unpacking stub; a crypter encrypts payloads to evade static scans; an obfuscator scrambles source/logic/strings without necessarily compressing
- B) A packer generates digital certificates; a crypter repairs corrupted file systems; an obfuscator enforces application allowlisting
- C) All three tools exclusively perform network port forwarding across VLAN boundaries
- D) An obfuscator always shrinks binary size below 1 kilobyte, whereas packers enlarge files tenfold

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Packers compress code with restoration stubs, crypters apply encryption layers against static scanners, and obfuscators transform names, strings, or flow to slow human reverse engineering.

</details>

### Q29
Which contrast accurately separates a **rootkit**, a **bootkit**, and a **keylogger**?

- A) A rootkit conceals malicious activity inside the OS; a bootkit hooks pre-OS boot/firmware layers; a keylogger captures user keystrokes
- B) A rootkit captures keystrokes only; a bootkit serves web ads; a keylogger alters UEFI boot order
- C) All three require physical inline cables connected to network switches
- D) A bootkit operates strictly within user-mode email attachments

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Rootkits target OS visibility inside user or kernel layers, bootkits operate prior to OS loading, and keyloggers focus specifically on capturing typed input.

</details>

### Q30
Which comparison distinguishes **spyware**, **adware**, and a **cryptojacker**?

- A) Spyware mines tokens on graphics hardware; adware encrypts databases; cryptojacker logs browsing habits passively
- B) Spyware covertly monitors user activity; adware pushes intrusive ads or redirects; cryptojacker hijacks victim compute resources to mine cryptocurrency
- C) All three spread autonomously across networks like traditional worms
- D) Adware requires kernel-mode drivers, whereas cryptojackers execute exclusively during UEFI startup

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Spyware targets covert observation, adware prioritizes unwanted promotional redirects, and cryptojackers repurpose CPU or graphics compute capacity for unauthorized mining.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

[⬅️ Previous: Module 06 — System Hacking](../Module%2006/PRACTICE_EXAM.md) • [📖 Module 07 Guide](./README.md) • [💡 Important Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [Next: Module 08 — Sniffing ➡️](../Module%2008/PRACTICE_EXAM.md)

</div>
