# CEH v13 — Module 06: System Hacking Practice Exam

[Module 06 Notes](./README.md) • [Important Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [CEH Hub](../README.md) • [Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

> Original, purely conceptual educational questions mapped to **Blueprint v5.0 — Domain 3: System Hacking Phases and Attack Techniques** (`19 / 125 questions`, `15.2%` / ~`15%`, shared across Modules 05–07). Attempt all 30 items before reviewing the conceptual guide at the end.

---

## Part A — Multiple-Choice Questions (Q1–Q20)

**Q1.** What is the standard sequential order of the four stages in the Certified Ethical Hacker (CEH) System Hacking methodology?
- A) Maintaining Access → Clearing Logs → Gaining Access → Escalating Privileges
- B) Gaining Access → Escalating Privileges → Maintaining Access → Clearing Logs
- C) Escalating Privileges → Gaining Access → Clearing Logs → Maintaining Access
- D) Clearing Logs → Maintaining Access → Escalating Privileges → Gaining Access

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** The CEH model follows gaining initial access, elevating privileges, establishing persistence to maintain access, and attempting to erase evidence. Defenders design controls to interrupt transitions between each stage.

</details>

**Q2.** How is password guessing classified when an adversary sends repeated attempts directly against a live login portal?
- A) Offline attack
- B) Non-electronic attack
- C) Active online attack
- D) Passive sniffing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Active online attacks interact directly with a live authentication endpoint to test credentials. Defenses such as MFA, rate limiting, and anomaly monitoring directly disrupt live guessing.

</details>

**Q3.** Why does password spraying commonly bypass standard account lockout thresholds?
- A) It guesses thousands of passwords against a single administrator account within one second
- B) It tests one or a few common passwords across many distinct user accounts slowly
- C) It operates completely offline without contacting identity servers
- D) It disables Multi-Factor Authentication (MFA) automatically

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Spreading a small set of common passwords across many accounts keeps per-account failures beneath lockout thresholds. Detection correlates low-rate failures horizontally across the identity population.

</details>

**Q4.** Which human security failure makes credential stuffing effective across unrelated websites?
- A) Using unique random passphrases per service
- B) Reusing identical username and password combinations across multiple platforms
- C) Enabling phishing-resistant hardware security keys
- D) Enforcing short session expiration timeouts

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Credential stuffing capitalizes on users reusing passwords across breached external services and corporate portals. MFA and compromised-password blocklists reduce exposure significantly.

</details>

**Q5.** Why do unique per-user cryptographic salts neutralize pre-computed rainbow tables?
- A) Salts make password hashing reversible during login checks
- B) Salts ensure identical passwords produce completely distinct hashes across accounts
- C) Salts eliminate the need for password length policies
- D) Salts transmit passwords in plaintext inside network headers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Adding unique random salt values breaks the one-to-one mapping between a password string and its stored hash. Pre-computed lookup tables cannot cover salted password stores efficiently.

</details>

**Q6.** Beyond salting, why do modern applications adopt memory-hard Key Derivation Functions (KDFs)?
- A) To increase hashing speed dramatically on graphics processors
- B) To raise computational and memory cost per offline guess
- C) To compress stored database tables for legacy hardware
- D) To permit universal cross-site hash sharing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Slow, memory-hard KDFs increase the hardware cost of evaluating each candidate password offline. This sharply limits cracking throughput even after credential database theft.

</details>

**Q7.** Among LAN Manager (LM), NT LAN Manager (NTLM), and Kerberos, which protocol is the preferred modern Active Directory (AD) default supporting mutual authentication and ticket-based trust?
- A) LM
- B) NTLM
- C) Kerberos
- D) Unencrypted challenge fallback

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Kerberos uses a trusted KDC and time-limited encrypted tickets with mutual authentication. Legacy LM and NTLM protocols lack equivalent modern security guarantees.

</details>

**Q8.** On modern Linux systems, how do `/etc/passwd` and `/etc/shadow` separate account data?
- A) `/etc/passwd` stores salted hashes publicly while `/etc/shadow` holds display names
- B) `/etc/passwd` stores readable account metadata while `/etc/shadow` restricts salted hashes to privileged access
- C) Both files are permanently empty on hardened hosts
- D) Both files store Kerberos tickets in plaintext

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Modern Linux isolates sensitive salted password hashes inside restricted `/etc/shadow` storage while keeping non-secret metadata in `/etc/passwd`. Least-privilege permissions guard the hash store.

