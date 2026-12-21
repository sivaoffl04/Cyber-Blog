# CEH v13 — Module 06: Important and Commonly Tested Questions

[Module 06 Notes](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH Hub](../README.md) • [Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

> **Blueprint v5.0 Scope:** Module 06 (*System Hacking*) maps to **Domain 3: System Hacking Phases and Attack Techniques** — **`19 / 125 questions (15.2% / ~15% rounded)` | HIGH Priority** (shared across Modules 05–07). All content below is strictly conceptual and defensive.
>
> **High-Level Framework Mapping (Parent Tactics):** Initial Access • Privilege Escalation • Defense Evasion.

---

## High-Yield Facts Table

| Topic | Key Exam Distinction / Fact |
| :--- | :--- |
| **4-Stage Order** | Gaining Access → Escalating Privileges → Maintaining Access → Clearing Logs |
| **Password Categories** | Passive online, active online, offline, and non-electronic |
| **Spraying vs. Stuffing** | Spraying = few common guesses across many users (avoids lockouts); stuffing = leaked pairs reused across sites |
| **Rainbow Tables & Salts** | Unique random per-user salts break pre-computed rainbow tables; slow memory-hard KDFs slow offline guessing |
| **Auth Protocols** | LM (legacy/weak) < NTLM (legacy fallback) < Kerberos (AD default, KDC, mutual auth, encrypted tickets) |
| **Credential Stores** | Linux: `/etc/passwd` (metadata) vs. `/etc/shadow` (restricted salted hashes); Windows: SAM (at rest) vs. LSASS (memory) |
| **AD Abuse Concepts** | Kerberoasting (SPN service tickets), AS-REP roasting (disabled pre-auth), Pass-the-Hash (shared local admin hashes) |
| **Golden vs. Silver Ticket** | Golden = forged TGT (broad domain scope); Silver = forged TGS (single service, bypasses KDC) |
| **Buffer Overflow Defenses** | Stack canaries (detect overwrites), DEP/NX (non-executable data pages), ASLR (randomized memory layout) |
| **Privilege Escalation** | Horizontal = peer account at same tier; Vertical = higher privilege tier (administrator / system / root) |
| **Persistence & Stealth** | Unauthorized startup entries/tasks/services, user- vs. kernel-mode rootkits (DKOM concept), NTFS ADS, LSB steganography |
| **Core Monitoring Themes** | Authentication & privilege auditing • Persistence/service change monitoring • Audit-log integrity & anti-tampering alerts |

---

## 12 Important and Commonly Tested Questions

1. **What is the correct sequence of the four CEH System Hacking stages?**
   The sequence is Gaining Access, Escalating Privileges, Maintaining Access, and Clearing Logs. Defensive controls aim to break progression at every boundary.

2. **How does password spraying differ from credential stuffing?**
   Password spraying tries a small set of common passwords across many accounts to stay beneath lockout limits. Credential stuffing replays leaked username/password pairs from unrelated breaches to exploit password reuse.

3. **Why do cryptographic salts stop rainbow table attacks?**
   A unique random salt per account guarantees two users with the same password produce completely different hashes. Pre-computed lookup tables can no longer match stored values efficiently.

4. **Why is Kerberos preferred over legacy LM and NTLM authentication?**
   Kerberos relies on a trusted Key Distribution Center (KDC) issuing time-limited encrypted tickets with mutual authentication. LM and NTLM suffer from legacy design weaknesses and weaker replay resistance.

5. **Where are credentials stored on Linux versus Windows systems?**
   Linux keeps public account metadata in `/etc/passwd` and restricts salted hashes to `/etc/shadow`. Windows stores local account hashes in the locked SAM database and holds active authentication material in LSASS memory.

6. **How do Kerberoasting, AS-REP roasting, and Pass-the-Hash differ conceptually?**
   Kerberoasting pulls service tickets tied to SPNs for offline password guessing, AS-REP roasting targets accounts missing Kerberos pre-authentication, and Pass-the-Hash reuses captured hashes across hosts sharing admin credentials. Managed service accounts, pre-auth enforcement, and unique local admin passwords mitigate each risk.

7. **What separates a Golden Ticket from a Silver Ticket?**
   A Golden Ticket forges a Ticket Granting Ticket (TGT) using the domain's central signing key for broad domain access. A Silver Ticket forges a Service Ticket (TGS) using one service account's key to access that service directly without contacting the KDC.

8. **How do stack canaries, DEP/NX, and ASLR cooperate against buffer overflows?**
   Stack canaries detect overwritten control data before returning, DEP/NX marks stack and heap data non-executable, and ASLR randomizes module and memory locations. Together they dramatically raise exploitation difficulty when legacy native code cannot be rewritten.

9. **What distinguishes horizontal from vertical privilege escalation?**
   Horizontal escalation accesses another account holding equivalent privileges, such as a coworker's mailbox. Vertical escalation rises to a higher authority tier such as administrator, `SYSTEM`, or `root`.

10. **What high-level mechanisms support persistence and stealth?**
    Unauthorized scheduled jobs, background services, startup configurations, and key-based logins help survive reboots. Rootkits obscure running objects, Alternate Data Streams hide data inside filesystem metadata, and Least Significant Bit (LSB) steganography hides data inside media files.

11. **Which SIEM telemetry categories matter most for detecting System Hacking?**
    Teams prioritize three core areas: authentication and privilege auditing (failed/successful logons and elevated assignments), persistence monitoring (unexpected tasks, services, or startup changes), and audit-log integrity alerts (cleared logs or dropped forwarding heartbeats). Streaming these categories externally preserves tamper-proof visibility.

12. **Why can attackers not rely on wiping local logs in mature enterprises?**
    Local log clearing triggers dedicated audit-integrity alerts while prior events already reside off-host in an immutable, append-only SIEM. Missing heartbeat alerts also surface tampering immediately.

---

## Top 5 Common Exam Traps

- **Salts vs. speed:** Encryption or hiding algorithms does not stop rainbow tables—**unique random per-user salts** do (paired with slow memory-hard KDFs).
- **Golden vs. Silver Ticket:** Silver Tickets target a **single service** and bypass the KDC; Golden Tickets forge a **TGT** with domain-wide scope.
- **DEP/NX vs. ASLR:** **DEP/NX** prevents executing data pages; **ASLR** randomizes memory addresses—never swap them.
- **Horizontal vs. Vertical:** Peer-to-peer account access is **horizontal**; climbing to administrator/`SYSTEM`/`root` is **vertical**.
- **Local log clearing myth:** Clearing host security logs does not erase history when real-time immutable remote SIEM forwarding is active.

---

## Must-Memorize Quick Checklist

- [ ] Exact order of the 4 System Hacking stages
- [ ] Active online vs. passive online vs. offline vs. non-electronic categories
- [ ] Password spraying vs. credential stuffing vs. brute force
- [ ] Salts + slow KDFs defending against rainbow tables and offline guessing
- [ ] LM vs. NTLM vs. Kerberos & SAM / LSASS / `/etc/shadow` roles
- [ ] Kerberoasting, AS-REP roasting, Pass-the-Hash, Golden vs. Silver Ticket
- [ ] Buffer overflow root cause + canaries, DEP/NX, and ASLR
- [ ] Horizontal vs. vertical privilege escalation concepts
- [ ] Persistence, rootkits (user vs. kernel), ADS, and LSB steganography
- [ ] Immutable off-host SIEM forwarding across core auditing themes

---

<div align="center">

[Module 06 Notes](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH Hub](../README.md) • [Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>
