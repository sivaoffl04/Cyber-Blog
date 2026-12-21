<div align="center">

![CEH v13 Official Exam Blueprint v5.0 & Pattern](./images/diagrams/cehv13_exam_blueprint.png)

# 🧪 CEH v13 — Full-Length 125-Question Weighted Mock Exam
### Exact EC-Council Transcript Distribution • 4-Hour Simulation • Log, Nmap, Email Header, HTTP & Cloud IAM Artifacts

[![Questions](https://img.shields.io/badge/Total-125%20Questions-ef4444?style=for-the-badge&logo=target)](#exam-section-blueprint)
[![Duration](https://img.shields.io/badge/Timer-4%20Hours%20(240%20Min)-6366f1?style=for-the-badge)](#pacing-guide)
[![Artifacts](https://img.shields.io/badge/Focus-Logs%20%7C%20Nmap%20%7C%20Headers%20%7C%20IAM-06b6d4?style=for-the-badge)](#section-1--network-and-perimeter-hacking-q1q30--30-questions)
[![Scope](https://img.shields.io/badge/Original-Educational%20%26%20RFC%205737-10b981?style=for-the-badge)](#exam-section-blueprint)

[🏠 CEH Hub](./README.md) • [📘 Master Lesson](./CEHv13_COMPLETE_MASTER_LESSON.md) • [🎯 Exam Guide](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [🗺️ Repo Root](../README.md)

</div>

---

> [!IMPORTANT]
> **Original Educational Simulation Notice:** All **125 questions** below are **100% original**, written for defensive and exam-preparation practice using reserved **RFC 5737** addresses (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`). No copyrighted/leaked EC-Council exam items or offensive payloads appear here.

## Exam Section Blueprint

| Section | Official Transcript Domain | Questions | Exact Count | Exact % |
| :---: | :--- | :---: | :---: | :---: |
| **1** | Network and Perimeter Hacking *(M08–M12)* | `Q1`–`Q30` | **30** | `24.0%` |
| **2** | Reconnaissance Techniques *(M02–M04)* | `Q31`–`Q51` | **21** | `16.8%` |
| **3** | System Hacking Phases & Attack Techniques *(M05–M07)* | `Q52`–`Q70` | **19** | `15.2%` |
| **4** | Web Application Hacking *(M13–M15)* | `Q71`–`Q88` | **18** | `14.4%` |
| **5** | Mobile Platform, IoT, and OT Hacking *(M17–M18)* | `Q89`–`Q100` | **12** | `9.6%` |
| **6** | Information Security & Ethical Hacking Overview *(M01)* | `Q101`–`Q107` | **7** | `5.6%` |
| **7** | Cloud Computing *(M19)* | `Q108`–`Q113` | **6** | `4.8%` |
| **8** | Cryptography *(M20)* | `Q114`–`Q119` | **6** | `4.8%` |
| **9** | Wireless Network Hacking *(M16)* | `Q120`–`Q125` | **6** | `4.8%` |
| **Total** | **9 Official Domains** | **`Q1`–`Q125`** | **125** | **`100.0%`** |

## Pacing Guide
- **Target Pace:** ~`90–100` seconds per question (finish Pass 1 at `~190 min`, reserve `50 min` for flagged artifacts).
- **End-of-Exam Section:** Review conceptual mechanisms at the very end **after** completing all 125 items.

---

## Section 1 — Network and Perimeter Hacking (`Q1`–`Q30` | 30 Questions)

**Q1.** Review the switch alert log below:
```text
%SW_MATM-4-MACFLAP_NOTIF: Host 0000.0c07.ac01 in vlan 10 is flapping
  between port Gi1/0/14 and port Gi1/0/22 (182 changes/min)
%DAI-4-DHCP_SNOOPING_DENY: 42 invalid ARPs (req) on Gi1/0/22,
  src 192.0.2.1 -> aa:bb:cc:00:99:11
```
What is occurring on port `Gi1/0/22`, and which prerequisite must already be active for Dynamic ARP Inspection (DAI) to validate these frames?
- A) Normal Spanning Tree convergence — disable PortFast
- B) Layer 2 Address Resolution Protocol (ARP) poisoning attempt — requires **DHCP Snooping** binding table
- C) Wireless channel overlap — change to channel `6`
- D) HTTP cookie expiration — enable `HttpOnly`

**Q2.** Inspect this email header excerpt (top to bottom):
```text
Received: from mail.corp.example (198.51.100.5) by mx.target.example; Mon 21 Dec
Received: from relay.partner.example (203.0.113.19) by mail.corp.example; Mon 21 Dec
Authentication-Results: mx.target.example;
  spf=fail (sender IP 203.0.113.19 not authorized) smtp.mailfrom=billing-check.example;
  dkim=none; dmarc=fail (p=reject)
From: "CFO Office" <cfo@corp.example>
```
Which interpretation is most accurate?
- A) Originating relay `203.0.113.19` failed Sender Policy Framework (SPF) and Domain-based Message Authentication, Reporting & Conformance (DMARC), indicating likely sender spoofing
- B) The email passed DomainKeys Identified Mail (DKIM) cleanly and should be trusted
- C) Always ignore `Authentication-Results` and trust the `From:` display name
- D) `203.0.113.19` must be ignored because headers are read top to bottom only

**Q3.** A SOC analyst sees this `tcpdump` capture summary on an internal Ethernet link:
```text
10:12:01.102 IP 192.0.2.50.54112 > 192.0.2.10.21: Flags [P.], seq 1:12
10:12:01.103 USER admin
10:12:01.201 PASS Winter2026!
```
Which protocol risk and primary remediation apply?
- A) Plaintext File Transfer Protocol (FTP) credential exposure — migrate to SSH File Transfer Protocol (SFTP) or FTPS
- B) DNS zone transfer failure — add a PTR record
- C) MAC flooding — disable switch trunks
- D) Session fixation — lengthen cookie lifetime

**Q4.** A switch port `Fa0/9` suddenly records `4,500` distinct source MAC addresses in `8` seconds and begins flooding unicast traffic to every port. Which feature stops this?
- A) `switchport port-security` limiting allowed MACs per port
- B) Disabling TLS 1.3
- C) Increasing DHCP lease time
- D) Enabling Telnet

**Q5.** Users on VLAN `20` lose connectivity after thousands of randomized DHCP Discover messages deplete the address pool, followed by a workstation advertising itself as default gateway. Which control prevents the rogue server?
- A) DHCP Snooping marking only real server uplinks as trusted
- B) Changing HTTP ports to `8080`
- C) Disabling DNSSEC
- D) Enabling ICMP redirects

**Q6.** Which Wireshark display filter isolates suspected duplicate IP-to-MAC ARP conflicts cleanly?
- A) `arp.duplicate-address-detected`
- B) `http.request.method == "POST"`
- C) `udp.port == 123`
- D) `tcp.flags.fin == 1`

**Q7.** A network administrator needs **lossless passive capture** on a saturated `10 Gbps` core trunk link without adding switch CPU load. Which hardware option fits best?
- A) Passive fiber Test Access Point (`TAP`)
- B) Software sniffer on a shared hub
- C) Oversubscribed SPAN mirror port
- D) Enabling SNMPv1 polling

**Q8.** A finance clerk receives a phone call with spoofed caller ID mimicking the CEO, demanding an immediate wire transfer using a voice that sounds authentic. What defense stops this Artificial Intelligence (AI)-enabled attack?
- A) Checking the caller ID display name
- B) Out-of-band callback to a pre-approved directory number plus dual-person finance approval
- C) Changing corporate Wi-Fi channels
- D) Reviewing email font styling

**Q9.** An authorized employee politely holds a restricted server-room door open for an unbadged courier carrying heavy boxes. How does CEH classify this?
- A) Tailgating (without consent)
- B) Piggybacking (unwitting employee consent)
- C) Watering hole
- D) Dumpster diving

**Q10.** An email embeds a QR code pointing to a credential-harvesting site so text-only URL scanners miss the link. What social engineering label fits?
- A) Quishing (QR phishing)
- B) Baiting
- C) Pretexting
- D) Diversion theft

**Q11.** Attackers clone a real past vendor email thread, swap the attachment, and resend it to the accounting team. Which technique is this?
- A) Clone phishing
- B) Honey trap
- C) Vishing
- D) Shoulder surfing

**Q12.** Which DNS record allows receiving mail servers to instruct senders on enforcing quarantine/reject policy when SPF and DKIM fail alignment?
- A) `DMARC`
- B) `PTR`
- C) `CNAME`
- D) `AAAA`

**Q13.** Which phishing-resistant Multi-Factor Authentication (MFA) standard binds authentication cryptographically to the legitimate site origin?
- A) `FIDO2 / WebAuthn`
- B) SMS one-time codes
- C) Static security questions
- D) Reused four-digit PINs

**Q14.** Review this NetFlow alert snippet:
```text
src=198.51.100.88:53  -> dst=203.0.113.10:49102  proto=UDP  bytes=3950
src=192.0.2.71:123    -> dst=203.0.113.10:49105  proto=UDP  bytes=42100
src=198.51.100.44:11211 -> dst=203.0.113.10:49108 proto=UDP bytes=184000
```
Which attack pattern and ISP-level anti-spoofing standard match this traffic?
- A) Distributed Reflected DoS (DRDoS) amplification (DNS, NTP, Memcached) — stopped upstream by **BCP 38 / uRPF**
- B) Internal SQL injection — fix with `HttpOnly`
- C) Session fixation — regenerate IDs
- D) Passive Wi-Fi monitoring — enable `802.11w`

**Q15.** A web server log shows `800` simultaneous connections slowly transmitting incomplete HTTP header lines every `12` seconds using minimal bandwidth until worker slots hit `100%`. Which attack is this?
- A) Slowloris (Layer 7 exhaustion)
- B) Smurf attack
- C) Fraggle attack
- D) Ping of Death

**Q16.** A Linux edge firewall displays `60,000` half-open entries in `SYN-RECEIVED` state with unreachable spoofed source IPs. Which OS-level setting relieves queue exhaustion immediately?
- A) TCP **SYN Cookies**
- B) Disabling firewall rules
- C) Enabling Telnet access
- D) Removing reverse DNS

**Q17.** Which packet-level attack sends spoofed **UDP** broadcast traffic to provoke massive replies toward a victim?
- A) Fraggle attack
- B) Smurf attack
- C) Land attack
- D) Teardrop attack

**Q18.** Which attack sets **source IP equal to destination IP** and **source port equal to destination port** inside a forged SYN packet?
- A) Land attack
- B) Slowloris
- C) ARP poisoning
- D) DHCP starvation

**Q19.** During an imminent volumetric flood threatening all corporate transit links, which last-resort ISP routing action drops traffic aimed at the single targeted IP upstream?
- A) Border Gateway Protocol (BGP) Remotely Triggered Black Hole (`RTBH`)
- B) Changing local desktop DNS
- C) Disabling HTTPS certificates
- D) Enabling `monlist` on NTP

**Q20.** Which botnet Command and Control (C2) architecture eliminates a single central takedown server by relaying instructions across infected peers?
- A) Peer-to-Peer (`P2P`) C2
- B) Single IRC channel
- C) Single static web page
- D) Local flat hosts file

**Q21.** Review this HTTP response header:
```http
HTTP/1.1 200 OK
Set-Cookie: sid=8f92a31c; Path=/; HttpOnly; Secure; SameSite=Lax
Strict-Transport-Security: max-age=31536000; includeSubDomains
```
What specific protection does **`HttpOnly`** add here that **`Secure`** alone does not?
- A) Blocks client-side JavaScript (`document.cookie`) from reading `sid`
- B) Compresses HTML images automatically
- C) Prevents DNS spoofing
- D) Enables session reuse across plaintext HTTP

**Q22.** A security tester visits a login page, notes pre-login cookie `sid=TEST123`, signs in, and observes the server still keeps `sid=TEST123` active post-login. What vulnerability and fix apply?
- A) Session Fixation — rotate to a fresh CSPRNG session identifier immediately upon authentication
- B) Clickjacking — add `X-Frame-Options`
- C) Buffer overflow — enable ASLR
- D) Weak Wi-Fi — migrate to WPA3

**Q23.** An infostealer exfiltrates an employee's signed-in browser cookies (`203.0.113.15`), bypassing both password and MFA. Which immediate containment step ends misuse?
- A) Revoke server-side sessions and refresh tokens immediately (and evaluate DPoP/CAE)
- B) Rename the user's Wi-Fi network
- C) Clear only local image cache on the laptop
- D) Disable IdP sign-in audit logs

**Q24.** Which JWT defect allows an untrusted client to alter role claims without knowing a valid private signing key?
- A) Parser accepting unsigned `alg: none` tokens or weak guessable HMAC secrets
- B) Short `exp` lifetime values
- C) Validated asymmetric RS256 public keys
- D) Strict `iss`/`aud` verification

**Q25.** Malware residing *inside* the browser modifies a bank transfer amount right after TLS decryption completes. Which attack type is this?
- A) Man-in-the-Browser (`MitB`)
- B) Session sidejacking on open Wi-Fi
- C) ICMP Smurf flood
- D) MAC address spoofing

**Q26.** Which network control sits **inline** and **actively drops** packets violating detection rules rather than merely alerting passively?
- A) Intrusion Prevention System (`IPS`)
- B) Passive mirror-port NIDS
- C) Offline log archive
- D) Read-only DNS resolver

**Q27.** Review this firewall deployment:
```text
[Internet] -> [Outer Firewall] -> [DMZ: Web, Mail] -> [Inner Firewall] -> [Internal LAN]
```
Which classic perimeter topology is depicted?
- A) Screened Subnet (DMZ)
- B) Dual-homed hub
- C) Flat unmanaged bridge
- D) Single public workstation

**Q28.** An IPS produces *zero alerts* while real unauthorized data transfer occurs across an uninspected encrypted tunnel. How is this classified?
- A) False Negative (`FN`) — missed real attack
- B) False Positive (`FP`) — noisy benign alert
- C) True Positive (`TP`) — accurate catch
- D) True Negative (`TN`) — clean baseline

**Q29.** How do blue teams defend reliably against fragmentation-based IDS evasion?
- A) Stateful packet reassembly and protocol normalization before detection inspection
- B) Turning off firewall logging during peak hours
- C) Permitting arbitrary outbound IPv6 traffic
- D) Ignoring fragmented frames unconditionally

**Q30.** Why is an isolated **low-interaction honeypot** safer than a high-interaction real-OS decoy on an enterprise VLAN?
- A) Emulates limited service banners only, lowering escape and pivot risk
- B) Hosts real corporate payroll databases
- C) Replaces software patching entirely
- D) Disables all outbound firewall rules

---

## Section 2 — Reconnaissance Techniques (`Q31`–`Q51` | 21 Questions)

**Q31.** Review this Nmap scan output:
```text
$ nmap -Pn -sS -sV -p 22,80,445 192.0.2.40
PORT    STATE    SERVICE       VERSION
22/tcp  open     ssh           OpenSSH 9.6p1
80/tcp  open     http          nginx 1.24.0
445/tcp filtered microsoft-ds
```
What does `445/tcp filtered` specifically mean?
- A) A firewall or filter dropped probes silently, so Nmap cannot confirm open vs. closed
- B) SMB actively accepted connections and returned a `SYN-ACK`
- C) The port replied with `RST` indicating no service listens
- D) The host is definitely powered off

**Q32.** An analyst runs `nmap -sF 198.51.100.12` against a Linux server compliant with RFC 793. Port `22` gives **no response**, and port `23` returns **`RST`**. How does Nmap classify them?
- A) `22` `open|filtered`, `23` `closed`
- B) `22` `closed`, `23` `open`
- C) Both `open`
- D) `22` `unfiltered`, `23` `filtered`

**Q33.** Why does an RFC 793 `FIN`/`NULL`/`XMAS` scan fail to distinguish open from closed ports on default **Microsoft Windows** hosts?
- A) Windows replies with **`RST` to both open and closed ports**, causing all reachable ports to look `closed`
- B) Windows blocks all TCP traffic natively
- C) Windows only runs UDP services
- D) Windows replies with ICMP Echo Reply to FIN packets

**Q34.** Which Nmap scan flag maps **firewall rulesets** (`filtered` vs. `unfiltered`) rather than determining `open` vs. `closed` ports?
- A) `-sA` (TCP ACK scan)
- B) `-sT` (TCP Connect scan)
- C) `-sU` (UDP scan)
- D) `-sn` (Ping sweep only)

**Q35.** Which Nmap port state is **unique to the Idle/Zombie scan (`-sI`)**?
- A) `closed|filtered`
- B) `open`
- C) `closed`
- D) `unfiltered`

**Q36.** Examine this ping diagnostic line:
```text
64 bytes from 203.0.113.20: icmp_seq=1 ttl=57 time=14.2 ms
```
Assuming a normal path of `< 15` router hops, which OS family is `203.0.113.20` *most likely* running?
- A) Linux / Unix / macOS (default initial TTL **`64`**)
- B) Microsoft Windows (default initial TTL `128`)
- C) Cisco IOS (default initial TTL `255`)
- D) Solaris SPARC (default initial TTL `254`)

**Q37.** Which Nmap timing template balances fast scanning on reliable internal lab links without the severe packet-drop risk of `-T5`?
- A) `-T4` (Aggressive)
- B) `-T0` (Paranoid)
- C) `-T1` (Sneaky)
- D) `-T2` (Polite)

**Q38.** Why does `nmap -sT` leave noisier traces in application logs than `-sS`?
- A) `-sT` completes the **full 3-way TCP handshake**, establishing a real connection before closing
- B) `-sT` encrypts all packets using TLS 1.3
- C) `-sT` sends zero packets to the target
- D) `-sT` operates strictly over Layer 2 ARP

**Q39.** Which passive reconnaissance source reveals subdomains issued TLS certificates **without sending a single packet to target servers**?
- A) Certificate Transparency logs (`crt.sh`)
- B) Direct Nmap `-sV` scan
- C) Active SMB share probing
- D) SMTP `VRFY` interrogation

**Q40.** Inspect this `dig` output snippet:
```text
example.com.   3600  IN  TXT  "v=spf1 ip4:198.51.100.0/24 -all"
example.com.   3600  IN  CAA  0 issue "letsencrypt.org"
```
What does the **`CAA`** record enforce?
- A) Restricts which Certificate Authorities may issue TLS certificates for `example.com`
- B) Redirects web traffic over FTP
- C) Maps IPv4 addresses to hostnames
- D) Disables SPF email filtering

**Q41.** Which DNS record type handles **reverse lookups** mapping an IP address back to a hostname?
- A) `PTR`
- B) `MX`
- C) `SRV`
- D) `SOA`

**Q42.** Which Google Dork query limits search hits exclusively to PDF documents hosted under `example.org`?
- A) `site:example.org filetype:pdf`
- B) `domain:example.org ext:txt`
- C) `cache:example.org type:doc`
- D) `link:example.org inurl:pdf`

**Q43.** Inspect this traceroute snippet:
```text
1  192.0.2.1      1.2 ms
2  198.51.100.1   8.4 ms
3  203.0.113.10  19.1 ms
```
Which ICMP message do intermediate hops return when a probe's TTL reaches `0`?
- A) **ICMP Type 11** (`Time Exceeded`)
- B) ICMP Type 0 (`Echo Reply`)
- C) ICMP Type 8 (`Echo Request`)
- D) TCP `SYN-ACK`

**Q44.** Which WHOIS port and registry function map IP block ownership and Autonomous System Numbers (`ASNs`)?
- A) TCP **`43`** queried via Regional Internet Registries (`ARIN`, `RIPE NCC`, `APNIC`, `LACNIC`, `AFRINIC`)
- B) UDP `161` via local SNMP traps
- C) TCP `445` via Windows shares
- D) UDP `67` via DHCP relays

**Q45.** Why should public `robots.txt` files never list sensitive administrative URLs?
- A) Search crawlers may skip them, yet human reviewers and OSINT scanners read `robots.txt` immediately
- B) `robots.txt` encrypts admin passwords poorly
- C) `robots.txt` disables firewall ACLs
- D) Browsers refuse to open pages listed there

**Q46.** Review this SNMP audit finding:
```text
Host: 192.0.2.33  Port: 161/udp  Version: SNMPv2c  Community: "public"
sysDescr.0 = STRING: "Core-Switch-HQ v15.2"
```
What is the exact remediation?
- A) Upgrade to **SNMPv3 (`authPriv`)** with SHA authentication and AES encryption, and restrict management ACLs
- B) Rename `"public"` to `"public1"` on SNMPv1
- C) Open UDP `161` globally to the Internet
- D) Disable switch SSH management

**Q47.** Which protocol and port combination is exposed when an external host permits unauthenticated **DNS zone transfers (`AXFR`)**?
- A) **TCP `53`** — restrict `allow-transfer` strictly to authorized secondary IPs signed with TSIG
- B) UDP `123` — enable `monlist`
- C) TCP `25` — enable `VRFY`
- D) UDP `137` — enable NetBIOS broadcasts

**Q48.** Which SMB hardening suite defends Windows file-sharing endpoints (`TCP 445`) against anonymous enumeration and tampering?
- A) Disable SMBv1, restrict null/anonymous sessions, enforce **SMB signing**, and block `445` at perimeter
- B) Enable anonymous `IPC$` shares globally
- C) Forward TCP `445` through the public firewall
- D) Switch to NetBIOS over TCP `139` only

**Q49.** Which **NTP** query (`UDP 123`) leaks up to `600` recent client IPs and creates severe amplification DDoS risk?
- A) Legacy `monlist` (disable via `disable monitor`)
- B) Standard stratum clock sync reply
- C) `DNSSEC` key rotation
- D) `LDAP` global catalog search

**Q50.** Which **SMTP** commands allow user-account enumeration when left enabled on mail relays (`TCP 25`)?
- A) `VRFY` and `EXPN` (plus differential `RCPT TO` messages)
- B) `HELO` encryption headers
- C) `TRACE` and `OPTIONS`
- D) `SHOWMOUNT` and `RPCINFO`

**Q51.** Review this Linux NFS audit result:
```text
Export list for 198.51.100.45:
/srv/shared  *
```
What risk exists and how is it fixed?
- A) Wildcard `*` permits any reachable host to mount `/srv/shared` — restrict exports by trusted IP/subnet and enable **`root_squash`**
- B) Wildcard accelerates encryption safely
- C) NFS requires UDP `161` to enforce ACLs
- D) Nothing is exposed unless HTTPS runs too

---

## Section 3 — System Hacking Phases & Attack Techniques (`Q52`–`Q70` | 19 Questions)

**Q52.** Review this vulnerability scanner summary for an internal web host (`192.0.2.60`):
```text
Scan Type:   Unauthenticated (External)
Findings:    0 Critical, 1 Medium (Banner Exposed)
Follow-Up:   Credentialed (Authenticated) Local Package Audit
Result:      2 Critical, 5 High (Outdated OpenSSL & Kernel)
```
Why did the second scan uncover seven additional severe findings?
- A) Unauthenticated network scans cannot inspect exact installed local package versions, causing **False Negatives**
- B) Credentialed scans run faster because they skip TCP entirely
- C) External scans automatically patch outdated kernels
- D) Banner exposure is always more critical than outdated libraries

**Q53.** Which metric group inside **CVSS** captures intrinsic properties of a flaw that remain **unchanged across time and organizations**?
- A) **Base** metrics
- B) Temporal / Threat metrics
- C) Environmental metrics
- D) Supplemental billing tags

**Q54.** Which scoring combination gives the strongest **risk-based patch prioritization** instead of raw CVSS severity alone?
- A) `CVSS` + **`EPSS`** (exploit probability) + **`CISA KEV`** (actively exploited) + **Asset Criticality**
- B) Alphabetical CVE sorting
- C) Server rack color + hostname length
- D) Patching only Low-severity issues first

**Q55.** Which standard uniquely names a specific **category of software weakness** (such as SQL injection or cross-site scripting) rather than one vendor CVE?
- A) `CWE` (Common Weakness Enumeration)
- B) `CVE` (individual flaw ID)
- C) `DNS`
- D) `DHCP`

**Q56.** What is the key difference between a **Vulnerability Assessment (VA)** and a **Penetration Test (PT)**?
- A) VA broadly identifies and prioritizes flaws *without* exploiting them; PT actively validates exploitability and attack paths under written scope
- B) PT skips authorization contracts
- C) VA exploits production databases aggressively
- D) Both mean identical passive log backups

**Q57.** Which CVSS numeric range corresponds to **Critical** severity?
- A) `9.0 – 10.0`
- B) `0.1 – 3.9`
- C) `4.0 – 6.9`
- D) `7.0 – 8.9`

**Q58.** What is the **correct order** of the four classic CEH System Hacking phases?
- A) Gaining Access -> Escalating Privileges -> Maintaining Access -> Clearing Logs
- B) Clearing Logs -> Gaining Access -> Reporting -> Scanning
- C) Maintaining Access -> Gaining Access -> Reconnaissance -> Escalating Privileges
- D) Patching -> Escalating Privileges -> Gaining Access -> DNS Setup

**Q59.** A defender reviews login telemetry showing **one single common password** attempted across `1,200` distinct usernames over `20` minutes (staying below lockout thresholds). Which attack is this?
- A) **Password Spraying**
- B) Rainbow table lookup
- C) Credential stuffing
- D) Physical tailgating

**Q60.** Which attack replays **already-leaked `email:password` pairs** obtained from unrelated third-party data breaches?
- A) **Credential Stuffing**
- B) Password spraying
- C) ARP poisoning
- D) SYN flooding

**Q61.** Why do **unique per-user random cryptographic salts** neutralize precomputed rainbow tables?
- A) Identical passwords hash to completely different outputs, invalidating precomputed chains
- B) Salts compress hashes to 4 bytes
- C) Salts convert hashes into reversible Base64
- D) Salts remove the need for HTTPS

**Q62.** Which Active Directory service account type rotates long complex passwords automatically to eliminate offline **Kerberoasting** risk?
- A) **gMSA** (Group Managed Service Account)
- B) Shared domain account with password never expiring
- C) Disabled pre-authentication user account
- D) Local default guest account

**Q63.** Which trio of modern memory protections directly mitigates classic **stack-based buffer overflows**?
- A) **Stack Canaries**, **DEP/NX** (non-executable memory), and **ASLR** (randomized layout)
- B) Plaintext FTP, Telnet, and WEP
- C) Unsalted MD5, Base64, and ECB mode
- D) Open directory listing and disabled firewalls

**Q64.** A standard user discovers a misconfigured privilege check allowing them to become local **Administrator**. What escalation class is this?
- A) **Vertical** privilege escalation
- B) Horizontal privilege escalation
- C) Passive footprinting
- D) DNS caching

**Q65.** Why do blue teams immediately forward OS security logs off-host to **immutable WORM SIEM storage**?
- A) Prevents local tampering or log-clearing from erasing forensic evidence
- B) Increases endpoint RAM speed
- C) Removes the need for authentication
- D) Replaces software updates

**Q66.** What is the defining trait separating a **worm** from a **virus** and a **Trojan**?
- A) A worm **self-propagates autonomously** across networks without needing a host file or user click
- B) A Trojan self-replicates across LANs automatically
- C) A virus never requires any host file or execution
- D) All three mean identical browser extensions

**Q67.** An analyst examines a suspicious binary's hashes, PE headers, imports, strings, and **Shannon entropy (`7.92 / 8.0`)** *without executing it*. What method is this, and what does the high entropy suggest?
- A) **Static analysis** — entropy near `8.0` indicates likely **packing or encryption**
- B) Dynamic sandboxing — confirms harmless documentation
- C) Network sniffing — confirms ARP poisoning
- D) Fuzzing — confirms DNS misconfiguration

**Q68.** How does **metamorphic** malware differ from **polymorphic** malware?
- A) Metamorphic **rewrites its internal code structure** each generation; polymorphic keeps core code intact inside a newly encrypted wrapper/decryptor
- B) Polymorphic lives only on USB drives
- C) Metamorphic cannot run on Windows
- D) Both are harmless system utilities

**Q69.** Why is **fileless malware** harder for legacy signature-based antivirus scanners to catch?
- A) Executes primarily in memory abusing legitimate built-in OS tools (`LOLBins`), leaving minimal disk binary hashes
- B) Requires floppy disks to boot
- C) Only affects unpowered switches
- D) Uses plaintext HTTP `GET` headers exclusively

**Q70.** Which backup strategy protects best against modern double-extortion **ransomware**?
- A) **`3-2-1-1-0`** including at least one **immutable / offline air-gapped** copy verified with zero restore errors
- B) Copying nightly backups to an always-mounted writable `Z:` drive
- C) Keeping only one local disk copy
- D) Renaming the backup folder without changing permissions

---

## Section 4 — Web Application Hacking (`Q71`–`Q88` | 18 Questions)

**Q71.** Review this HTTP exchange from an authorized audit:
```http
GET /api/v2/invoices/1042 HTTP/1.1
Host: app.example.com
Authorization: Bearer <user_A_token>

Response: 200 OK  {"owner":"user_B","total":4800.00}
```
Which OWASP Top 10 / API Top 10 defect is confirmed?
- A) **Broken Access Control / IDOR (API BOLA)** — missing server-side ownership validation
- B) Missing CSS theme
- C) DNS TTL misconfiguration
- D) Wireless channel collision

**Q72.** Review this web server response header snippet:
```http
HTTP/1.1 200 OK
Server: Apache/2.4.49 (Ubuntu)
X-Powered-By: PHP/7.4
```
What hygiene risk exists?
- A) Verbose version banners assist passive fingerprinting; strip headers *and* patch supported software versions
- B) Responses must never include HTTP status codes
- C) TLS is automatically broken by `200 OK`
- D) Cookies cannot load with Apache

**Q73.** What does **HTTP `403 Forbidden`** mean compared to **HTTP `401 Unauthorized`**?
- A) `403` = identity authenticated yet **permission denied**; `401` = authentication **missing or invalid**
- B) `403` = page moved permanently
- C) `401` = server crashed internally
- D) Both mean identical success

**Q74.** A reverse proxy parses `Content-Length` while the backend server parses `Transfer-Encoding: chunked` on the same HTTP/1.1 connection. What vulnerability results, and what is the cleanest fix?
- A) **HTTP Request Smuggling (`CL.TE`)** — enforce end-to-end **HTTP/2** and reject ambiguous dual framing headers
- B) Slowloris — disable HTTPS
- C) Cache sizing — rename `robots.txt`
- D) MAC spoofing — enable Port Security

**Q75.** An Apache document root inadvertently contains `.git/` and `config.php.bak`. What is the immediate risk?
- A) Exposure of source history, repo metadata, and readable configuration secrets via direct HTTP download
- B) Automatic browser font substitution
- C) Stronger TLS cipher negotiation
- D) Improved error handling

**Q76.** Why should unused **WebDAV** methods (`PUT`, `DELETE`) and **`TRACE`** be disabled on hardened web servers?
- A) Reduces unauthorized file upload, tampering, and diagnostic reflection surface
- B) Speeds up DNS cache propagation
- C) Enables directory auto-indexing safely
- D) Replaces Web Application Firewalls

**Q77.** A user submits untrusted text into a public review comment that is persisted in the database and executes JavaScript inside *every* visitor's browser. Which XSS class is this?
- A) **Stored (Persistent) XSS**
- B) Reflected XSS
- C) Self-XSS
- D) SSRF

**Q78.** Which combination serves as the primary defense against Cross-Site Scripting (**XSS**)?
- A) **Context-aware output encoding** + strict **Content Security Policy (CSP)** + `HttpOnly` cookies
- B) Disabling HTTPS globally
- C) Switching database engines
- D) Removing `SameSite` attributes

**Q79.** A logged-in victim visits an unrelated website whose hidden form automatically submits a transfer request to the victim's bank, carrying session cookies automatically. Which flaw and defense apply?
- A) **CSRF** — unpredictable **anti-CSRF synchronizer token** + **`SameSite=Lax/Strict`** cookies
- B) SSRF — disable DNSSEC
- C) LFI — remove CSS files
- D) ARP spoofing — enable DHCP Snooping

**Q80.** Inspect this backend fetch preview request inside a cloud app (`198.51.100.40`):
```http
POST /api/fetch-preview HTTP/1.1
Content-Type: application/json

{"imageUrl": "http://169.254.169.254/latest/meta-data/iam/"}
```
What flaw is being tested, and which AWS feature directly neutralizes simple GET-based metadata reads?
- A) **SSRF (OWASP A10)** — enforce outbound allowlists + **IMDSv2** (`PUT` session token + hop limit)
- B) Clickjacking — `X-Frame-Options: DENY`
- C) XSS — Base64 encode images
- D) Brute force — lengthen Wi-Fi keys

**Q81.** Which HTTP header blocks unauthorized third-party pages from framing a banking portal inside a transparent overlay (**Clickjacking**)?
- A) `X-Frame-Options: DENY` (or CSP `frame-ancestors 'none'`)
- B) `X-Powered-By`
- C) `Server`
- D) `Content-Length`

**Q82.** Which HTTP response header instructs browsers **not** to MIME-sniff uploaded files into executable scripts?
- A) `X-Content-Type-Options: nosniff`
- B) `Cache-Control: public`
- C) `Access-Control-Allow-Origin: *`
- D) `Retry-After`

**Q83.** In **Burp Suite Intruder**, you load a list of `50` usernames and a separate list of `200` common passwords, expecting **`10,000`** total combinations. Which mode was selected?
- A) **Cluster Bomb**
- B) Sniper
- C) Battering Ram
- D) Pitchfork

**Q84.** Which security testing approach inspects **live running web endpoints externally** (black-box) rather than reading source files statically?
- A) **DAST** (Dynamic Application Security Testing)
- B) SAST (Static AST)
- C) Physical dumpster diving
- D) Offline BIOS inspection

**Q85.** During an authorized conceptual SQLi audit, **zero error text** and **identical page HTML** return, yet one conditional check consistently adds a `5-second` delay. Which class is indicated?
- A) **Time-based blind (inferential) SQLi**
- B) Error-based in-band SQLi
- C) UNION-based in-band SQLi
- D) Clickjacking

**Q86.** What is the **single #1 primary remediation** for SQL Injection across all relational database stacks?
- A) **Parameterized queries (prepared statements)** separating SQL grammar from bound data literals
- B) Stripping single quotes with client-side JavaScript
- C) Hiding error pages behind HTTP `200 OK`
- D) Changing the DB port from `3306` to `3307`

**Q87.** A developer needs user-selected **dynamic `ORDER BY` column sorting**. Since placeholders cannot bind SQL identifiers, which approach is safe?
- A) Validate requested column names strictly against an **immutable server-side allowlist**
- B) Concatenate raw query parameter text into `ORDER BY`
- C) Base64-encode the column string client-side
- D) Grant the web DB user `root`/`sa` privileges

**Q88.** Which defense directly breaks **out-of-band (OOB) DNS/HTTP SQLi callbacks** originating from a database host?
- A) Block unnecessary **outbound internet egress** from the database tier
- B) Disable TLS between web and DB servers
- C) Turn off database audit logging
- D) Allow anonymous public access

---

## Section 5 — Mobile Platform, IoT, and OT Hacking (`Q89`–`Q100` | 12 Questions)

**Q89.** Inspect this excerpt from an Android `AndroidManifest.xml`:
```xml
<provider
    android:name=".PatientRecordsProvider"
    android:authorities="com.clinic.records"
    android:exported="true" />
```
What security issue is present and how is it fixed?
- A) Unnecessary `android:exported="true"` exposes the provider to co-installed apps — set `false` or enforce signature-level permissions
- B) Missing dark-mode colors — update stylesheet
- C) Invalid TCP port — bind to port `443`
- D) Nothing matters inside `AndroidManifest.xml`

**Q90.** Which dedicated Apple chip isolates cryptographic keys and biometrics on modern iPhones?
- A) **Secure Enclave Processor (`SEP`)**
- B) Public DNS cache
- C) Plaintext SD card
- D) Ethernet trunk port

**Q91.** Why is storing a cloud secret key inside an Android APK's `strings.xml` (even Base64-encoded) unsafe?
- A) Client binaries can be decompiled easily (`JADX-GUI`/`MobSF`); privileged keys belong strictly on backend servers
- B) Android cannot read Base64
- C) TLS strips XML strings during updates
- D) App stores automatically encrypt everything in `strings.xml`

**Q92.** Which control protects employee-owned **BYOD** phones by wiping *only* corporate email and work containers during offboarding?
- A) **MAM** (Mobile Application Management) + **selective corporate wipe**
- B) Full factory erase of personal family photos
- C) Disabling device lock screens
- D) Sharing admin credentials

**Q93.** Which mobile attestation APIs verify that requests originate from genuine, untampered apps/devices?
- A) **Google Play Integrity API** & **Apple App Attest**
- B) Public WHOIS lookups
- C) Plaintext `SharedPreferences`
- D) Legacy WEP keys

**Q94.** Which hardware-backed Android mechanism replaces plaintext `SharedPreferences` for storing sensitive keys?
- A) **Android Keystore / StrongBox (`TEE`)**
- B) World-readable SD card files
- C) Unfiltered `logcat` output
- D) Static code comments

**Q95.** Which IoT messaging protocol defaults to **TCP `1883` unencrypted** and **TCP `8883` with TLS (`MQTTS`)**?
- A) **`MQTT`**
- B) `Modbus TCP`
- C) `BACnet`
- D) `DNP3`

**Q96.** Which tool unpacks embedded IoT firmware images to inspect bundled filesystems and outdated components during authorized audits?
- A) **`Binwalk`**
- B) `whois`
- C) `dig`
- D) `nbtstat`

**Q97.** Which embedded hardware debug interfaces (`TX/RX/GND` serial and chip-level stepping) should be disabled/fused in production devices?
- A) **`UART`** and **`JTAG` / `SWD`**
- B) `HTTPS` and `SSH`
- C) `TLS 1.3` and `HSTS`
- D) `DNSSEC` and `DMARC`

**Q98.** In the **Purdue Model**, what sits specifically at **Level 3.5** between Corporate IT (`Level 4`) and Site Operations (`Level 3`)?
- A) **Industrial DMZ (`IDMZ`)** — jump hosts, patch relay, historian mirror
- B) Physical motors and valves (`Level 0`)
- C) Public cloud blog servers (`Level 5`)
- D) Basic PLC logic (`Level 1`)

**Q99.** Which industrial protocol (`TCP 502`) carries **zero built-in authentication or encryption**, versus which modern protocol (`TCP 4840`) builds security in?
- A) **`Modbus TCP` (`502`)** vs. **`OPC UA` (`4840`)**
- B) `MQTT` vs. `Telnet`
- C) `FTP` vs. `SNMPv1`
- D) `BACnet` vs. `TFTP`

**Q100.** Why must OT engineers choose **passive network monitoring** and **unidirectional data diodes** instead of aggressive active port scans on live Level 1 PLCs?
- A) OT prioritizes **Availability & physical Safety (`AIC`)** first; legacy controllers can freeze under active probes, and diodes enforce one-way export physically
- B) PLCs run solely on cellular Bluetooth
- C) OT ignores uptime completely
- D) Data diodes allow full two-way internet browsing

---

## Section 6 — Information Security & Ethical Hacking Overview (`Q101`–`Q107` | 7 Questions)

**Q101.** A penetration tester holding a signed Statement of Work strictly for `203.0.113.10–203.0.113.40` spots an internal HR host at `198.51.100.5` via a forgotten route. What must the tester do **FIRST**?
- A) Stop touching `198.51.100.5` immediately and report the scope boundary to the sponsor in writing
- B) Run a quick SYN scan to see what ports are open
- C) Pull one directory listing as proof of high risk
- D) Publish the internal IP on a public forum

**Q102.** Which security property guarantees a signer **cannot falsely deny** authorizing a digitally signed contract later?
- A) **Non-repudiation**
- B) Availability
- C) Confidentiality
- D) Compression

**Q103.** Under the **AAA** model, checking *which rooms an authenticated employee's badge may enter* represents which pillar?
- A) **Authorization**
- B) Authentication
- C) Accounting
- D) Encryption

**Q104.** Which team model unites **Red Team** emulation and **Blue Team** monitoring in a live collaborative feedback loop to close detection gaps?
- A) **Purple Team**
- B) Black-Hat team
- C) Unscoped Gray-Hat tester
- D) Shadow IT team

**Q105.** Calculate the **Annualized Loss Expectancy (`ALE`)** for a server worth **`$100,000`** (`AV`), where a single incident causes **`25%`** damage (`EF`), occurring **`2`** times per year (`ARO`):
- A) **`$50,000`** (`SLE = $25,000`; `ALE = $25,000 × 2`)
- B) `$25,000`
- C) `$200,000`
- D) `$100,000`

**Q106.** Which **NIST Cybersecurity Framework (CSF) 2.0** function was elevated as an overarching top-level pillar overseeing strategy, roles, and risk appetite?
- A) **Govern**
- B) Forget
- C) Exploit
- D) Obfuscate

**Q107.** Which intelligence sharing standard pair represents the **structured format language** and **transport protocol** for Cyber Threat Intelligence (`CTI`)?
- A) **`STIX`** (format) and **`TAXII`** (transport)
- B) `FTP` and `Telnet`
- C) `WEP` and `TKIP`
- D) `ARP` and `ICMP`

---

## Section 7 — Cloud Computing (`Q108`–`Q113` | 6 Questions)

**Q108.** Review this AWS IAM policy excerpt attached to a public web-tier role:
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": "*",
    "Resource": "*"
  }]
}
```
What critical defect appears, and which cloud security category specializes in uncovering excessive entitlements?
- A) Wildcard full-admin privilege violating least privilege — detected and right-sized via **`CIEM`**
- B) Valid zero-trust baseline — keep unchanged
- C) Missing `HttpOnly` cookie flag — add HSTS
- D) Overlapping Wi-Fi channel — change to channel `11`

**Q109.** Review this Kubernetes Pod spec snippet:
```yaml
spec:
  containers:
    - name: web-worker
      image: nginx:1.24
      securityContext:
        privileged: true
      volumeMounts:
        - mountPath: /var/run/docker.sock
          name: dockersock
```
What severe risk does this manifest introduce?
- A) Trivial **container escape** to full host-node compromise — block via **OPA/Kyverno** + `restricted` Pod Security Standards
- B) Minor CSS font mismatch
- C) Slightly longer TLS handshake
- D) Automatic S3 encryption

**Q110.** Under the **Shared Responsibility Model**, who patches the **guest operating system** inside an **IaaS** virtual machine, versus inside a **SaaS** email suite?
- A) **Customer** patches the OS in IaaS; **Provider** patches the OS in SaaS (customer always owns data & IAM!)
- B) Provider patches guest OS in IaaS always
- C) Customer guards physical datacenter doors in both
- D) Neither patches operating systems