</details>

**Q9.** On Windows endpoints, what distinct roles do the Security Account Manager (SAM) database and Local Security Authority Subsystem Service (LSASS) process play?
- A) SAM stores local account hashes at rest; LSASS manages active authentication material in memory
- B) SAM stores browser bookmarks; LSASS schedules nightly backups
- C) Both reside exclusively on external cloud servers
- D) LSASS replaces disk encryption entirely

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Windows stores local account hashes in the locked SAM database and handles active session tokens and tickets inside LSASS memory. Hardening both reduces credential harvesting risk.

</details>

**Q10.** Which concept defines Kerberoasting against Active Directory service accounts?
- A) Forcing wireless clients onto weaker encryption standards
- B) Requesting legitimate service tickets tied to a Service Principal Name (SPN) and analyzing weak service passwords offline
- C) Clearing local audit logs after a workstation reboot
- D) Modifying static web page styling files

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Kerberoasting abuses standard service-ticket requests for accounts bearing an SPN so weak service passwords can be tested offline. Long random passwords or managed service accounts mitigate it.

</details>

**Q11.** What misconfiguration enables Authentication Server Response (AS-REP) roasting?
- A) Enforcing strong MFA on every privileged account
- B) Disabling Kerberos pre-authentication on a user account
- C) Rotating service keys automatically through managed accounts
- D) Blocking legacy broadcast name resolution

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Disabling Kerberos pre-authentication lets an unauthenticated requester receive encrypted material tied to a user's password hash. Enforcing pre-authentication across all accounts closes this gap.

</details>

**Q12.** Which endpoint hygiene control directly blunts horizontal reuse of local administrator credentials (Pass-the-Hash)?
- A) Sharing one identical local administrator password across every workstation
- B) Assigning unique, automatically rotated local administrator passwords per host
- C) Allowing plaintext credential caching in memory
- D) Disabling network segmentation inside office subnets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Shared local admin credentials enable lateral movement when a single hash is reused across hosts. Unique rotated passwords per endpoint contain compromise blast radius.

</details>

**Q13.** Which cryptographic secret differentiates a Golden Ticket from a Silver Ticket in Kerberos?
- A) Golden Ticket targets one printer; Silver Ticket controls the entire forest
- B) Golden Ticket abuses the domain Ticket Granting Ticket (TGT) signing key; Silver Ticket abuses a single service account key
- C) Both require zero prior secret material
- D) Neither relies on encrypted Kerberos ticket structures

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Forging a TGT compromises broad domain authority via the central TGT signing key, whereas forging a TGS targets one service using that service's secret key. Rotating the respective key invalidates forged tickets.

</details>

**Q14.** What fundamental programming flaw causes buffer overflows in memory-unsafe languages?
- A) Excessive user password complexity
- B) Failing to validate input bounds before copying data into fixed-size memory regions
- C) Enabling strict compiler warnings
- D) Using managed, memory-safe runtimes

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Missing bounds checking allows untrusted input to spill into adjacent memory and corrupt program control data. Bounds validation and memory-safe languages address the root cause.

</details>

**Q15.** How does a stack canary protect a function's return address?
- A) It randomizes network router IP assignments hourly
- B) It places a secret validation value before control data and aborts execution if overwritten
- C) It encrypts all outgoing web traffic automatically
- D) It converts compiled binaries into interpreted scripts

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Stack canaries act as integrity tripwires between local buffers and saved control data. If corrupted prior to returning, the runtime terminates safely instead of transferring control.

</details>

**Q16.** What core protection does Data Execution Prevention (DEP) / No-Execute (NX) enforce?
- A) Marks data regions such as stack and heap as non-executable
- B) Blocks users from downloading email attachments
- C) Hides file extensions inside graphical explorers
- D) Rotates DNS records automatically

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** DEP/NX separates writable memory from executable instructions using hardware page protections. Data copied into buffers cannot run directly as instructions.

</details>

