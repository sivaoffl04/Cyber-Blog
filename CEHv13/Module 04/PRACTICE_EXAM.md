# CEH v13 — Module 04 Practice Exam: Enumeration

[Module Notes](./README.md) • [Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [CEH Hub](../README.md) • [Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

> Original educational practice questions aligned with the Certified Ethical Hacker (`CEH`) v13 (`312-50`) Blueprint v5.0 — **Domain 2: Reconnaissance Techniques (`21 / 125 questions`, `16.8% / ~17% rounded`, HIGH Priority; shared across Modules 02–04)**. All examples use Request for Comments (`RFC`) 5737 documentation Internet Protocol (`IP`) addresses and non-destructive syntax concepts. No answers appear next to questions; review concepts in the final section.

---

## Part A — Multiple-Choice Questions (Q1–Q20)

**Q1.** Which Open Systems Interconnection (`OSI`) layer primarily distinguishes Enumeration (Module 04) from Network Scanning (Module 03)?
- A) Layer 1 (Physical)
- B) Layer 2 (Data Link)
- C) Layer 3 (Network)
- D) Layer 7 (Application)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Scanning assesses reachability and transport-layer port availability, whereas enumeration opens active sessions with listening application services. Moving up the stack extracts structured configuration, account, and directory details while leaving heavier logs.

</details>

**Q2.** Which Network Basic Input/Output System (`NetBIOS`) over Transmission Control Protocol (`TCP`) / IP port provides the connection-oriented Session Service for legacy Server Message Block (`SMB`) file sharing?
- A) User Datagram Protocol (`UDP`) `137`
- B) UDP `138`
- C) TCP `139`
- D) TCP `135`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** NetBIOS over TCP/IP splits name resolution, connectionless datagrams, and session-oriented transport across three consecutive legacy ports (`137`, `138`, `139`). Modern direct-hosted SMB bypasses that framing on TCP `445`.

</details>

**Q3.** In a 16-byte NetBIOS name table, which 16th-byte hexadecimal suffix indicates that File and Print Sharing (Server Service) is enabled?
- A) `<00>` Unique
- B) `<03>` Unique
- C) `<1B>` Unique
- D) `<20>` Unique

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** A NetBIOS name pads host or domain text to 15 bytes and reserves the 16th byte for a role identifier. Mapping each suffix distinguishes basic workstation registration from active sharing or directory controller services.

</details>

**Q4.** Which NetBIOS 16th-byte suffix specifically identifies the Domain Master Browser (Primary Domain Controller, `PDC`, emulator)?
- A) `<1B>` Unique
- B) `<1C>` Group
- C) `<1D>` Unique
- D) `<1E>` Group

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** NetBIOS separates unique per-host roles from shared group tags to advertise browser and controller elections across LAN segments. Domain-wide coordination roles remain distinct from subnet-local election winners.

</details>

**Q5.** Which hidden administrative share is targeted when establishing an anonymous Windows Null Session?
- A) `C$`
- B) `ADMIN$`
- C) `IPC$`
- D) `PRINT$`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Windows creates hidden administrative shares for system access alongside an Inter-Process Communication (`IPC`) channel used by remote procedure calls. Legacy or permissive policies allow unauthenticated binding to that pipe channel, whereas drive shares require administrative credentials.

</details>

**Q6.** What role does TCP port `135` serve in Windows Microsoft Remote Procedure Call (`MSRPC`) environments?
- A) Encrypted Active Directory (`AD`) Global Catalog queries
- B) Endpoint Mapper translating interface identifiers to dynamic ports
- C) Direct-hosted SMBv3 encrypted file transfers
- D) Domain Name System (`DNS`) zone transfers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** MSRPC relies on a central endpoint directory that lets clients discover dynamically assigned high ports for registered interface Universally Unique Identifiers (`UUID`). Filtering this mapper at perimeter boundaries prevents external discovery of internal RPC services.

</details>

**Q7.** Which fixed Windows Relative Identifier (`RID`) corresponds to the built-in Administrator account?
- A) `500`
- B) `501`
- C) `512`
- D) `1000`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Every Windows Security Identifier (`SID`) ends with a Relative Identifier separating well-known built-in principals (`500–519`) from administrator-created objects (`1000+`). Knowing fixed built-in numbers allows targeted principal validation when bulk listing is blocked.

</details>