**Q111.** Which unified cloud security platform merges **`CSPM` + `CWPP` + `CIEM`** into one pane?
- A) **`CNAPP`** (Cloud-Native Application Protection Platform)
- B) `CDN`
- C) `DHCP`
- D) `NTP`

**Q112.** Why should GitHub Actions workflows replace long-lived static cloud IAM keys with **OpenID Connect (`OIDC`)** federation?
- A) Issues **short-lived, workflow-scoped tokens** with zero permanent static secrets sitting in repository settings
- B) Disables TLS certificates
- C) Exposes cloud storage buckets publicly
- D) Removes IAM audit logging

**Q113.** Why must Kubernetes **`etcd`** always be encrypted at rest and shielded from untrusted networks?
- A) `etcd` holds complete cluster state, config, and **Secrets**
- B) `etcd` assigns guest Wi-Fi SSIDs
- C) `etcd` hosts marketing images only
- D) `etcd` handles office printers

---

## Section 8 — Cryptography (`Q114`–`Q119` | 6 Questions)

**Q114.** Inspect this `openssl` diagnostic output from a production web endpoint:
```text
Protocol  : TLSv1.3
Cipher    : TLS_AES_256_GCM_SHA384
Verification: OK
OCSP Response Status: successful (stapled)
```
What security properties does this output confirm?
- A) Modern **TLS 1.3** with **AEAD (`AES-256-GCM`)**, mandatory forward secrecy, valid cert chain, and private **OCSP Stapling**
- B) Weak legacy SSLv3 with insecure ECB mode
- C) Unencrypted plaintext HTTP fallback
- D) Broken `MD5` certificate signature

