<div align="center">

![CEH v13 Module 04 Banner](../images/banners/module_04_banner.jpg)

# 🛡️ CEH v13 — Module 04: Enumeration

### Certified Ethical Hacker (CEH v13) Exam Notes • NetBIOS & SMB • SNMP & MIB/OIDs • LDAP & Active Directory • NTP & NFS • SMTP & DNS • IPsec, VoIP, BGP & Hardening

[![Module](https://img.shields.io/badge/Module-04%20of%2020-success?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-1%20%7C%20Recon-0078D4?style=for-the-badge)](../README.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%202-blueviolet?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-red?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>Publication-grade, exam-oriented study guide for CEH v13 Module 04: Enumeration. Master the pivot from port scanning to active Layer-7 interrogation across NetBIOS, SMB/MSRPC, SNMP, LDAP/AD, NTP, NFS, SMTP, DNS, IPsec, VoIP/SIP, BGP, Windows, and Linux — complete with AI-assisted workflows and strict per-protocol hardening.</b>
</p>

[📖 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Reference](./CEHv13%20-%20Module%2004%20-%20Enumeration.pdf) • [🗺️ Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 04 Is Really About**
> In Module 03 (*Scanning*), you walked down the hotel hallway and noted which doors were open (like Port `445` or Port `161`). In **Module 04 (Enumeration)**, you step up to those open doors and **talk directly to the services** to gather employee usernames, shared folders, network maps, email lists, and security policies.
> - **NetBIOS & SMB (`137–139`, `445`):** Connecting to Windows' hidden `IPC$` share anonymously (*Null Session*) and asking for users, groups, and password rules — or cycling **RID numbers** (`500` = Admin, `501` = Guest, `1000+` = users).
> - **SNMP (`161` / `162`):** Polling routers, switches, and printers with weak default strings (`public` / `private`) in plaintext v1/v2c — upgrade to **SNMPv3 `authPriv`**.
> - **LDAP (`389` / `636`), SMTP (`25`), DNS (`53`):** Reading Active Directory trees, testing `VRFY`/`EXPN`/`RCPT TO` on mail servers, and requesting DNS zone transfers (`AXFR`) or cache snooping.

---

## Exam Blueprint Snapshot

| Blueprint Field | CEH v13 (312-50) Details |
| :--- | :--- |
| **Exam Domain** | **Domain 2:** Scanning Networks, Enumeration, and Vulnerability Analysis |
| **Weight / Question Count** | **`17% | ~21 Qs`** (shared across Modules 03, 04, and 05) |
| **Practical Relevance** | Very High — port numbers, NetBIOS suffix codes, fixed RIDs, SNMPv3 modes, MIB OIDs, and SMTP/LDAP/NFS/NTP commands appear constantly in 312-50 & CEH Practical |
| **High-Yield Exam Keywords** | Null Session `IPC$`, `RestrictAnonymous=2`, NetBIOS `<20>` / `<1B>` / `<03>`, RID `500`/`501`/`512`, `enum4linux`, `rpcclient`, SNMP `161`/`162`, `authPriv`, `1.3.6.1.2.1.25`, LDAP `389`/`636`/`3268`, NTP `monlist`, NFS `2049`/`111`, `root_squash`, SMTP `VRFY`/`EXPN`/`RCPT TO`, DNS `AXFR` TCP `53`, `RD=0`, IKE `500`, SIP `5060`/`5061` |
| **AI Theme (CEH v13)** | AI-assisted triage of noisy protocol dumps (`enum4linux-ng`, `snmpwalk`, LDAP), cross-protocol identity correlation, and UEBA anomaly detection against low-and-slow enumeration |

---

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Enumeration Fundamentals & Port-to-Protocol Master Table](#1-enumeration-fundamentals--port-to-protocol-master-table)
  - [Scanning vs. Enumeration](#scanning-vs-enumeration)
  - [Default Port-to-Protocol Master Table](#default-port-to-protocol-master-table)
- [2. NetBIOS Enumeration (UDP 137, 138 / TCP 139)](#2-netbios-enumeration-udp-137-138--tcp-139)
  - [Must-Know NetBIOS 16th-Byte Suffix Codes](#must-know-netbios-16th-byte-suffix-codes)
  - [NetBIOS Interrogation Tools](#netbios-interrogation-tools)
- [3. SMB, Null Sessions & MSRPC Enumeration (TCP 445, 135)](#3-smb-null-sessions--msrpc-enumeration-tcp-445-135)
  - [SMB Versions, Port 139 vs. 445 & MSRPC (135)](#smb-versions-port-139-vs-445--msrpc-135)
  - [Null Session (`IPC$`) Mechanics & RID Cycling](#null-session-ipc-mechanics--rid-cycling)
  - [SMB & RPC Enumeration Toolchains](#smb--rpc-enumeration-toolchains)
- [4. SNMP Enumeration (UDP 161, 162)](#4-snmp-enumeration-udp-161-162)
  - [MIB Hierarchy & High-Yield OIDs](#mib-hierarchy--high-yield-oids)
  - [SNMPv1 / v2c vs. SNMPv3 Security Levels](#snmpv1--v2c-vs-snmpv3-security-levels)
  - [SNMP Toolchains](#snmp-toolchains)
- [5. LDAP & Active Directory Enumeration (TCP 389, 636, 3268, 3269)](#5-ldap--active-directory-enumeration-tcp-389-636-3268-3269)
  - [Directory Naming Hierarchy & Filters](#directory-naming-hierarchy--filters)
  - [LDAP Interrogation Tools](#ldap-interrogation-tools)
- [6. NTP Enumeration (UDP 123)](#6-ntp-enumeration-udp-123)
- [7. NFS & Legacy Unix/Linux RPC Enumeration (2049, 111)](#7-nfs--legacy-unixlinux-rpc-enumeration-2049-111)
- [8. SMTP Enumeration (TCP 25, 465, 587)](#8-smtp-enumeration-tcp-25-465-587)
- [9. DNS Enumeration (TCP/UDP 53)](#9-dns-enumeration-tcpudp-53)
- [10. Specialized Enumeration: IPsec, VoIP/SIP, BGP, Windows & Linux](#10-specialized-enumeration-ipsec-voipsip-bgp-windows--linux)
  - [IPsec IKE Enumeration (UDP 500, 4500)](#ipsec-ike-enumeration-udp-500-4500)
  - [VoIP / SIP Enumeration (5060, 5061)](#voip--sip-enumeration-5060-5061)
  - [BGP Enumeration (TCP 179)](#bgp-enumeration-tcp-179)
  - [Windows & Linux Local Enumeration](#windows--linux-local-enumeration)
- [11. Master CEH Enumeration Decision Flowchart](#11-master-ceh-enumeration-decision-flowchart)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

---

![CEH v13 Module 04 Quick-Revision Card](../images/cards/module_04_card.png)

## 1. Enumeration Fundamentals & Port-to-Protocol Master Table

**Enumeration** transitions from network discovery (**Layer 3/4**) into **active, point-to-point Layer-7 protocol interrogation**. Testers establish direct sessions with exposed services to extract internal blueprints: valid usernames, group memberships, file shares, password/lockout policies, routing tables, SNMP MIB records, DNS zones, and running daemon configurations.

```mermaid
flowchart LR
    M02["Module 02: Footprinting (Public OSINT)"] --> M03["Module 03: Scanning (L3/L4 Open Ports)"]
    M03 --> M04["Module 04: Enumeration (L7 Active Queries)"]
    M04 --> Data["Users, Shares, Policies, OIDs, DNS, Routes"]
    Data --> M05["Module 05: Vulnerability Analysis"]
    M05 --> M06["Module 06: System Hacking"]

    style M02 fill:#1e293b,stroke:#64748b,color:#fff
    style M03 fill:#1e293b,stroke:#06b6d4,color:#fff
    style M04 fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style Data fill:#78350f,stroke:#f59e0b,color:#fff
    style M05 fill:#1e293b,stroke:#a855f7,color:#fff
    style M06 fill:#450a0a,stroke:#ef4444,color:#fff
```

### Scanning vs. Enumeration

| Dimension | Network Scanning (Module 03) | Enumeration (Module 04) |
| :--- | :--- | :--- |
| **OSI Layer** | Primarily Layers 2, 3, and 4 | Primarily **Layer 7 (Application)** |
| **Interaction Style** | Probe packets & banner peeks | Active, stateful protocol queries & sessions |
| **Data Extracted** | Live IPs, open/closed/filtered ports, OS family, service versions | Usernames, groups, shares, SIDs/RIDs, password policies, SNMP configs, DNS zones, mail lists |
| **Stealth & Logging** | Quiet options exist (`-sS`, `-sI`, `-T0`) | **Intrusive & heavily logged** in auth/application/AD event logs |
| **Primary Question** | *"Which doors are open?"* | *"Who lives inside and how is it configured?"* |

### Default Port-to-Protocol Master Table

| Protocol / Service | Default Port(s) | Transport | Key Data Enumerated |
| :--- | :---: | :---: | :--- |
| **DNS** | `53` | UDP / TCP | `A`/`MX`/`NS`/`TXT`/`SRV` records, zone transfers (`AXFR` over **TCP `53`**), cache snooping |
| **Finger** | `79` | TCP | Logged-in Unix users, home directories, idle times (legacy) |
| **Kerberos** | `88` | TCP / UDP | KDC availability, realm & SPN validation |
| **RPCbind / Portmapper** | `111` | TCP / UDP | Registered Unix/Linux RPC programs & dynamic ports (`mountd`, `nfs`) |
| **NTP** | `123` | UDP | Stratum, peers, OS info, last 600 client IPs via legacy `monlist` |
| **MSRPC Endpoint Mapper** | `135` | TCP | Registered Windows RPC/DCOM endpoints & interface UUIDs |
| **NetBIOS Name / Datagram / Session** | `137` / `138` / `139` | UDP / UDP / TCP | Host/domain names, logged-in users, PDC, file-sharing flag, legacy SMB |
| **SNMP Agent / Trap** | `161` / `162` | UDP | MIB/OID trees, routes, interfaces, software, processes, usernames |
| **BGP** | `179` | TCP | Autonomous System (AS) routing relationships & advertised prefixes |
| **LDAP / LDAPS** | `389` / `636` | TCP (UDP `389`) | Active Directory OUs, users, groups, computers, policies, SPNs |
| **SMB (Direct Hosted)** | `445` | TCP | Null sessions (`IPC$`), shares, RID cycling, SAM accounts, password policies |
| **SMTP / SMTPS / Submission** | `25` / `465` / `587` | TCP | Valid user mailboxes (`VRFY`, `RCPT TO`), mailing lists (`EXPN`), banners |
| **IPsec IKE / NAT-T** | `500` / `4500` | UDP | VPN gateways, encryption/hash transforms, Aggressive Mode PSK hash |
| **rwho / rsh / rlogin** | `513` / `514` | UDP / TCP | Legacy Unix logged-on users & trusted remote execution |
| **NFS** | `2049` | TCP / UDP | Exported directories, allowed client subnets, `no_root_squash` risks |
| **AD Global Catalog / TLS** | `3268` / `3269` | TCP | Read-only partial attribute set across entire multi-domain AD forest |
| **SIP / SIPS (VoIP)** | `5060` / `5061` | UDP & TCP / TCP | Active PBX devices, SIP extensions, user-agent banners |
| **WinRM (HTTP / HTTPS)** | `5985` / `5986` | TCP | Remote PowerShell / WMI management surface |

---

## 2. NetBIOS Enumeration (UDP 137, 138 / TCP 139)

**NetBIOS over TCP/IP (NetBT)** is a legacy Windows LAN API supporting name resolution, datagrams, and sessions:
- **UDP `137` — NetBIOS Name Service (NBNS):** Name registration and resolution (broadcast/WINS).
- **UDP `138` — NetBIOS Datagram Service:** Connectionless LAN messaging and browser announcements.
- **TCP `139` — NetBIOS Session Service:** Connection-oriented file/printer sharing transport.

Every NetBIOS name is exactly **16 bytes**: the first **15 characters** hold the host/domain/user name (space-padded), and the **16th byte (hex suffix)** identifies the registered service or role.

### Must-Know NetBIOS 16th-Byte Suffix Codes

| Hex Suffix | Type | Service / Role | Exam & Enumeration Significance |
| :---: | :---: | :--- | :--- |
| **`<00>`** | Unique | **Workstation Service** | Standard computer/client identifier (not file sharing) |
| **`<00>`** | Group | **Domain / Workgroup Name** | Reveals which AD domain or workgroup the host joins |
| **`<03>`** | Unique | **Messenger Service** | Often exposes the **currently logged-in username** |
| **`<06>`** | Unique | **RAS Server Service** | Indicates a Remote Access / dial-in / VPN endpoint |
| **`<1B>`** | Unique | **Domain Master Browser** | Identifies the **Primary Domain Controller (PDC)** emulator |
| **`<1C>`** | Group | **Domain Controllers** | Group tag for authenticating Domain Controllers |
| **`<1D>`** | Unique | **Master Browser** | Local **subnet** Master Browser (not domain-wide!) |
| **`<1E>`** | Group | **Browser Service Elections** | Participates in LAN browser elections |
| **`<20>`** | Unique | **Server Service** | **File & Print Sharing is ENABLED** — prime SMB target |

### NetBIOS Interrogation Tools

*Lab documentation examples use RFC 5737 addresses (`192.0.2.0/24`).*

```text
# Windows built-in utility (remote IP table, name lookup, local cache)
nbtstat -A 192.0.2.50
nbtstat -a CORP-DC01
nbtstat -c

# Linux subnet sweep / Samba lookup
nbtscan 192.0.2.0/24
nmblookup -A 192.0.2.50
```

**Annotated sample `nbtstat -A` findings:**
- `CORP-DC01 <00> UNIQUE` → Machine name (`Workstation Service`)
- `ACME <00> GROUP` → Domain/Workgroup name
- `CORP-DC01 <20> UNIQUE` → **File & Print Sharing active**
- `ACME <1B> UNIQUE` → **Primary Domain Controller (Domain Master Browser)**
- `ACME <1C> GROUP` → **Domain Controller**
- `JDOE <03> UNIQUE` → **Logged-in user `jdoe`** (plus target NIC **MAC address** at the bottom)

---

## 3. SMB, Null Sessions & MSRPC Enumeration (TCP 445, 135)

### SMB Versions, Port 139 vs. 445 & MSRPC (135)

| Transport / Version | Port / Detail | Key Characteristics |
| :--- | :---: | :--- |
| **SMB over NetBT** | TCP `139` | Legacy encapsulation requiring NetBIOS session framing |
| **Direct Hosted SMB** | TCP `445` | Modern Windows transport running directly over TCP |
| **SMBv1** | Legacy | Deprecated, no modern crypto/signing protections; linked to wormable flaws (e.g., EternalBlue) — **always disable** |
| **SMBv2 / SMBv3** | Modern | Better performance; SMBv3 adds **end-to-end encryption** and stronger signing |
| **MSRPC Endpoint Mapper** | TCP `135` | Maps RPC interface UUIDs and DCOM services to dynamic high ports; backs Named Pipes (`\PIPE\samr`, `\PIPE\lsarpc`, `\PIPE\srvsvc`) |

### Null Session (`IPC$`) Mechanics & RID Cycling

A **Null Session** connects to the hidden **Inter-Process Communication (`IPC$`)** administrative share with an empty username and empty password (`""` / `""`). On legacy Windows NT/2000 or misconfigured modern servers, it grants anonymous access to RPC Named Pipes (like `\PIPE\samr` and `\PIPE\lsarpc`) to query users, groups, shares, and password policies.

```mermaid
sequenceDiagram
    autonumber
    participant A as Analyst / Auditor
    participant W as Misconfigured Windows Host

    A->>W: 1. SMB Negotiate Protocol (TCP 445)
    W-->>A: 2. Negotiate Response (SMB2/3 Dialects)
    A->>W: 3. Session Setup (User="", Pass="")
    W-->>A: 4. Anonymous / Null Session Accepted
    A->>W: 5. Tree Connect \\TARGET\IPC$
    W-->>A: 6. IPC$ Share Access Granted
    A->>W: 7. Open \PIPE\samr (Enum Users / RID Lookup)
    W-->>A: 8. Returns SIDs, Usernames, Groups, Lockout Policy
```

Every Windows principal has a **Security Identifier (SID)** shaped like `S-1-5-21-<domain-subauthorities>-<RID>`. The trailing integer is the **Relative Identifier (RID)**:

| Fixed RID | Windows Principal | Fixed RID | Windows Principal |
| :---: | :--- | :---: | :--- |
| **`500`** | Built-in **Administrator** | **`514`** | Domain Guests group |
| **`501`** | Built-in **Guest** | **`515`** | Domain Computers group |
| **`502`** | **KRBTGT** (Kerberos KDC service account) | **`516`** | Domain Controllers group |
| **`512`** | **Domain Admins** group | **`519`** | Enterprise Admins group |
| **`513`** | Domain Users group | **`1000+`** | Custom user, group, and computer accounts |

**RID Cycling:** Even when bulk user listing (`enumdomusers`) is blocked, an anonymous or low-privilege session can sequentially probe RIDs (e.g., `500`, `501`, `1000–5000`) via SAMR/LSA `LookupSids` calls to translate every numeric RID back into a real username.

### SMB & RPC Enumeration Toolchains

```text
# Windows lab syntax — anonymous IPC$ check (NOT C$, which requires admin)
net use \\192.0.2.50\IPC$ "" /u:""

# enum4linux-ng (Python successor to classic enum4linux)
enum4linux-ng -A 192.0.2.50 -oA enum_report

# smbclient — list shares anonymously
smbclient -L //192.0.2.50 -N

# rpcclient — interactive SAMR/LSA queries (hex 0x1f4 = decimal 500)
rpcclient -U "" -N 192.0.2.50
# Inside rpcclient: enumdomusers | enumdomgroups | querydominfo | queryuser 0x1f4 | lookupnames administrator

# NetExec (nxc, modern successor to CrackMapExec) — share & RID sweep concept
nxc smb 192.0.2.50 -u '' -p '' --shares
nxc smb 192.0.2.50 -u '' -p '' --rid-brute
```

---

## 4. SNMP Enumeration (UDP 161, 162)

**Simple Network Management Protocol (SNMP)** manages and monitors routers, switches, firewalls, UPS devices, printers, and servers:
- **UDP `161` (SNMP Agent):** Listens for manager queries (`GetRequest`, `GetNextRequest`, `GetBulkRequest`, `SetRequest`).
- **UDP `162` (SNMP Trap Manager):** Receives unsolicited alert traps pushed from managed devices.

In **SNMPv1 and SNMPv2c**, access relies solely on plaintext **Community Strings** sent unencrypted in every packet:
- **`public`** — default **Read-Only (RO)** string (leaks device inventory, routes, processes, and IPs).
- **`private`** — default **Read-Write (RW)** string (allows modifying configs, routes, or disabling interfaces).

### MIB Hierarchy & High-Yield OIDs

Every managed parameter lives inside a hierarchical **Management Information Base (MIB)** tree addressed by a dotted numeric **Object Identifier (OID)**:

```mermaid
flowchart TD
    ISO["iso (1)"] --> ORG["org (3)"] --> DOD["dod (6)"] --> INT["internet (1)"]
    INT --> MGMT["mgmt (2)"] --> MIB2["mib-2 (1)"]
    INT --> PRIV["private (4)"] --> ENT["enterprises (1) - Vendor OIDs"]
    MIB2 --> SYS["system (1) - OS, Uptime, Contact"]
    MIB2 --> IF["interfaces (2) - NICs, MACs, Speed"]
    MIB2 --> IP["ip (4) - Routes, ARP, Local IPs"]
    MIB2 --> TCP["tcp (6) - Open TCP Connections"]
    MIB2 --> HOST["host (25) - Processes, Software, Disks"]

    style ISO fill:#0f172a,stroke:#3b82f6,color:#fff
    style MIB2 fill:#1e293b,stroke:#06b6d4,color:#fff
    style SYS fill:#1e293b,stroke:#10b981,color:#fff
    style IF fill:#1e293b,stroke:#10b981,color:#fff
    style IP fill:#1e293b,stroke:#f59e0b,color:#fff
    style TCP fill:#1e293b,stroke:#a855f7,color:#fff
    style HOST fill:#064e3b,stroke:#22c55e,stroke-width:2px,color:#fff
    style ENT fill:#78350f,stroke:#f59e0b,color:#fff
```

| OID Prefix | MIB Branch | Extracted Data |
| :--- | :--- | :--- |
| **`1.3.6.1.2.1.1`** | `system` | Hostname, OS version (`sysDescr` `.1.1.0`), uptime, admin contact |
| **`1.3.6.1.2.1.2`** | `interfaces` | NIC list, MAC addresses, link status, bandwidth |
| **`1.3.6.1.2.1.4`** | `ip` | Routing table, assigned IP addresses, ARP cache |
| **`1.3.6.1.2.1.6`** | `tcp` | Active TCP sessions and listening ports |
| **`1.3.6.1.2.1.25`** | **`host` (Host Resources)** | **Running processes, installed software, CPU/storage, mounted volumes** |
| **`1.3.6.1.4.1`** | `enterprises` | Vendor-specific extensions (Cisco, Microsoft, HP, etc.) |

### SNMPv1 / v2c vs. SNMPv3 Security Levels

| Feature | SNMPv1 | SNMPv2c | SNMPv3 |
| :--- | :--- | :--- | :--- |
| **Authentication** | Plaintext community string | Plaintext community string | **USM** (User-based Security Model, HMAC-SHA/MD5) |
| **Encryption (Privacy)** | None (cleartext) | None (cleartext) | **AES** (legacy DES/3DES deprecated) |
| **Integrity Protection** | None | None | **HMAC-SHA** message authentication |
| **Exam Security Levels** | Unsecured | Unsecured | `noAuthNoPriv` → `authNoPriv` → **`authPriv`** |

- **`noAuthNoPriv`:** Username match only; no hash, no encryption.
- **`authNoPriv`:** Authenticated via HMAC-MD5/SHA; **payload remains unencrypted**.
- **`authPriv`:** Full protection — **HMAC-SHA authentication + AES encryption** *(gold standard)*.

### SNMP Toolchains

```bash
# Fast community string dictionary scan
onesixtyone -c community.txt 192.0.2.50

# Walk full MIB-2 tree or query a single OID (sysDescr)
snmpwalk -v2c -c public 192.0.2.50 1.3.6.1.2.1
snmpget -v2c -c public 192.0.2.50 1.3.6.1.2.1.1.1.0

# Friendly parsed summary (users, interfaces, routing, processes)
snmp-check 192.0.2.50 -c public
```

---

## 5. LDAP & Active Directory Enumeration (TCP 389, 636, 3268, 3269)

**Lightweight Directory Access Protocol (LDAP)** queries hierarchical directory services — most prominently **Microsoft Active Directory (AD)**:
- **TCP/UDP `389`:** Standard plaintext LDAP (may upgrade via StartTLS).
- **TCP `636`:** **LDAPS** (implicit SSL/TLS).
- **TCP `3268`:** AD **Global Catalog (GC)** plaintext (cross-domain forest searches).
- **TCP `3269`:** AD **Global Catalog over TLS**.

### Directory Naming Hierarchy & Filters

```mermaid
flowchart LR
    DC1["DC=corp"] --> DC2["DC=example"] --> OU1["OU=IT"] --> OU2["OU=Security"] --> CN["CN=Alice Smith"]

    style DC1 fill:#0f172a,stroke:#3b82f6,color:#fff
    style DC2 fill:#1e293b,stroke:#06b6d4,color:#fff
    style OU1 fill:#1e293b,stroke:#a855f7,color:#fff
    style OU2 fill:#1e293b,stroke:#f59e0b,color:#fff
    style CN fill:#064e3b,stroke:#10b981,color:#fff
```

Full **Distinguished Name (DN):** `CN=Alice Smith,OU=Security,OU=IT,DC=example,DC=corp` (`CN` = Common Name, `OU` = Organizational Unit, `DC` = Domain Component).

| Common LDAP Filter | What It Reveals in Active Directory |
| :--- | :--- |
| `(objectClass=user)` / `(&(objectCategory=person)(objectClass=user))` | Domain user accounts, emails, descriptions (sometimes leaked passwords!) |
| `(objectClass=group)` | Security groups and nested membership |
| `(objectClass=computer)` | Workstations, servers, and OS build attributes |
| `(adminCount=1)` | Protected / privileged accounts (e.g., Domain Admins) |
| `(servicePrincipalName=*)` | Accounts tied to Kerberos services (SPN discovery) |

### LDAP Interrogation Tools

```bash
# Anonymous bind test against base DN (safe read-only check)
ldapsearch -x -H ldap://192.0.2.10 -s base namingContexts

# Query user accounts and mail attributes (if anonymous or authenticated bind is allowed)
ldapsearch -x -H ldap://192.0.2.10 -b "DC=example,DC=corp" "(&(objectCategory=person)(objectClass=user))" sAMAccountName mail description
```

Other widely referenced CEH tools include **Sysinternals AD Explorer** (GUI tree inspection), **Softerra LDAP Browser**, **`ldapdomaindump`** (HTML/JSON AD dumps), **`windapsearch`**, and **BloodHound** (graphing complex AD permission and attack paths once authenticated).

---

## 6. NTP Enumeration (UDP 123)

**Network Time Protocol (NTP)** synchronizes clocks across **UDP `123`** using hierarchical **Stratum** levels (`Stratum 0` atomic/GPS reference → `Stratum 1` direct time servers → `Stratum 2+` downstream clients). Accurate timestamps are critical for Kerberos authentication, TLS certificates, and SIEM forensic correlation.

**The Legacy `monlist` Vulnerability:** Older `ntpd` builds (`< 4.2.7p26`) expose the `MON_GETLIST` (`monlist`) monitoring command, returning the **last 600 client IP addresses** that queried the server:
1. **Internal Enumeration:** Exposes internal host IPs, peers, OS builds, and network layout.
2. **DDoS Amplification:** An attacker spoofs a victim's IP in a tiny UDP `monlist` request and triggers up to **100+ large response packets** (**~500× amplification factor**). Newer NTP releases replace `monlist` with safer `mrulist`.

```bash
# Standard NTP status, peer, and legacy monlist checks (authorized labs)
ntpq -c rv 192.0.2.50
ntpq -c peers 192.0.2.50
ntpdate -q 192.0.2.50
ntpdc -c monlist 192.0.2.50
```

---

## 7. NFS & Legacy Unix/Linux RPC Enumeration (2049, 111)

**Network File System (NFS)** lets Unix/Linux systems mount remote directories over the network:
- **TCP/UDP `111` — RPCbind / Portmapper:** Directory service pointing clients to dynamic RPC program ports (`mountd`, `nlockmgr`, `rquotad`).
- **TCP/UDP `2049` — NFS Daemon:** Serves exported file systems (NFSv4 consolidates traffic onto TCP `2049` without requiring dynamic RPC ports).

**Key `/etc/exports` Misconfigurations:**
- Wildcard exports (`*`) permitting any IP to mount sensitive shares.
- **`no_root_squash`:** Lets a remote `root` user read/write files with local `root` privileges on the NFS server (default safe setting is **`root_squash`**, mapping remote UID `0` to unprivileged `nobody`).
- Writable exports exposing SSH keys (`.ssh/`), backups, or scripts.

```bash
# Enumerate registered RPC services and NFS exported paths
rpcinfo -p 192.0.2.50
showmount -e 192.0.2.50
nmap -p 111,2049 --script nfs-showmount,nfs-ls 192.0.2.50
```

| Legacy Unix/Linux Utility | Port / Mechanism | Information Exposed |
| :--- | :---: | :--- |
| **`rpcinfo -p`** | TCP/UDP `111` | Program IDs, versions, protocols, and ports of all RPC daemons |
| **`finger`** | TCP `79` | Logged-in usernames, full names, home dirs, `.plan` files, idle times |
| **`rusers -l`** | Dynamic RPC | Users logged onto remote Unix hosts across the subnet |
| **`rwho`** | UDP `513` | Broadcast-based list of active users on LAN hosts |

---

## 8. SMTP Enumeration (TCP 25, 465, 587)

**Simple Mail Transfer Protocol (SMTP)** handles email routing: **TCP `25`** (server-to-server relay/MTA), **TCP `465`** (SMTPS implicit TLS), and **TCP `587`** (client mail submission with STARTTLS). Misconfigured MTAs leak valid employee usernames through three commands:
- **`VRFY <user>`:** Directly asks whether a local mailbox exists.
- **`EXPN <list>`:** Expands a distribution/mailing list to reveal member addresses.
- **`RCPT TO:<email>`:** Tests whether the server accepts delivery for a recipient during a mail transaction (even when `VRFY` and `EXPN` are disabled!).

```mermaid
sequenceDiagram
    autonumber
    participant A as Auditor (TCP 25)
    participant M as Misconfigured SMTP Server

    A->>M: VRFY alice
    M-->>A: 250 2.1.5 alice@example.corp (Exists)
    A->>M: VRFY fakeuser99
    M-->>A: 550 5.1.1 User unknown (Does Not Exist)
    A->>M: EXPN admins
    M-->>A: 250-alice@example.corp / 250-bob@example.corp (List Exposed)
    A->>M: MAIL FROM:<test@example.org> then RCPT TO:<finance@example.corp>
    M-->>A: 250 Recipient OK (Mailbox Confirmed)
```

| SMTP Status Code | Meaning | Enumeration Value |
| :---: | :--- | :--- |
| **`250`** | Requested mail action okay / completed | Confirms valid user or list expansion |
| **`251`** | User not local; will forward | Reveals valid forwarded address |
| **`252`** | Cannot `VRFY` user, will accept & attempt delivery | **Hardened behavior** — blocks naive `VRFY` probing |
| **`550`** | Mailbox unavailable / user unknown | Confirms invalid username (enables differential enumeration) |
| **`551` / `553`** | User not local / invalid mailbox syntax | Helps infer domain or formatting rules |

```bash
# Automated SMTP user validation in authorized labs
smtp-user-enum -M VRFY -U users.txt -t 192.0.2.25
smtp-user-enum -M RCPT -U users.txt -t 192.0.2.25
```

---

## 9. DNS Enumeration (TCP/UDP 53)

While initial DNS recon begins in Module 02, active DNS enumeration extracts internal network layouts and AD infrastructure:

- **Zone Transfer (`AXFR` over TCP `53`):** Requests a complete copy of a domain's zone file. Standard DNS queries use **UDP `53`**, but **zone transfers (and responses >512 bytes) use TCP `53`**. Misconfigured authoritative servers leak every subdomain, internal RFC 1918 host, and mail gateway in one shot.
- **Active Directory `SRV` Records:** Querying `_ldap._tcp.dc._msdcs.<domain>` or `_kerberos._tcp.<domain>` reveals Domain Controllers and Global Catalog servers immediately.
- **DNS Cache Snooping (`RD=0`):** Sends a **non-recursive** query (Recursion Desired bit set to `0`) to a target recursive resolver. If the resolver replies with a cached record instead of refusing/missing, it proves internal users recently visited that domain (highlighting banking, cloud SaaS, or vendor portals).
- **DNSSEC Zone Walking:** Standard `NSEC` records chain alphabetically and allow listing every hostname in a zone; **`NSEC3`** hashes names to impede walking.

```bash
# Attempt zone transfer (TCP 53) & inspect AD SRV records
dig axfr @ns1.example.corp example.corp
dig _ldap._tcp.dc._msdcs.example.corp SRV

# Non-recursive cache snooping check (RD=0 -> +norecurse)
dig +norecurse @192.0.2.53 portal.vendor.example

# Reverse PTR & automated discovery tools
dnsrecon -d example.corp -t std,axfr
```

---

## 10. Specialized Enumeration: IPsec, VoIP/SIP, BGP, Windows & Linux

### IPsec IKE Enumeration (UDP 500, 4500)

**Internet Key Exchange (IKE)** negotiates Security Associations (SAs) for IPsec VPN tunnels (**ESP = IP Protocol `50`**, **AH = IP Protocol `51`**; NAT Traversal uses **UDP `4500`**):
- **Main Mode (6 messages):** Protects identity information inside encrypted payloads; far safer.
- **Aggressive Mode (3 messages):** Faster, but transmits the peer ID and **Pre-Shared Key (PSK) hash** unencrypted in the response — enabling offline dictionary/GPU cracking against weak PSKs.

```bash
# Fingerprint VPN gateway and test for Aggressive Mode negotiation
ike-scan -M 192.0.2.1
ike-scan -A -M 192.0.2.1
```

### VoIP / SIP Enumeration (5060, 5061)

**Session Initiation Protocol (SIP)** sets up voice and video calls (**UDP/TCP `5060`** plaintext; **TCP `5061`** encrypted SIPS over TLS). Using `OPTIONS`, `REGISTER`, or `INVITE` queries, auditors with **SIPVicious (`svmap`, `svwar`)** map active PBX servers, firmware banners, and valid phone extensions. *(Note: actual voice audio streams typically ride over RTP/SRTP on high UDP ports.)*

```bash
# Identify SIP-enabled PBX servers in an authorized VoIP lab
svmap 192.0.2.0/24
```

### BGP Enumeration (TCP 179)

**Border Gateway Protocol (BGP)** exchanges routing prefixes between **Autonomous Systems (ASes)** over **TCP `179`**. Analysts inspect AS numbers (ASNs), peering relationships, and announced IP blocks using RIR Whois queries, public **Looking Glass** servers, and RouteViews data to map an organization's full external edge before scanning.

### Windows & Linux Local Enumeration

Once inside an authorized shell (bridging into Module 06 post-exploitation), local enumeration maps privilege escalation opportunities:

| Platform | Key Safe Enumeration Commands / Targets | What They Reveal |
| :--- | :--- | :--- |
| **Windows** | `whoami /priv`, `whoami /groups`, `net user`, `net localgroup administrators`, `systeminfo`, `Get-ADUser`, `Get-ADComputer` | Privileges (e.g., `SeImpersonatePrivilege`), OS patch level, local admins, AD objects |
| **Linux** | `id`, `uname -a`, `cat /etc/passwd`, `ss -tulpn`, `ps aux`, `cat /etc/exports`, `find / -perm -4000 2>/dev/null` | Kernel version, user accounts, listening local services, NFS exports, SUID binaries |

---

## 11. Master CEH Enumeration Decision Flowchart

```mermaid
flowchart TD
    Open["Open Service Found (Module 03)"] --> Port{"Which Port?"}
    Port -- "137-139 / 445 / 135" --> SMB["NetBIOS & SMB (nbtstat, enum4linux-ng, rpcclient, IPC$ / RID)"]
    Port -- "161 / 162" --> SNMP["SNMP (onesixtyone, snmpwalk OID 1.3.6.1.2.1.25)"]
    Port -- "389 / 636 / 3268" --> LDAP["LDAP / AD (ldapsearch, AD Explorer, SPNs)"]
    Port -- "123" --> NTP["NTP (ntpq, monlist check)"]
    Port -- "111 / 2049" --> NFS["NFS / RPC (rpcinfo -p, showmount -e)"]
    Port -- "25 / 465 / 587" --> SMTP["SMTP (VRFY / EXPN / RCPT TO)"]
    Port -- "53 (TCP)" --> DNS["DNS (AXFR, SRV, Cache Snoop RD=0)"]
    Port -- "500 / 5060 / 179" --> Spec["IPsec ike-scan | SIP svmap | BGP Looking Glass"]

    SMB --> Gold["Blueprint: Users, Groups, Shares, Routes, Policies"]
    SNMP --> Gold
    LDAP --> Gold
    NTP --> Gold
    NFS --> Gold
    SMTP --> Gold
    DNS --> Gold
    Spec --> Gold
    Gold --> Next["Pivot to Module 05 (Vuln Analysis) & Module 06 (System Hacking)"]

    style Open fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style Port fill:#1e293b,stroke:#06b6d4,color:#fff
    style Gold fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#fff
    style Next fill:#450a0a,stroke:#ef4444,color:#fff
```

---

## CEH v13 AI Perspective

- **AI-Assisted Output Triage:** Enumeration tools produce huge, messy text/JSON dumps (`enum4linux-ng`, `snmpwalk`, `ldapsearch`). CEH v13 highlights using LLMs (on sanitized lab output) to cluster anomalies, surface forgotten service accounts with sensitive `description` fields, correlate user naming conventions across SMB/LDAP/SMTP, and propose the highest-signal follow-up checks.
- **Automated Protocol Correlation:** AI scripts cross-reference SNMP running-process tables (`1.3.6.1.2.1.25.4`) with discovered open ports and AD descriptions to spot undocumented databases or shadow IT apps immediately.
- **Blue-Team UEBA & Anomaly Detection:** Defenders train behavioral models to catch slow, distributed enumeration — such as a workstation querying hundreds of AD objects via LDAP (`4662`), cycling SAM RIDs incrementally, or issuing uncommon `VRFY`/`EXPN` commands outside normal user behavior.

---

## Defense, Hardening & Detection Engineering

```mermaid
flowchart TD
    D["Per-Protocol Enumeration Hardening"] --> W["Windows / SMB / LDAP (RestrictAnonymous=2, SMB Signing, LDAP Signing)"]
    D --> N["Network Mgmt (SNMPv3 authPriv, Block 161/162 at Edge)"]
    D --> U["Unix & Time (NFS root_squash, NTP disable monitor)"]
    D --> M["Mail & DNS (Disable VRFY/EXPN, Restrict AXFR + TSIG)"]
    D --> S["Edge (IKEv2 Certs, SIP TLS 5061, BGP RPKI)"]

    style D fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style W fill:#1e293b,stroke:#a855f7,color:#fff
    style N fill:#1e293b,stroke:#06b6d4,color:#fff
    style U fill:#1e293b,stroke:#10b981,color:#fff
    style M fill:#1e293b,stroke:#f59e0b,color:#fff
    style S fill:#1e293b,stroke:#ef4444,color:#fff
```

| Protocol | Mandatory Hardening Controls |
| :--- | :--- |
| **NetBIOS (`137–139`)** | Disable NetBIOS over TCP/IP where unnecessary; block UDP `137`/`138` and TCP `139` at perimeter & internal firewalls |
| **SMB & MSRPC (`445`, `135`)** | Set `RestrictAnonymous = 2` and `RestrictAnonymousSAM = 1` in `HKLM\SYSTEM\CurrentControlSet\Control\Lsa`; **disable SMBv1**; enforce **SMB Signing** & SMBv3 encryption; block TCP `445` and `135` at Internet edge |
| **SNMP (`161`, `162`)** | Remove `public`/`private`; migrate to **SNMPv3 with `authPriv`** (HMAC-SHA + AES); apply strict ACLs allowing only the NMS IP; block UDP `161`/`162` externally |
| **LDAP / AD (`389`, `636`, `3268`)** | Disable anonymous LDAP binds; enforce **LDAPS (`636`)**, **LDAP Signing**, and **Channel Binding** to stop relay/tampering; audit `description` fields for passwords |
| **NTP (`123`)** | Upgrade `ntpd` (`≥ 4.2.7p26`) or use `chrony`; add **`disable monitor`** in `ntp.conf` to kill `monlist`; restrict queries (`restrict default kod nomodify notrap nopeer noquery`) |
| **NFS (`2049`, `111`)** | Export only to explicit IPs (never `*`); enforce **`root_squash`** (or `all_squash`); use **NFSv4** with Kerberos (`krb5p`); block ports `111`/`2049` at perimeter |
| **SMTP (`25`, `465`, `587`)** | Disable **`VRFY`** and **`EXPN`** (return `252` or `502`); return uniform responses on `RCPT TO` where feasible; rate-limit invalid recipients & enable tarpitting; enforce SPF/DKIM/DMARC |
| **DNS (`53`)** | Restrict **`AXFR`** strictly to authorized secondary servers authenticated with **TSIG**; use **Split-Horizon DNS**; disable open recursion on authoritative servers (blocks cache snooping & amplification); deploy **`NSEC3`** if using DNSSEC |
| **IPsec (`500`, `4500`)** | Prefer **IKEv2** and **Main Mode** with X.509 certificates instead of Aggressive Mode + weak PSKs |
| **VoIP / SIP (`5060`, `5061`)** | Migrate to **SIPS (TLS `5061`) + SRTP**; enforce strong SIP digest auth, fail2ban/rate limits, and IP allow-lists |
| **BGP (`179`)** | Authenticate peers with **TCP-AO / MD5**, apply **GTSM (TTL Security)**, prefix filtering, and **RPKI** Route Origin Validation |
| **Legacy Unix (`79`, `513`, `514`)** | Disable `finger`, `rwho`, `rusers`, `rlogin`, and `rsh` entirely; use SSH exclusively |

**High-Value Detection & Event Telemetry:**
- **Windows Security Events:** `4624` (Logon Type `3` with `ANONYMOUS LOGON` — null session indicator), `4661` / `4799` (SAM/local group membership enumeration), `4662` (anomalous AD object reads), `5140` / `5145` (access to `IPC$` / `SYSVOL` / hidden shares).
- **Network / SIEM Indicators:** Burst of `SNMP GetNext/GetBulk` OID walks, inbound TCP `53` `AXFR` requests from unknown IPs, UDP `123` `monlist` packets, rapid `SMTP 550` failures from one IP, and sequential `LookupSids` RID increments.

---

## High-Yield Exam Traps & Quick Distinctions

| Exam Topic / Question Pattern | Exact Answer to Pick | Common Trap (Distractor) |
| :--- | :--- | :--- |
| **NetBIOS suffix for File & Print Sharing** | **`<20>` Unique** | `<00>` (Workstation/Domain name) |
| **NetBIOS suffix for Primary Domain Controller** | **`<1B>` Unique** (Domain Master Browser) | `<1D>` (Local **subnet** Master Browser only) |
| **NetBIOS suffix revealing logged-in username** | **`<03>` Unique** (Messenger Service) | `<1C>` (Domain Controllers group) |
| **Fixed RID for built-in Administrator vs Guest** | **`500`** Admin / **`501`** Guest | `1000` (first custom user) or `502` (`KRBTGT`) |
| **Null Session target share** | **`\\target\IPC$`** (`""` / `""`) | `\\target\C$` or `ADMIN$` (require Admin creds!) |
| **Registry key blocking anonymous SMB enum** | **`RestrictAnonymous = 2`** | `RestrictAnonymous = 0` (allows default legacy access) |
| **SNMP Agent vs Trap ports & transport** | **UDP `161`** (Agent) / **UDP `162`** (Trap) | Swapping `161`/`162` or saying SNMP uses TCP |
| **Strongest SNMPv3 security level** | **`authPriv`** (HMAC-SHA + AES encryption) | `authNoPriv` (auth only — **cleartext payload!**) |
| **MIB OID for Host Resources (processes/software)** | **`1.3.6.1.2.1.25`** | `1.3.6.1.2.1.1` (`system` metadata only) |
| **LDAP plaintext / LDAPS / GC / GC-TLS ports** | **`389` / `636` / `3268` / `3269`** | Calling `3268` encrypted (encrypted GC is `3269`!) |
| **NTP `monlist` impact & fix** | Last **600 client IPs** + **500× DDoS**; fix: `disable monitor` | Claiming `monlist` gives direct Remote Code Execution |
| **NFS discovery command & safe export option** | **`showmount -e`** + **`root_squash`** | `no_root_squash` (dangerous — gives remote root!) |
| **SMTP `VRFY` vs `EXPN` vs `RCPT TO`** | `VRFY` checks user / `EXPN` expands list / `RCPT TO` tests mail recipient | Thinking disabling `VRFY` alone stops `RCPT TO` probing |
| **Protocol/Port used by DNS Zone Transfer (`AXFR`)** | **TCP `53`** | UDP `53` (used for normal short DNS lookups) |
| **DNS Cache Snooping flag** | **`RD=0`** (Recursion Desired = 0 / `+norecurse`) | `RD=1` (forces recursive lookup, polluting cache!) |
| **IPsec IKE mode that leaks PSK hash** | **Aggressive Mode** (3 messages, UDP `500`) | Main Mode (6 messages, protects identity) |

---

## Practice Check (3 Original 312-50-Style Questions)

**Q1.** Running `nbtstat -A 192.0.2.40` returns `ACME <1B> UNIQUE`, `SRV-01 <20> UNIQUE`, and `MLEE <03> UNIQUE`. What three facts did the analyst just learn?

<details>
<summary>Show Answer & Rationale</summary>

**Answer:** `ACME` has its **Domain Master Browser / PDC** on this host (`<1B>`), **File & Print Sharing** is enabled (`<20>`), and **`mlee`** is registered as the **logged-in user** (`<03>`).  
**Rationale:** Remember the big three exam suffixes: `<1B>` Unique = Domain Master Browser (PDC), `<20>` Unique = Server Service (SMB shares active), `<03>` Unique = Messenger Service (logged-in username). Don't confuse `<1B>` with `<1D>` (subnet-only Master Browser).

</details>

**Q2.** A compliance auditor verifies that a router runs SNMPv3 configured with `authNoPriv` using SHA authentication. Why does the auditor still mark the configuration as a finding?

<details>
<summary>Show Answer & Rationale</summary>

**Answer:** **`authNoPriv` does NOT encrypt the SNMP payload**, exposing configuration data, IPs, and MIB values in cleartext to passive sniffers.  
**Rationale:** SNMPv3 requires **`authPriv`** (HMAC-SHA authentication **plus** AES encryption) to guarantee both integrity/authentication and confidentiality.

</details>

**Q3.** A Linux engineer exports `/srv/backups` to a subnet in `/etc/exports` with `(rw,no_root_squash)` so automated backup scripts work cleanly. What critical risk does this introduce?

<details>
<summary>Show Answer & Rationale</summary>

**Answer:** Any remote user with `root` (UID `0`) access on a permitted client machine can mount `/srv/backups` and act with **full local `root` privileges** inside that export (modifying/reading root-owned files or planting privileged artifacts).  
**Rationale:** NFS should enforce **`root_squash`** (mapping remote UID `0` to `nobody`), narrow host ACLs to explicit IPs instead of broad subnets, and prefer NFSv4 authenticated with Kerberos.

</details>

---

## Related Repository Resources

- [Nmap Masterclass](../../tools/Nmap/README.md) — NSE scripts for SMB, SNMP, LDAP, NFS, NTP, SMTP, and DNS enumeration
- [Module 03 — Scanning Networks](../Module%2003/README.md) — finding the live hosts and open ports interrogated here
- [Module 05 — Vulnerability Analysis](../Module%2005/README.md) — translating enumerated services and configurations into prioritized risk
- [CEH Exam Pattern & Practice Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) — full 312-50 blueprint and practice drills

---

<div align="center">

[⬅️ Previous: Module 03 — Scanning Networks](../Module%2003/README.md) | [📖 CEH Hub](../README.md) | [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) | [Next: Module 05 — Vulnerability Analysis ➡️](../Module%2005/README.md)

*Cyber-Blog • Educational Cybersecurity Reference*

</div>