**Q8.** Which transport and default ports are used by a Simple Network Management Protocol (`SNMP`) Agent and Trap Manager, respectively?
- A) TCP `161` and TCP `162`
- B) UDP `161` and UDP `162`
- C) UDP `162` and UDP `161`
- D) TCP `161` and UDP `162`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** SNMP separates manager-initiated polling from device-initiated event notifications on adjacent UDP ports. Restricting access with network ACLs to authorized management stations limits exposure across both flows.

</details>

**Q9.** Which SNMPv3 security level provides both cryptographic authentication and payload encryption?
- A) `noAuthNoPriv`
- B) `authNoPriv`
- C) `authPriv`
- D) `readOnlyv2c`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** SNMPv3 introduced the User-based Security Model (`USM`) with tiered protections covering authentication, integrity, and confidentiality. Only the highest tier adds symmetric encryption (such as Advanced Encryption Standard, `AES`) alongside HMAC verification.

</details>

**Q10.** Which Management Information Base (`MIB`) Object Identifier (`OID`) prefix maps to Host Resources (running processes, installed software, and storage)?
- A) `1.3.6.1.2.1.1`
- B) `1.3.6.1.2.1.2`
- C) `1.3.6.1.2.1.4`
- D) `1.3.6.1.2.1.25`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** MIB trees organize device telemetry under standardized hierarchical numeric OIDs so management tools query consistent branches. Higher-level system metadata resides separately from host-resource branches enumerating processes and software.

</details>

**Q11.** Which TCP port carries plaintext Active Directory Global Catalog (`GC`) queries across a multi-domain forest?
- A) `389`
- B) `636`
- C) `3268`
- D) `3269`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Active Directory distinguishes single-domain directory endpoints from forest-wide Global Catalog endpoints, offering plaintext and TLS-wrapped variants for each. Unencrypted ports risk credential and metadata eavesdropping without signing or TLS.

</details>

**Q12.** What is the default transport and port for Network Time Protocol (`NTP`) clock synchronization?
- A) TCP `123`
- B) UDP `123`
- C) UDP `111`
- D) TCP `179`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Time synchronization uses lightweight connectionless datagrams aligned to hierarchical Stratum levels so clocks converge across enterprise infrastructure. Accurate timekeeping underpins Kerberos tickets, certificates, and audit-log correlation.

</details>

**Q13.** What sensitive dataset does the legacy NTP `monlist` (`MON_GETLIST`) monitoring feature expose on outdated servers?
- A) Active Directory password hashes
- B) Up to the last 600 client IP addresses that queried the time server
- C) All exported Network File System (`NFS`) mount paths
- D) Internal SNMP Read-Write community strings

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Legacy monitoring commands returned historical client lists inside oversized UDP responses, creating both internal inventory leakage and amplification risk. Modern servers disable legacy monitoring commands in favor of restricted status queries.

</details>

**Q14.** Which default port serves the Unix/Linux RPCbind (`Portmapper`) directory pointing clients to dynamic NFS auxiliary daemons?
- A) `79`
- B) `111`
- C) `513`
- D) `2049`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Classic Unix RPC services register dynamic port assignments with a well-known mapper daemon on port `111` so clients know where to connect. Consolidated modern protocols reduce dependency on dynamically advertised ports.

</details>

**Q15.** Why is the `no_root_squash` option in `/etc/exports` considered a critical NFS misconfiguration?
- A) It disables encrypted DNS resolution for mounted folders
- B) It permits remote User Identifier (`UID`) `0` (`root`) clients to exercise local `root` privileges on the exported file system
- C) It forces all traffic onto UDP port `137`
- D) It blocks legitimate backup clients from reading files

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** NFS trusts client-supplied numeric user identifiers unless explicitly remapped on the server side. Enabling root squashing maps remote UID `0` to an unprivileged account to preserve server boundary isolation.

</details>

**Q16.** Which Simple Mail Transfer Protocol (`SMTP`) command expands a distribution list to display member email addresses?
- A) `HELO`
- B) `VRFY`
- C) `EXPN`
- D) `DATA`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** SMTP exposes legacy verification verbs designed for mail troubleshooting that inadvertently reveal mailbox existence and group memberships. Hardened Mail Transfer Agents (`MTA`) disable these commands and return neutral responses.

</details>

**Q17.** Which protocol and port carry standard DNS zone transfers (`AXFR`)?
- A) UDP `53`
- B) TCP `53`
- C) UDP `123`
- D) TCP `25`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Standard short DNS lookups use connectionless UDP for low latency, while full zone transfers and large responses switch to reliable TCP framing. Restricting transfer permissions to authenticated secondary servers protects internal naming maps.