**Q115.** Alice sends Bob a private contract requiring **both** confidentiality (only Bob reads it) and authenticity/integrity (proving Alice signed it). Which keys does Alice use?
- A) Encrypt with **Bob's public key** (or a random symmetric key wrapped with it); **sign the hash with Alice's private key**
- B) Encrypt with Alice's private key; sign with Bob's public key
- C) Encode with Base64; hash with MD5
- D) Encrypt with SHA-256; sign with AES-ECB

**Q116.** Why is **`AES-ECB`** flagged as insecure whenever encrypting structured files or repeated records?
- A) Identical plaintext blocks encrypt to **identical ciphertext blocks**, leaking recognizable patterns
- B) ECB uses 2048-bit asymmetric keys
- C) ECB cannot run on 64-bit servers
- D) ECB deletes original files automatically

**Q117.** Which algorithm family best protects **stored user passwords** against GPU cracking and rainbow tables?
- A) **`Argon2id`** (or `bcrypt`/`scrypt`) with a **unique per-user random salt**
- B) Unsalted `MD5`
- C) Unsalted `SHA-1`
- D) Fast `Base64` encoding

**Q118.** Review this IPsec site-to-site VPN configuration snippet:
```text
crypto map BRANCH-VPN 10 ipsec-isakmp
  transform-set AUTH-ONLY   ! uses ah-sha256-hmac (NO esp!)
  match address LAN-TO-BRANCH
```
What critical flaw exists in this VPN tunnel?
- A) **`AH` provides integrity/authentication ONLY — zero encryption!** Switch to **`ESP` (`AES-256-GCM`)** in Tunnel mode
- B) `AH` double-encrypts traffic too slowly
- C) Site-to-site VPNs never require encryption
- D) `SHA-256` disables TCP ports