**Q17.** What core protection does Address Space Layout Randomization (ASLR) provide against memory corruption?
- A) Prevents users from opening administrative consoles
- B) Randomizes memory base addresses of modules, stack, and heap across executions
- C) Eliminates software bugs at source-code commit time
- D) Replaces host-based firewalls completely

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** ASLR introduces layout unpredictability on each execution or boot so static memory addresses fail reliably. Combining ASLR with DEP and canaries provides layered defense.

</details>

**Q18.** How is vertical privilege escalation distinguished from horizontal privilege escalation?
- A) Vertical gains access to another peer account at the same tier; horizontal gains administrative control
- B) Vertical elevates permissions to a higher privilege tier; horizontal accesses a different account at the same tier
- C) Both strictly require physical hardware tampering
- D) Neither applies to Linux operating systems

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Vertical escalation crosses trust boundaries upward toward administrative control, while horizontal escalation moves sideways to peer accounts. Least privilege and access separation curb both paths.

</details>

**Q19.** Which defensive pairing best limits unauthorized persistence after an initial foothold?
- A) Disabling all startup auditing and allowing unrestricted binaries
- B) Application allow-listing combined with continuous baseline monitoring of startup tasks and services
- C) Storing logs exclusively in temporary local folders
- D) Granting permanent administrative rights to standard users

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Persistence relies on unauthorized startup mechanisms surviving reboots. Allow-listing and continuous integrity diffing flag unexpected changes quickly.

</details>

**Q20.** Why does real-time forwarding of audit logs to an off-host, immutable Security Information and Event Management (SIEM) platform neutralize local log clearing?
- A) It prevents attackers from guessing user passwords
- B) Prior events remain preserved outside the compromised host's administrative control
- C) It automatically patches vulnerable operating system kernels
- D) It replaces endpoint memory protections

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Local administrators can modify or wipe on-host logs once elevated access is achieved. Streaming logs externally to immutable storage preserves forensic integrity and alerts on gaps.

</details>

---

## Part B — Scenario-Based Questions (Q21–Q25)

**Q21.** Monitoring reveals a steady trickle of single failed login attempts across hundreds of corporate accounts from a shared source, never triggering account lockouts. Which attack pattern matches this telemetry, and which defensive control provides the strongest immediate protection?
- A) Rainbow table attack; shorten password length requirements
- B) Password spraying; enforce MFA and anomaly-based authentication monitoring
- C) Buffer overflow; disable firewall ingress rules
- D) Steganography; compress image assets on web servers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Low-frequency attempts across numerous accounts indicate password spraying designed to avoid lockouts. Phishing-resistant MFA and behavioral analytics neutralize the risk.

</details>

**Q22.** Incident responders determine an adversary forged a Kerberos Service Ticket (TGS) targeting one database server and accessed it directly without contacting the Key Distribution Center (KDC). Which ticket concept occurred, and what rotation step remediates the abused secret?
- A) Golden Ticket; replace local printer firmware
- B) Silver Ticket; rotate the compromised service account credential or migrate to a managed service account
- C) Credential stuffing; clear browser cookies
- D) AS-REP roasting; disable system logging

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Direct service access using a forged TGS without KDC contact characterizes a Silver Ticket tied to that service account's secret. Rotating the service key or adopting managed accounts restores trust.

</details>

**Q23.** A security architect evaluates legacy native binaries that cannot be immediately rewritten in a memory-safe language. Which layered operating system defenses should be verified active to raise the barrier against control-flow hijacking?
- A) Plaintext credential storage and anonymous network shares
- B) Stack canaries, DEP/NX, and ASLR
- C) Disabling kernel integrity checks and driver signing
- D) Permitting unrestricted inbound administrative access

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** When immediate rewrites are impractical, layered runtime mitigations—canaries, DEP/NX, and ASLR—materially raise exploitation difficulty. Ongoing patching and sandboxing complement these defenses.

</details>

**Q24.** An employee account reads another coworker's private calendar without becoming an administrator, and later exploits a misconfigured local service to obtain full system control. Which sequence of escalation types occurred?
- A) Vertical followed by horizontal
- B) Horizontal followed by vertical
- C) Offline followed by passive
- D) Non-electronic followed by physical

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Accessing a peer's private data represents horizontal escalation, whereas moving from standard user to system authority represents vertical escalation. Auditing both lateral data access and service permissions interrupts this chain.