</details>

**Q18.** Which DNS header flag setting performs non-recursive DNS cache snooping (Recursion Desired, `RD`)?
- A) `RD=1` (Recursion Desired enabled)
- B) `RD=0` (Recursion Desired disabled)
- C) `AXFR=1`
- D) `AA=0` only

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Non-recursive queries instruct a resolver to answer solely from its existing cache rather than performing upstream lookups. Comparing cached responses against misses reveals whether internal clients recently accessed specific domains.

</details>

**Q19.** Which Internet Key Exchange (`IKE`) negotiation mode (over UDP `500`) transmits peer identity and a Pre-Shared Key (`PSK`) hash unprotected, enabling offline guessing?
- A) Main Mode (6 messages)
- B) Quick Mode
- C) Aggressive Mode (3 messages)
- D) Transport Mode

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** IKE Phase 1 offers both identity-protecting multi-message negotiation and a condensed variant that exposes peer identifiers and key hashes before tunnel encryption exists. Certificate-based IKEv2 avoids weak pre-shared key exposure.

</details>

**Q20.** Which default ports correspond to plaintext Session Initiation Protocol (`SIP`) and encrypted Secure SIP (`SIPS`) signaling?
- A) `5060` and `5061`
- B) `389` and `636`
- C) `25` and `587`
- D) `161` and `162`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** VoIP separates call-setup signaling from high-port media streams (Real-time Transport Protocol, `RTP`, and Secure RTP, `SRTP`). Plaintext signaling leaks device banners and extension layouts, so TLS-protected signaling (`SIPS`) protects confidentiality and integrity.

</details>

---

## Part B — Scenario-Based Questions (Q21–Q25)

**Q21.** An auditor inspects a NetBIOS name table for `192.0.2.40` and observes `ACME <1B> UNIQUE`, `APP01 <20> UNIQUE`, and `JDOE <03> UNIQUE`. What three facts are exposed?
- A) Subnet-only browser, SMTP relay, and DNS server role
- B) Domain Master Browser (PDC emulator), active File and Print Sharing, and logged-in user `jdoe`
- C) SNMP trap host, Lightweight Directory Access Protocol (`LDAP`) encrypted port, and Kerberos service account
- D) Local workgroup name only, disabled sharing, and NFS mount point

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Each NetBIOS table entry reveals a specific host, domain, or user capability encoded by its 16th byte. Combining controller, sharing, and messenger tags allows rapid profiling without authenticating to the system.

</details>

**Q22.** A network team migrates from SNMPv2c to SNMPv3 using `authNoPriv` with Hash-based Message Authentication Code (`HMAC`) SHA authentication. Why does a compliance review still flag the configuration?
- A) `authNoPriv` sends credentials only over TCP `162`
- B) `authNoPriv` authenticates messages but leaves MIB payloads unencrypted in transit
- C) `authNoPriv` re-enables the default `public` community string automatically
- D) SNMPv3 lacks support for message integrity verification

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Integrity checks confirm message authenticity and prevent tampering, yet they do not hide readable configuration strings on the wire. Full confidentiality requires enabling the privacy encryption component (`AES`).

</details>

**Q23.** A mail administrator disables SMTP `VRFY` and `EXPN`, returning status `252` on `VRFY`. During verification, differential replies still reveal valid addresses via another command returning `250` vs. `550`. Which command is leaking user existence?
- A) `RCPT TO`
- B) `QUIT`
- C) `NOOP`
- D) `RSET`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Even after administrative troubleshooting commands are disabled, normal mail delivery negotiations evaluate recipient validity unless uniform responses or tarpitting are configured. Consistent status codes reduce differential user enumeration.

</details>

**Q24.** An enterprise runs authoritative DNS servers that restrict zone transfers (`AXFR`) to secondary servers authenticated with Transaction Signature (`TSIG`). A separate Domain Name System Security Extensions (`DNSSEC`)-enabled zone uses plain Next Secure (`NSEC`) records rather than `NSEC3`. What enumeration risk persists?
- A) Plaintext SMB null sessions against TCP `445`
- B) Unauthenticated recursive amplification via NTP `monlist`
- C) Sequential DNSSEC zone walking of lexicographically chained hostnames
- D) Exposure of VoIP SIP extensions over UDP `5060`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Authenticated zone transfers block bulk dumping, yet unhashed DNSSEC denial-of-existence records chain names alphabetically to prove absence. Hashed successor records mitigate systematic walking of zone contents.