**Q119.** Which **NIST Post-Quantum Cryptography (`PQC`)** standards protect key exchange and digital signatures against future quantum computers running **Shor's algorithm**?
- A) **`ML-KEM` (Kyber)** and **`ML-DSA` (Dilithium)** (while **`AES-256`** mitigates Grover's algorithm!)
- B) Legacy `DES` and `RC4`
- C) `MD5` and `SHA-1`
- D) `WEP` and `TKIP`

---

## Section 9 — Wireless Network Hacking (`Q120`–`Q125` | 6 Questions)

**Q120.** Review this wireless site-survey alert log:
```text
SSID: Corp-WiFi   BSSID: 00:11:22:33:44:55  Ch: 6   Security: WPA3-Enterprise  RSSI: -68 dBm
SSID: Corp-WiFi   BSSID: DE:AD:BE:EF:AA:01  Ch: 11  Security: Open (No Auth)   RSSI: -34 dBm
ALERT: Deauthentication frame burst detected targeting Corp-WiFi clients
```
What threat is active, and which two controls neutralize it?
- A) **Evil Twin + Deauth attack** — enforce mandatory **`802.11w` PMF** and monitor via **WIDS/WIPS**
- B) Normal DNS zone transfer — add a PTR record
- C) DHCP starvation — enable Telnet
- D) SQL injection — add prepared statements