</details>

**Q25.** After containment of an elevated host intrusion, responders discover wiped local security logs and suspect hidden payloads embedded inside innocuous image files. Which two defensive capabilities preserve investigation fidelity and address concealed data?
- A) Longer local log retention and screen brightness adjustments
- B) Immutable remote SIEM telemetry (plus missing-heartbeat alerts) and statistical steganalysis inspection
- C) Disabling centralized backups and ignoring media uploads
- D) Re-imaging immediately without preserving remote records

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Immutable off-host logging prevents attackers from erasing historical trails, and silence detection flags tampered forwarding agents. Statistical steganalysis helps uncover anomalies embedded inside media files.

</details>

---

## Part C — Concept-Differentiation Questions (Q26–Q30)

**Q26.** Which distinction cleanly separates password spraying from credential stuffing?
- A) Spraying uses leaked credential pairs; stuffing guesses one word across many accounts
- B) Spraying tries a few common passwords across many accounts; stuffing replays breached account/password pairs
- C) Both operate strictly offline against stolen hash databases
- D) Neither triggers failed authentication monitoring

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Password spraying reuses a few common guesses across many users, while credential stuffing replays breached unique pairs. Both are mitigated by MFA, bot defenses, and breached-password monitoring.

</details>

**Q27.** How does a Golden Ticket differ fundamentally from a Silver Ticket?
- A) Golden Ticket forges a TGT for broad domain scope; Silver Ticket forges a TGS scoped to a single service
- B) Golden Ticket requires zero domain compromise; Silver Ticket requires forest-wide trust keys
- C) Silver Ticket always contacts the KDC; Golden Ticket never involves Kerberos
- D) Both are identical terms for local administrator hashes

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Golden Tickets confer domain-wide impersonation via a forged TGT, while Silver Tickets target individual services via a forged TGS. Scope and required compromised secrets distinguish them cleanly.

</details>

**Q28.** Which mapping correctly differentiates stack canaries, DEP/NX, and ASLR?
- A) Canaries randomize addresses; DEP detects buffer overwrites; ASLR blocks data execution
- B) Canaries detect overwritten stack control data; DEP/NX blocks execution of data pages; ASLR randomizes memory layout
- C) All three perform identical string sanitization on web forms
- D) None function at the operating system or compiler level

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Canaries detect sequential overwrites, DEP/NX blocks executing data pages, and ASLR randomizes memory placement. Each mitigation counters a distinct link in memory-corruption chains.

</details>

**Q29.** Which pairing correctly distinguishes horizontal from vertical privilege escalation?
- A) Horizontal crosses into a higher authority tier; vertical swaps between equivalent peers
- B) Horizontal moves laterally to another account at the same level; vertical rises to higher system privileges
- C) Both describe identical physical intrusion methods
- D) Horizontal applies only to Windows; vertical applies only to Linux

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Horizontal movement shifts sideways among equivalent accounts, whereas vertical escalation moves upward in privilege. Robust authorization checks and least-privilege design protect against both.

</details>

**Q30.** How do user-mode rootkits differ from kernel-mode rootkits, and how does steganography differ from NTFS Alternate Data Streams (ADS)?
- A) User-mode rootkits run inside the kernel; ADS modifies image pixel bits
- B) User-mode rootkits manipulate application-layer interfaces while kernel-mode rootkits alter core OS structures; steganography embeds data inside media content while ADS attaches extra hidden streams to filesystem files
- C) Both rootkit tiers are blocked by default browser pop-up blockers
- D) Steganography and ADS are interchangeable encryption algorithms

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** User-mode rootkits tamper with higher-level APIs while kernel-mode rootkits subvert core operating system internals; steganography conceals data within media bit patterns such as Least Significant Bit (LSB) encoding, whereas ADS hides extra named data streams inside filesystem metadata.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

[Module 06 Notes](./README.md) • [Important Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [Previous: Module 05 Practice Exam](../Module%2005/PRACTICE_EXAM.md) • [Next: Module 07 Practice Exam](../Module%2007/PRACTICE_EXAM.md)

</div>