</details>

**Q25.** A Linux systems administrator wants to eliminate NFS privilege risks and dynamic RPC port complexity on an internal storage server (`198.51.100.15`). Which hardening package best addresses both goals?
- A) Retain NFSv2 with wildcard exports (`*`) and `no_root_squash`
- B) Export only to explicit hosts, enforce `root_squash`, and standardize on NFSv4 (TCP `2049`) with Kerberos authentication
- C) Expose RPCbind (`111`) directly to the public internet
- D) Replace NFS with unauthenticated legacy `rsh` (`514`)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** NFS hardening combines least-privilege host allow-lists, identity squashing, and modern consolidated encrypted transports. Eliminating legacy wildcard exports and portmapper exposure shrinks both lateral and privilege-escalation risk.

</details>

---

## Part C — Concept-Differentiation Questions (Q26–Q30)

**Q26.** How does NetBIOS suffix `<1B>` Unique differ from `<1D>` Unique?
- A) `<1B>` identifies the Domain Master Browser (domain-wide Primary Domain Controller, `PDC`, emulator); `<1D>` identifies only the local subnet Master Browser
- B) `<1B>` indicates File Sharing; `<1D>` indicates Messenger Service
- C) `<1B>` represents a Group record; `<1D>` represents an LDAP directory
- D) Both uniquely represent the Kerberos `KRBTGT` account

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Windows browsing maintains separate records for domain-wide master coordination and local broadcast-segment leadership. Distinguishing those suffixes prevents misidentifying a subnet workstation as a domain controller.

</details>

**Q27.** How does LDAP over Transport Layer Security (`LDAPS`, TCP `636`) differ from AD Global Catalog over TLS (TCP `3269`)?
- A) `636` serves plaintext LDAP; `3269` serves encrypted SMB
- B) `636` queries a single domain's full directory tree over TLS; `3269` queries a forest-wide partial attribute set over TLS
- C) `636` uses UDP exclusively; `3269` uses ICMP
- D) `636` restricts binds to anonymous sessions; `3269` disables authentication

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Standard directory queries resolve complete attributes inside one domain partition, whereas the Global Catalog replicates a partial read-only attribute index spanning the entire forest. Both offer implicit TLS listener ports to protect directory traffic.

</details>

**Q28.** What distinguishes the Windows fixed RID `502` from RID `512`?
- A) `502` is the built-in Guest account; `512` is Domain Users
- B) `502` is the `KRBTGT` service account; `512` is the Domain Admins group
- C) `502` is the first custom user; `512` is Enterprise Admins
- D) `502` is Domain Controllers; `512` is built-in Administrator

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Well-known Active Directory RIDs assign distinct fixed numbers to key infrastructure service accounts and privileged security groups. Recognizing those identifiers helps auditors interpret access-control and account-lookup outputs.

</details>

**Q29.** How does SNMP `GetRequest` / `GetNextRequest` (UDP `161`) differ from an SNMP Trap (UDP `162`)?
- A) Traps are unsolicited alerts pushed from managed devices to a manager; `Get` requests are manager-initiated polls to an agent
- B) Traps require TCP; `Get` requests use ICMP
- C) Traps encrypt payloads in SNMPv1; `Get` requests use SNMPv3 only
- D) There is no directional difference between ports `161` and `162`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Management polling flows from the monitoring server toward agents, whereas trap notifications invert direction to report state changes asynchronously. Separating ports cleanly simplifies unidirectional firewall filtering and alert ingestion.

</details>

**Q30.** How does Border Gateway Protocol (`BGP`, TCP `179`) enumeration differ from traditional internal Windows SMB enumeration?
- A) BGP enumeration examines Autonomous System (`AS`) numbers, peering, and announced external prefixes; SMB enumeration queries internal shares, accounts, and policies
- B) BGP enumeration queries Windows `IPC$` named pipes
- C) SMB enumeration relies on public Looking Glass servers and RouteViews
- D) BGP enumeration uses UDP `137` broadcast packets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** External routing analysis maps Autonomous System relationships and advertised address space before perimeter testing begins. Internal protocol interrogation operates post-reachability against host services to enumerate accounts and shares.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

[Module Notes](./README.md) | [Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) | [Prev: Module 03 Practice Exam](../Module%2003/PRACTICE_EXAM.md) | [Next: Module 05 Practice Exam](../Module%2005/PRACTICE_EXAM.md)

</div>