**Q121.** Which **WPA3-Personal** handshake stops passive capture followed by offline dictionary cracking and provides forward secrecy?
- A) **SAE (Simultaneous Authentication of Equals / Dragonfly)**
- B) WEP Shared Key (`24-bit IV`)
- C) Deprecated TKIP
- D) Unencrypted captive portal

**Q122.** Why must **WPA2/3-Enterprise (`802.1X` / RADIUS / `EAP-TLS`)** replace shared passphrases for corporate staff?
- A) Unique per-user/device certificates enable instant revocation after staff turnover and eliminate shared-secret risk
- B) Shared passphrases automatically use quantum encryption
- C) `EAP-TLS` removes the need for access points
- D) Shared PSKs cannot run on `5 GHz`

**Q123.** Which three **`2.4 GHz` Wi-Fi channels** do not overlap and prevent co-channel interference?
- A) **`1`, `6`, and `11`**
- B) `1`, `2`, and `3`
- C) `4`, `8`, and `12`
- D) `2`, `5`, and `9`

**Q124.** Which open-hotspot standard encrypts public coffee-shop Wi-Fi traffic automatically without requiring users to type a passphrase?
- A) **`OWE` (Opportunistic Wireless Encryption)**
- B) Legacy `WEP`
- C) Hidden SSID broadcasting
- D) Disabled wireless radios

