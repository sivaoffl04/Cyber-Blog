# CEH v13 — Module 04 Important & Commonly Tested Questions: Enumeration

[Module Notes](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH Hub](../README.md) • [Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

> **Honest Blueprint v5.0 Framing:** All items below are originally written study concepts mapped to official EC-Council Certified Ethical Hacker (`CEH`) v13 (`312-50`) Blueprint v5.0 competencies — never verbatim leaked exam questions. **Module 04 (Enumeration)** sits inside **Domain 2: Reconnaissance Techniques — `21 / 125 questions (16.8% / ~17% rounded)` | HIGH Priority** (shared across Modules 02–04).

---

## 1. High-Yield Facts & Definitions Table

| Protocol / Concept | High-Yield Definition & Role | Primary Hardening Control |
| :--- | :--- | :--- |
| **Network Basic Input/Output System (`NetBIOS`)** | Legacy Local Area Network (`LAN`) naming/session service (`137`–`139`); 16th byte encodes role (`<20>`, `<1B>`, `<03>`). | Disable NetBIOS over TCP/IP; block ports at boundaries. |
| **Server Message Block (`SMB`) / Null Session** | Direct-hosted file sharing (`445`); anonymous `IPC$` binding exposes accounts/policies on legacy defaults. | Restrict anonymous access, disable SMBv1, require signing/encryption. |
| **Microsoft Remote Procedure Call (`MSRPC`)** | Endpoint Mapper (`135`) advertising dynamic ports and named pipes. | Block TCP `135` externally; segment internal access. |
| **Security / Relative Identifier (`SID` / `RID`)** | Domain identifier ending in fixed RID (`500` Admin, `501` Guest, `502` `KRBTGT`, `512` Domain Admins). | Audit anonymous lookup restrictions and monitor anomalous queries. |
| **Simple Network Management Protocol (`SNMP`)** | Agent (`161`) and Trap (`162`) over User Datagram Protocol (`UDP`); Management Information Base (`MIB`) / Object Identifier (`OID`) trees. | Remove defaults; enforce SNMPv3 `authPriv` (HMAC-SHA + AES) and ACLs. |
| **Lightweight Directory Access Protocol (`LDAP`)** | Active Directory (`AD`) queries on `389`/`636` and Global Catalog (`GC`) `3268`/`3269`. | Disable anonymous binds; enforce LDAPS, signing, and channel binding. |
| **Network Time Protocol (`NTP`)** | Clock sync (`UDP 123`); legacy `monlist` exposes last 600 clients and enables amplification. | Upgrade daemon and disable legacy monitoring commands (`disable monitor`). |
| **Network File System (`NFS`) & RPCbind** | Unix exports (`2049`) and portmapper (`111`); `no_root_squash` risks remote root access. | Explicit IP exports, `root_squash`, and NFSv4 with Kerberos. |
| **Simple Mail Transfer Protocol (`SMTP`)** | Mail routing (`25`, `465`, `587`); `VRFY`/`EXPN`/`RCPT TO` probe mailbox validity. | Disable `VRFY`/`EXPN`, normalize responses, and apply rate limits. |
| **Domain Name System (`DNS`)** | Zone transfers (`AXFR`, TCP `53`), AD `SRV` records, and cache snooping (`RD=0`). | Restrict `AXFR` with Transaction Signature (`TSIG`), disable open recursion, use `NSEC3`. |
| **IPsec IKE & VoIP SIP** | VPN key negotiation (`UDP 500`/`4500`) and call signaling (`5060`/`5061`). | Use IKEv2 Main Mode with certificates; deploy SIPS (`TLS 5061`) + SRTP. |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

**1. How does Enumeration differ from Network Scanning in OSI layer and observability?**
Scanning probes Layers 2–4 to map reachable hosts and open ports with relatively compact packet footprints. Enumeration establishes active Layer 7 protocol sessions to query users, groups, shares, and configs, leaving substantially richer application and authentication logs.

**2. Which three NetBIOS 16th-byte suffixes carry the highest exam significance?**
`<20>` Unique flags active File and Print Sharing (Server Service), `<1B>` Unique identifies the Domain Master Browser (Primary Domain Controller emulator), and `<03>` Unique exposes Messenger registrations often matching logged-in usernames. Do not confuse `<1B>` with `<1D>`, which marks only a subnet-local Master Browser.

**3. Why does a Windows Null Session target `IPC$` rather than `C$` or `ADMIN$`?**
`IPC$` provides anonymous inter-process communication backing RPC named pipes without requiring file-system shares. On permissive configurations it exposes account and policy metadata, whereas drive shares (`C$`, `ADMIN$`) enforce administrative authentication.

**4. What concept enables RID cycling even when bulk user enumeration is denied?**
Windows maps domain-unique numeric RIDs inside SIDs (`500` Administrator, `501` Guest, `502` `KRBTGT`, `512` Domain Admins, `1000+` custom objects). Sequential lookup requests can resolve individual SIDs back to names when anonymous translation APIs remain exposed.

**5. Why is SNMPv3 `authNoPriv` insufficient for sensitive management networks?**
`authNoPriv` authenticates message integrity via HMAC yet leaves device telemetry, routes, and configurations readable in cleartext. Compliance requires `authPriv`, combining HMAC-SHA authentication with symmetric AES encryption.

**6. What distinguishes MIB OID `1.3.6.1.2.1.1` from `1.3.6.1.2.1.25`?**
The `system` branch (`.1`) supplies general metadata such as hostname, uptime, and OS banner strings. The `host` resources branch (`.25`) reveals deeper operational data including running processes, installed software, and storage volumes.

**7. How do LDAP ports `389`, `636`, `3268`, and `3269` divide directory responsibilities?**
Ports `389` (plaintext) and `636` (LDAPS/TLS) serve a single domain's full directory tree. Ports `3268` (plaintext) and `3269` (TLS) query the forest-wide AD Global Catalog containing a partial attribute set across domains.

**8. What dual risk does legacy NTP `monlist` introduce on UDP `123`?**
It leaks up to the last 600 client IP addresses that queried the time server, exposing internal topology. Because small requests trigger dramatically larger UDP replies, spoofed requests also enable large-scale amplification denial-of-service attacks.

**9. Why should NFS exports enforce `root_squash` instead of `no_root_squash`?**
`no_root_squash` honors remote UID `0` privileges directly inside the exported server directory, enabling unauthorized modification of root-owned files. Enabling `root_squash` remaps remote `root` requests to an unprivileged `nobody` identity.

**10. Why does disabling SMTP `VRFY` and `EXPN` alone not eliminate mailbox enumeration?**
Mail servers still evaluate recipient existence during delivery negotiations via `RCPT TO` unless uniform responses or tarpitting are configured. Returning neutral codes and rate-limiting failed lookups curtails differential harvesting.

**11. Why does DNS `AXFR` use TCP `53`, and how does `RD=0` support cache snooping?**
Standard small lookups fit in UDP `53`, whereas full zone transfers exceed compact datagram limits and rely on TCP `53`. Setting Recursion Desired to zero (`RD=0`) checks whether a resolver already holds a cached entry without triggering upstream resolution.

**12. Why does IKE Aggressive Mode weaken IPsec VPN security compared to Main Mode?**
Main Mode (6 messages) shields peer identities inside encrypted exchanges, whereas Aggressive Mode (3 messages) sends identity and pre-shared key (`PSK`) hashes unprotected. Weak shared keys can then be tested offline, so certificate-based IKEv2 is preferred.

---

## 3. Top 5 Common Exam Traps

1. **`<1B>` vs. `<1D>` Suffix:** `<1B>` Unique is the domain-wide PDC emulator; `<1D>` Unique is only the local subnet Master Browser.
2. **SNMP Transport & Mode:** Both SNMP `161` and `162` use **UDP**, and `authNoPriv` does **not** encrypt payloads.
3. **Global Catalog Encryption:** TCP `3268` is plaintext Global Catalog; encrypted Global Catalog over TLS is TCP `3269`.
4. **Admin Share vs. Null Session:** Null sessions connect anonymously to `IPC$`, never to `C$` or `ADMIN$`.
5. **DNS Transfer Protocol & Cache Flag:** `AXFR` runs over **TCP `53`**, and cache snooping sets **`RD=0`** (not `RD=1`).

---

## 4. Must-Memorize Quick Checklist

### Required Ports & Hardening Fixes (Module 04 Core)
| Port(s) | Transport | Service / Protocol | Essential Hardening Fix |
| :---: | :---: | :--- | :--- |
| **`135`** | TCP | MSRPC Endpoint Mapper | Block externally; restrict internal RPC reachability |
| **`137–139`** | UDP / TCP | NetBIOS (Name/Datagram/Session) | Disable NetBIOS over TCP/IP; block at firewalls |
| **`445`** | TCP | Direct-Hosted SMB | `RestrictAnonymous = 2`; disable SMBv1; enforce signing & SMBv3 encryption |
| **`161` / `162`** | UDP | SNMP Agent / Trap | Remove `public`/`private`; migrate to SNMPv3 `authPriv`; NMS IP ACLs |
| **`389` / `636`** | TCP (UDP `389`) | LDAP / LDAPS (`GC`: `3268`/`3269`) | Disable anonymous binds; enforce LDAPS, signing, and channel binding |
| **`123`** | UDP | NTP | Upgrade daemon; `disable monitor` to remove `monlist`; restrict queries |
| **`2049`** *(+ `111`)* | TCP / UDP | NFS *(+ RPCbind)* | Explicit IP allow-lists; enforce `root_squash`; adopt NFSv4 + Kerberos |
| **`25`** *(+ `465`/`587`)* | TCP | SMTP *(SMTPS / Submission)* | Disable `VRFY`/`EXPN` (`252`/`502`); rate-limit & normalize `RCPT TO` |
| **`53`** | UDP / TCP | DNS (`AXFR` over TCP `53`) | Restrict `AXFR` with TSIG; disable open recursion; use `NSEC3` |
| **`500`** *(+ `4500`)* | UDP | IPsec IKE *(NAT-T)* | Prefer IKEv2 / Main Mode with X.509 certificates over Aggressive PSK |
| **`5060`** *(+ `5061`)* | UDP & TCP | VoIP SIP *(SIPS TLS `5061`)* | Enforce SIPS (`5061`) + SRTP, strong digest auth, and rate limiting |

### Fixed RIDs & NetBIOS Suffixes
- **RIDs:** `500` Administrator | `501` Guest | `502` `KRBTGT` | `512` Domain Admins | `513` Domain Users | `519` Enterprise Admins | `1000+` Custom
- **Suffixes:** `<00>` U=Workstation / G=Domain | `<03>` U=Logged-in User | `<1B>` U=PDC / Domain Master Browser | `<1C>` G=Domain Controllers | `<1D>` U=Local Master Browser | `<20>` U=File & Print Sharing

### High-Level Detection Focus (Discovery / Access Control)
- Monitor centralized authentication and directory audit logs for anonymous session bindings, sequential identifier lookups, unusual OID tree walks, and inbound zone-transfer attempts.

---

<div align="center">

[Module Notes](./README.md) | [Practice Exam](./PRACTICE_EXAM.md) | [Prev: Module 03 Important Qs](../Module%2003/IMPORTANT_AND_COMMON_QUESTIONS.md) | [Next: Module 05 Important Qs](../Module%2005/IMPORTANT_AND_COMMON_QUESTIONS.md)

</div>