**Q125.** Match the three Bluetooth attacks from **lowest** to **highest** severity:
- A) **Bluejacking** (unsolicited spam) -> **Bluesnarfing** (data theft) -> **Bluebugging** (remote device control)
- B) Bluebugging -> Bluejacking -> Bluesnarfing
- C) Bluesnarfing -> Bluebugging -> Bluejacking
- D) All three are harmless message pushes

---

## End-of-Exam Conceptual Review (All 9 Domains)

> Use these concise mechanism summaries to audit your reasoning across every artifact-reading section after finishing all `125` questions.

- **Section 1 — Network & Perimeter Hacking (`Q1`–`Q30`):** Layer 2 switches stay resilient only when **Port Security**, **DHCP Snooping**, and **DAI** (which depends on the Snooping table) operate together. Email trust relies on bottom-to-top `Received:` traces paired with SPF/DKIM/DMARC alignment, voice/AI lures require out-of-band verification plus FIDO2 MFA, availability floods divide across volumetric/protocol/L7 defenses (BCP 38, SYN Cookies, RTBH, proxy buffering), session defenses pair `HttpOnly`/`Secure`/`SameSite`/rotation with server revocation and DPoP/CAE, and perimeter sensors rely on inline IPS placement, DMZ segmentation, fragmentation normalization, and false-negative awareness.
- **Section 2 — Reconnaissance Techniques (`Q31`–`Q51`):** Passive sources (`crt.sh`, WHOIS, DNS records, `CAA`/`PTR`) leave zero target-side packets, while active scanning interprets TCP flag replies under RFC 793 (remembering Windows replies `RST` to FIN/NULL/XMAS, `-sA` maps firewalls, and `-sI` introduces `closed|filtered`). Enumeration targets legacy/plaintext exposures—requiring SNMPv3 `authPriv`, disabled SMBv1/null sessions/NTP `monlist`/SMTP `VRFY`, restricted `AXFR` with TSIG, and IP-scoped NFS with `root_squash`.
- **Section 3 — System Hacking Phases & Attack Techniques (`Q52`–`Q70`):** Authenticated scans cut false negatives, risk triage blends `CVSS` + `EPSS` + `CISA KEV`, and buffer overflows are countered by canaries, DEP/NX, and ASLR. Credential hygiene combines spraying/stuffing detection, random salts defeating rainbow tables, gMSAs against Kerberoasting, and immutable off-host logging; malware defense contrasts worms/viruses/Trojans/fileless LOLBins, static entropy inspection, and `3-2-1-1-0` immutable backups.
- **Section 4 — Web Application Hacking (`Q71`–`Q88`):** Server hardening removes verbose banners, `.git/`/`.bak` leaks, WebDAV/`TRACE`, and framing ambiguity (`CL.TE` → end-to-end HTTP/2), while distinguishing `401` (unauthenticated) from `403` (forbidden). Application fixes enforce per-object authorization (IDOR/BOLA), output encoding + CSP (`XSS`), synchronizer tokens + `SameSite` (`CSRF`), allowlists + IMDSv2 (`SSRF`), framing/MIME headers, Cluster Bomb awareness, and structural query separation via **prepared statements** (plus allowlists for `ORDER BY` and DB egress blocks).
- **Section 5 — Mobile, IoT & OT Hacking (`Q89`–`Q100`):** Mobile trust relies on non-exported components, hardware-backed Keystore/SEP, backend-only secrets, attestation APIs, and BYOD MAM/selective wipe. Cyber-physical OT prioritizes **Availability & Safety** (`AIC`), enforcing **Purdue Level 3.5 IDMZ**, unidirectional **data diodes**, passive monitoring over active PLC scans, locked debug pins (`UART`/`JTAG`/`SWD`), signed firmware, `MQTTS 8883`, and authenticated `OPC UA 4840` over unauthenticated `Modbus 502`.
- **Section 6 — InfoSec & Ethical Hacking Overview (`Q101`–`Q107`):** Authorization boundaries strictly require stopping and notifying sponsors in writing on out-of-scope discoveries, supported by non-repudiation, AAA separation, Purple Team collaboration, `SLE`/`ALE` risk math, **NIST CSF 2.0 Govern**, and `STIX`/`TAXII` intelligence sharing.
- **Section 7 — Cloud Computing (`Q108`–`Q113`):** Shared responsibility keeps data and IAM (plus IaaS OS patching) with customers; `CIEM` trims wildcard IAM policies, `OPA`/`Kyverno` block privileged/Docker-socket pods, `CNAPP` unifies posture/runtime/entitlements, `OIDC` removes static CI/CD keys, and encrypted isolated `etcd` safeguards cluster secrets.
- **Section 8 — Cryptography (`Q114`–`Q119`):** Modern transport combines TLS 1.3, `AES-256-GCM`, PFS, and OCSP Stapling; confidentiality encrypts with the recipient's public key while signatures sign with the sender's private key. Avoid `ECB`, `MD5`, `SHA-1`, and auth-only IPsec `AH` (use `ESP`), store passwords with salted `Argon2id`, and plan PQC agility (`ML-KEM`/`ML-DSA` + `AES-256`).
- **Section 9 — Wireless Network Hacking (`Q120`–`Q125`):** Enterprise defense pairs `WPA3-Enterprise` (`802.1X`/`EAP-TLS`), `WPA3-Personal` (`SAE`), mandatory `802.11w` PMF, and `WIDS`/`WIPS` against Evil Twins and deauth bursts, alongside `1/6/11` channel planning, `OWE` for open hotspots, and escalating Bluetooth impact awareness (Bluejacking < Bluesnarfing < Bluebugging).

---

<div align="center">

**[🏠 CEH v13 Hub](./README.md) • [📘 Complete Master Lesson](./CEHv13_COMPLETE_MASTER_LESSON.md) • [🎯 Exam Pattern & 50 MCQs](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [🗺️ Cyber-Blog Root](../README.md)**

*Original Educational Content Only — Never test systems without prior written authorization.*

</div>
