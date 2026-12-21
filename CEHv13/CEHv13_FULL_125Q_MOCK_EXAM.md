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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Dynamic ARP Inspection validates Layer 2 bindings against the trusted database built by DHCP Snooping.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Failing SPF and DMARC alignment on an unauthorized relay signals probable sender spoofing.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Cleartext FTP exposes credentials on the wire; replace it with encrypted SFTP or FTPS.

</details>

**Q4.** A switch port `Fa0/9` suddenly records `4,500` distinct source MAC addresses in `8` seconds and begins flooding unicast traffic to every port. Which feature stops this?
- A) `switchport port-security` limiting allowed MACs per port
- B) Disabling TLS 1.3
- C) Increasing DHCP lease time
- D) Enabling Telnet

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Port Security caps learned MAC addresses per port to prevent CAM overflow and fail-open flooding.

</details>

**Q5.** Users on VLAN `20` lose connectivity after thousands of randomized DHCP Discover messages deplete the address pool, followed by a workstation advertising itself as default gateway. Which control prevents the rogue server?
- A) DHCP Snooping marking only real server uplinks as trusted
- B) Changing HTTP ports to `8080`
- C) Disabling DNSSEC
- D) Enabling ICMP redirects

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** DHCP Snooping trusts only real DHCP uplinks, blocking rogue server offers on user ports.

</details>

**Q6.** Which Wireshark display filter isolates suspected duplicate IP-to-MAC ARP conflicts cleanly?
- A) `arp.duplicate-address-detected`
- B) `http.request.method == "POST"`
- C) `udp.port == 123`
- D) `tcp.flags.fin == 1`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Duplicate ARP display filters isolate conflicting IP-to-MAC claims on local segments quickly.

</details>

**Q7.** A network administrator needs **lossless passive capture** on a saturated `10 Gbps` core trunk link without adding switch CPU load. Which hardware option fits best?
- A) Passive fiber Test Access Point (`TAP`)
- B) Software sniffer on a shared hub
- C) Oversubscribed SPAN mirror port
- D) Enabling SNMPv1 polling

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Passive optical or copper TAPs copy full line-rate frames without taxing switch CPU resources.

</details>

**Q8.** A finance clerk receives a phone call with spoofed caller ID mimicking the CEO, demanding an immediate wire transfer using a voice that sounds authentic. What defense stops this Artificial Intelligence (AI)-enabled attack?
- A) Checking the caller ID display name
- B) Out-of-band callback to a pre-approved directory number plus dual-person finance approval
- C) Changing corporate Wi-Fi channels
- D) Reviewing email font styling

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Out-of-band callbacks via trusted directories plus dual approval counter AI voice/video clones.

</details>

**Q9.** An authorized employee politely holds a restricted server-room door open for an unbadged courier carrying heavy boxes. How does CEH classify this?
- A) Tailgating (without consent)
- B) Piggybacking (unwitting employee consent)
- C) Watering hole
- D) Dumpster diving

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Unwitting employee assistance holding open restricted doors defines piggybacking.

</details>

**Q10.** An email embeds a QR code pointing to a credential-harvesting site so text-only URL scanners miss the link. What social engineering label fits?
- A) Quishing (QR phishing)
- B) Baiting
- C) Pretexting
- D) Diversion theft

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** QR codes shift malicious URLs out of desktop email scanners onto mobile cameras (quishing).

</details>

**Q11.** Attackers clone a real past vendor email thread, swap the attachment, and resend it to the accounting team. Which technique is this?
- A) Clone phishing
- B) Honey trap
- C) Vishing
- D) Shoulder surfing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Clone phishing duplicates legitimate past threads while replacing links or attachments.

</details>

**Q12.** Which DNS record allows receiving mail servers to instruct senders on enforcing quarantine/reject policy when SPF and DKIM fail alignment?
- A) `DMARC`
- B) `PTR`
- C) `CNAME`
- D) `AAAA`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** DMARC publishes alignment policy (`none`, `quarantine`, `reject`) and reporting instructions in DNS.

</details>

**Q13.** Which phishing-resistant Multi-Factor Authentication (MFA) standard binds authentication cryptographically to the legitimate site origin?
- A) `FIDO2 / WebAuthn`
- B) SMS one-time codes
- C) Static security questions
- D) Reused four-digit PINs

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Origin-bound FIDO2/WebAuthn hardware keys resist phishing proxies and credential replay.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** UDP DNS/NTP/Memcached spikes indicate reflected amplification mitigated upstream by BCP 38/uRPF.

</details>

**Q15.** A web server log shows `800` simultaneous connections slowly transmitting incomplete HTTP header lines every `12` seconds using minimal bandwidth until worker slots hit `100%`. Which attack is this?
- A) Slowloris (Layer 7 exhaustion)
- B) Smurf attack
- C) Fraggle attack
- D) Ping of Death

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Slow incomplete HTTP headers exhaust worker slots at tiny bandwidth (Slowloris).

</details>

**Q16.** A Linux edge firewall displays `60,000` half-open entries in `SYN-RECEIVED` state with unreachable spoofed source IPs. Which OS-level setting relieves queue exhaustion immediately?
- A) TCP **SYN Cookies**
- B) Disabling firewall rules
- C) Enabling Telnet access
- D) Removing reverse DNS

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Stateless SYN Cookies protect half-open backlog queues without early memory allocation.

</details>

**Q17.** Which packet-level attack sends spoofed **UDP** broadcast traffic to provoke massive replies toward a victim?
- A) Fraggle attack
- B) Smurf attack
- C) Land attack
- D) Teardrop attack

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Fraggle uses spoofed UDP broadcast traffic rather than ICMP echo (Smurf).

</details>

**Q18.** Which attack sets **source IP equal to destination IP** and **source port equal to destination port** inside a forged SYN packet?
- A) Land attack
- B) Slowloris
- C) ARP poisoning
- D) DHCP starvation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Land crafts matching source and destination IP/port fields to loop legacy stacks.

</details>

**Q19.** During an imminent volumetric flood threatening all corporate transit links, which last-resort ISP routing action drops traffic aimed at the single targeted IP upstream?
- A) Border Gateway Protocol (BGP) Remotely Triggered Black Hole (`RTBH`)
- B) Changing local desktop DNS
- C) Disabling HTTPS certificates
- D) Enabling `monlist` on NTP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** BGP RTBH drops traffic aimed at one victim IP upstream to protect shared transit links.

</details>

**Q20.** Which botnet Command and Control (C2) architecture eliminates a single central takedown server by relaying instructions across infected peers?
- A) Peer-to-Peer (`P2P`) C2
- B) Single IRC channel
- C) Single static web page
- D) Local flat hosts file

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Peer-to-peer botnet C2 removes single central servers to hinder takedown efforts.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** `HttpOnly` hides session cookies from client-side JavaScript (`document.cookie`) access.

</details>

**Q22.** A security tester visits a login page, notes pre-login cookie `sid=TEST123`, signs in, and observes the server still keeps `sid=TEST123` active post-login. What vulnerability and fix apply?
- A) Session Fixation — rotate to a fresh CSPRNG session identifier immediately upon authentication
- B) Clickjacking — add `X-Frame-Options`
- C) Buffer overflow — enable ASLR
- D) Weak Wi-Fi — migrate to WPA3

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Session fixation is resolved by issuing a fresh CSPRNG identifier right after authentication.

</details>

**Q23.** An infostealer exfiltrates an employee's signed-in browser cookies (`203.0.113.15`), bypassing both password and MFA. Which immediate containment step ends misuse?
- A) Revoke server-side sessions and refresh tokens immediately (and evaluate DPoP/CAE)
- B) Rename the user's Wi-Fi network
- C) Clear only local image cache on the laptop
- D) Disable IdP sign-in audit logs

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Immediate server-side session and refresh-token revocation closes stolen bearer-cookie misuse.

</details>

**Q24.** Which JWT defect allows an untrusted client to alter role claims without knowing a valid private signing key?
- A) Parser accepting unsigned `alg: none` tokens or weak guessable HMAC secrets
- B) Short `exp` lifetime values
- C) Validated asymmetric RS256 public keys
- D) Strict `iss`/`aud` verification

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Unsigned `alg: none` acceptance or weak HMAC secrets let forged JWT claims pass validation.

</details>

**Q25.** Malware residing *inside* the browser modifies a bank transfer amount right after TLS decryption completes. Which attack type is this?
- A) Man-in-the-Browser (`MitB`)
- B) Session sidejacking on open Wi-Fi
- C) ICMP Smurf flood
- D) MAC address spoofing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Man-in-the-Browser tampers inside the endpoint browser after TLS decryption completes.

</details>

**Q26.** Which network control sits **inline** and **actively drops** packets violating detection rules rather than merely alerting passively?
- A) Intrusion Prevention System (`IPS`)
- B) Passive mirror-port NIDS
- C) Offline log archive
- D) Read-only DNS resolver

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Inline IPS placement enables real-time dropping, whereas passive NIDS only alerts.

</details>

**Q27.** Review this firewall deployment:
```text
[Internet] -> [Outer Firewall] -> [DMZ: Web, Mail] -> [Inner Firewall] -> [Internal LAN]
```
Which classic perimeter topology is depicted?
- A) Screened Subnet (DMZ)
- B) Dual-homed hub
- C) Flat unmanaged bridge
- D) Single public workstation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Two screening layers buffering public services define a Screened Subnet (DMZ) topology.

</details>

**Q28.** An IPS produces *zero alerts* while real unauthorized data transfer occurs across an uninspected encrypted tunnel. How is this classified?
- A) False Negative (`FN`) — missed real attack
- B) False Positive (`FP`) — noisy benign alert
- C) True Positive (`TP`) — accurate catch
- D) True Negative (`TN`) — clean baseline

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** A silent missed intrusion is a False Negative—leaving real threats undetected.

</details>

**Q29.** How do blue teams defend reliably against fragmentation-based IDS evasion?
- A) Stateful packet reassembly and protocol normalization before detection inspection
- B) Turning off firewall logging during peak hours
- C) Permitting arbitrary outbound IPv6 traffic
- D) Ignoring fragmented frames unconditionally

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Stateful reassembly and protocol normalization align sensor inspection with destination parsing.

</details>

**Q30.** Why is an isolated **low-interaction honeypot** safer than a high-interaction real-OS decoy on an enterprise VLAN?
- A) Emulates limited service banners only, lowering escape and pivot risk
- B) Hosts real corporate payroll databases
- C) Replaces software patching entirely
- D) Disables all outbound firewall rules

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Low-interaction decoys emulate minimal services safely with reduced escape risk.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 031</b></summary>

**Concept Review:** `filtered` indicates silent probe drops or blocks leaving port state undetermined.

</details>

**Q32.** An analyst runs `nmap -sF 198.51.100.12` against a Linux server compliant with RFC 793. Port `22` gives **no response**, and port `23` returns **`RST`**. How does Nmap classify them?
- A) `22` `open|filtered`, `23` `closed`
- B) `22` `closed`, `23` `open`
- C) Both `open`
- D) `22` `unfiltered`, `23` `filtered`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 032</b></summary>

**Concept Review:** Under RFC 793, FIN probes yield no reply (`open|filtered`) on open ports and `RST` on closed ports.

</details>

**Q33.** Why does an RFC 793 `FIN`/`NULL`/`XMAS` scan fail to distinguish open from closed ports on default **Microsoft Windows** hosts?
- A) Windows replies with **`RST` to both open and closed ports**, causing all reachable ports to look `closed`
- B) Windows blocks all TCP traffic natively
- C) Windows only runs UDP services
- D) Windows replies with ICMP Echo Reply to FIN packets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 033</b></summary>

**Concept Review:** Default Windows stacks reply `RST` to unexpected FIN/NULL/XMAS flags regardless of state.

</details>

**Q34.** Which Nmap scan flag maps **firewall rulesets** (`filtered` vs. `unfiltered`) rather than determining `open` vs. `closed` ports?
- A) `-sA` (TCP ACK scan)
- B) `-sT` (TCP Connect scan)
- C) `-sU` (UDP scan)
- D) `-sn` (Ping sweep only)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 034</b></summary>

**Concept Review:** TCP ACK scans test firewall statefulness (`filtered` vs. `unfiltered`), not listening services.

</details>

**Q35.** Which Nmap port state is **unique to the Idle/Zombie scan (`-sI`)**?
- A) `closed|filtered`
- B) `open`
- C) `closed`
- D) `unfiltered`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 035</b></summary>

**Concept Review:** The `closed|filtered` state is unique to Idle/Zombie scanning (`-sI`).

</details>

**Q36.** Examine this ping diagnostic line:
```text
64 bytes from 203.0.113.20: icmp_seq=1 ttl=57 time=14.2 ms
```
Assuming a normal path of `< 15` router hops, which OS family is `203.0.113.20` *most likely* running?
- A) Linux / Unix / macOS (default initial TTL **`64`**)
- B) Microsoft Windows (default initial TTL `128`)
- C) Cisco IOS (default initial TTL `255`)
- D) Solaris SPARC (default initial TTL `254`)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 036</b></summary>

**Concept Review:** An observed TTL of `57` sits just under Linux/Unix's default initial TTL of `64`.

</details>

**Q37.** Which Nmap timing template balances fast scanning on reliable internal lab links without the severe packet-drop risk of `-T5`?
- A) `-T4` (Aggressive)
- B) `-T0` (Paranoid)
- C) `-T1` (Sneaky)
- D) `-T2` (Polite)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 037</b></summary>

**Concept Review:** `-T4` accelerates reliable LAN scans without the packet-loss risk of `-T5`.

</details>

**Q38.** Why does `nmap -sT` leave noisier traces in application logs than `-sS`?
- A) `-sT` completes the **full 3-way TCP handshake**, establishing a real connection before closing
- B) `-sT` encrypts all packets using TLS 1.3
- C) `-sT` sends zero packets to the target
- D) `-sT` operates strictly over Layer 2 ARP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 038</b></summary>

**Concept Review:** TCP Connect (`-sT`) completes full three-way handshakes, creating clearer logs.

</details>

**Q39.** Which passive reconnaissance source reveals subdomains issued TLS certificates **without sending a single packet to target servers**?
- A) Certificate Transparency logs (`crt.sh`)
- B) Direct Nmap `-sV` scan
- C) Active SMB share probing
- D) SMTP `VRFY` interrogation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 039</b></summary>

**Concept Review:** Certificate Transparency logs discover issued subdomains passively without hitting targets.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 040</b></summary>

**Concept Review:** DNS `CAA` records restrict which Certificate Authorities may issue TLS certificates.

</details>

**Q41.** Which DNS record type handles **reverse lookups** mapping an IP address back to a hostname?
- A) `PTR`
- B) `MX`
- C) `SRV`
- D) `SOA`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 041</b></summary>

**Concept Review:** `PTR` records perform reverse lookups mapping IP addresses back to hostnames.

</details>

**Q42.** Which Google Dork query limits search hits exclusively to PDF documents hosted under `example.org`?
- A) `site:example.org filetype:pdf`
- B) `domain:example.org ext:txt`
- C) `cache:example.org type:doc`
- D) `link:example.org inurl:pdf`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 042</b></summary>

**Concept Review:** `site:` and `filetype:` narrow search-engine discovery cleanly to domain-scoped PDFs.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 043</b></summary>

**Concept Review:** Routers decrementing TTL to zero emit ICMP Type 11 (`Time Exceeded`) replies.

</details>

**Q44.** Which WHOIS port and registry function map IP block ownership and Autonomous System Numbers (`ASNs`)?
- A) TCP **`43`** queried via Regional Internet Registries (`ARIN`, `RIPE NCC`, `APNIC`, `LACNIC`, `AFRINIC`)
- B) UDP `161` via local SNMP traps
- C) TCP `445` via Windows shares
- D) UDP `67` via DHCP relays

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 044</b></summary>

**Concept Review:** WHOIS queries (`TCP 43`) consult Regional Internet Registries for IP blocks and ASNs.

</details>

**Q45.** Why should public `robots.txt` files never list sensitive administrative URLs?
- A) Search crawlers may skip them, yet human reviewers and OSINT scanners read `robots.txt` immediately
- B) `robots.txt` encrypts admin passwords poorly
- C) `robots.txt` disables firewall ACLs
- D) Browsers refuse to open pages listed there

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 045</b></summary>

**Concept Review:** `robots.txt` is publicly readable and discloses paths rather than enforcing access control.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 046</b></summary>

**Concept Review:** Legacy SNMPv1/v2c community strings lack security; upgrade to SNMPv3 `authPriv` with ACLs.

</details>

**Q47.** Which protocol and port combination is exposed when an external host permits unauthenticated **DNS zone transfers (`AXFR`)**?
- A) **TCP `53`** — restrict `allow-transfer` strictly to authorized secondary IPs signed with TSIG
- B) UDP `123` — enable `monlist`
- C) TCP `25` — enable `VRFY`
- D) UDP `137` — enable NetBIOS broadcasts

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 047</b></summary>

**Concept Review:** DNS zone transfers (`AXFR`) run over `TCP 53`; restrict secondaries and enforce TSIG.

</details>

**Q48.** Which SMB hardening suite defends Windows file-sharing endpoints (`TCP 445`) against anonymous enumeration and tampering?
- A) Disable SMBv1, restrict null/anonymous sessions, enforce **SMB signing**, and block `445` at perimeter
- B) Enable anonymous `IPC$` shares globally
- C) Forward TCP `445` through the public firewall
- D) Switch to NetBIOS over TCP `139` only

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 048</b></summary>

**Concept Review:** Disabling SMBv1, null sessions, and perimeter `445` plus enforcing signing hardens SMB.

</details>

**Q49.** Which **NTP** query (`UDP 123`) leaks up to `600` recent client IPs and creates severe amplification DDoS risk?
- A) Legacy `monlist` (disable via `disable monitor`)
- B) Standard stratum clock sync reply
- C) `DNSSEC` key rotation
- D) `LDAP` global catalog search

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 049</b></summary>

**Concept Review:** Legacy NTP `monlist` leaks client lists and creates high amplification risk.

</details>

**Q50.** Which **SMTP** commands allow user-account enumeration when left enabled on mail relays (`TCP 25`)?
- A) `VRFY` and `EXPN` (plus differential `RCPT TO` messages)
- B) `HELO` encryption headers
- C) `TRACE` and `OPTIONS`
- D) `SHOWMOUNT` and `RPCINFO`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 050</b></summary>

**Concept Review:** SMTP `VRFY`, `EXPN`, and verbose `RCPT TO` responses enable user enumeration.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 051</b></summary>

**Concept Review:** Wildcard NFS exports grant broad mount access; scope by IP and enforce `root_squash`.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 052</b></summary>

**Concept Review:** Credentialed scans inspect local package levels directly, cutting unauthenticated false negatives.

</details>

**Q53.** Which metric group inside **CVSS** captures intrinsic properties of a flaw that remain **unchanged across time and organizations**?
- A) **Base** metrics
- B) Temporal / Threat metrics
- C) Environmental metrics
- D) Supplemental billing tags

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 053</b></summary>

**Concept Review:** CVSS Base metrics stay constant across time and organizational context.

</details>

**Q54.** Which scoring combination gives the strongest **risk-based patch prioritization** instead of raw CVSS severity alone?
- A) `CVSS` + **`EPSS`** (exploit probability) + **`CISA KEV`** (actively exploited) + **Asset Criticality**
- B) Alphabetical CVE sorting
- C) Server rack color + hostname length
- D) Patching only Low-severity issues first

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 054</b></summary>

**Concept Review:** Combining CVSS, EPSS probability, CISA KEV status, and asset criticality prioritizes real risk.

</details>

**Q55.** Which standard uniquely names a specific **category of software weakness** (such as SQL injection or cross-site scripting) rather than one vendor CVE?
- A) `CWE` (Common Weakness Enumeration)
- B) `CVE` (individual flaw ID)
- C) `DNS`
- D) `DHCP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 055</b></summary>

**Concept Review:** CWE classifies underlying weakness families; CVE numbers individual product flaws.

</details>

**Q56.** What is the key difference between a **Vulnerability Assessment (VA)** and a **Penetration Test (PT)**?
- A) VA broadly identifies and prioritizes flaws *without* exploiting them; PT actively validates exploitability and attack paths under written scope
- B) PT skips authorization contracts
- C) VA exploits production databases aggressively
- D) Both mean identical passive log backups

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 056</b></summary>

**Concept Review:** VA ranks broad weaknesses without exploiting them; PT validates exploit paths under scope.

</details>

**Q57.** Which CVSS numeric range corresponds to **Critical** severity?
- A) `9.0 – 10.0`
- B) `0.1 – 3.9`
- C) `4.0 – 6.9`
- D) `7.0 – 8.9`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 057</b></summary>

**Concept Review:** CVSS Critical severity spans `9.0` through `10.0`.

</details>

**Q58.** What is the **correct order** of the four classic CEH System Hacking phases?
- A) Gaining Access -> Escalating Privileges -> Maintaining Access -> Clearing Logs
- B) Clearing Logs -> Gaining Access -> Reporting -> Scanning
- C) Maintaining Access -> Gaining Access -> Reconnaissance -> Escalating Privileges
- D) Patching -> Escalating Privileges -> Gaining Access -> DNS Setup

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 058</b></summary>

**Concept Review:** System hacking progresses from Gaining Access through Privilege Escalation, Persistence, and Log Clearing.

</details>

**Q59.** A defender reviews login telemetry showing **one single common password** attempted across `1,200` distinct usernames over `20` minutes (staying below lockout thresholds). Which attack is this?
- A) **Password Spraying**
- B) Rainbow table lookup
- C) Credential stuffing
- D) Physical tailgating

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 059</b></summary>

**Concept Review:** Trying one common password across many accounts under lockout limits is password spraying.

</details>

**Q60.** Which attack replays **already-leaked `email:password` pairs** obtained from unrelated third-party data breaches?
- A) **Credential Stuffing**
- B) Password spraying
- C) ARP poisoning
- D) SYN flooding

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 060</b></summary>

**Concept Review:** Replaying breached credential pairs from unrelated leaks defines credential stuffing.

</details>

**Q61.** Why do **unique per-user random cryptographic salts** neutralize precomputed rainbow tables?
- A) Identical passwords hash to completely different outputs, invalidating precomputed chains
- B) Salts compress hashes to 4 bytes
- C) Salts convert hashes into reversible Base64
- D) Salts remove the need for HTTPS

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 061</b></summary>

**Concept Review:** Per-user random salts force unique hashes per account, defeating precomputed rainbow tables.

</details>

**Q62.** Which Active Directory service account type rotates long complex passwords automatically to eliminate offline **Kerberoasting** risk?
- A) **gMSA** (Group Managed Service Account)
- B) Shared domain account with password never expiring
- C) Disabled pre-authentication user account
- D) Local default guest account

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 062</b></summary>

**Concept Review:** gMSAs rotate long complex passwords automatically to mitigate offline Kerberoasting.

</details>

**Q63.** Which trio of modern memory protections directly mitigates classic **stack-based buffer overflows**?
- A) **Stack Canaries**, **DEP/NX** (non-executable memory), and **ASLR** (randomized layout)
- B) Plaintext FTP, Telnet, and WEP
- C) Unsalted MD5, Base64, and ECB mode
- D) Open directory listing and disabled firewalls

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 063</b></summary>

**Concept Review:** Stack canaries, DEP/NX, and ASLR layer defenses against classic memory corruption.

</details>

**Q64.** A standard user discovers a misconfigured privilege check allowing them to become local **Administrator**. What escalation class is this?
- A) **Vertical** privilege escalation
- B) Horizontal privilege escalation
- C) Passive footprinting
- D) DNS caching

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 064</b></summary>

**Concept Review:** Gaining higher privilege roles on the same system constitutes vertical escalation.

</details>

**Q65.** Why do blue teams immediately forward OS security logs off-host to **immutable WORM SIEM storage**?
- A) Prevents local tampering or log-clearing from erasing forensic evidence
- B) Increases endpoint RAM speed
- C) Removes the need for authentication
- D) Replaces software updates

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 065</b></summary>

**Concept Review:** Off-host WORM SIEM storage preserves audit integrity even if endpoints are cleared.

</details>

**Q66.** What is the defining trait separating a **worm** from a **virus** and a **Trojan**?
- A) A worm **self-propagates autonomously** across networks without needing a host file or user click
- B) A Trojan self-replicates across LANs automatically
- C) A virus never requires any host file or execution
- D) All three mean identical browser extensions

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 066</b></summary>

**Concept Review:** Autonomous network self-propagation without host files separates worms from viruses and Trojans.

</details>

**Q67.** An analyst examines a suspicious binary's hashes, PE headers, imports, strings, and **Shannon entropy (`7.92 / 8.0`)** *without executing it*. What method is this, and what does the high entropy suggest?
- A) **Static analysis** — entropy near `8.0` indicates likely **packing or encryption**
- B) Dynamic sandboxing — confirms harmless documentation
- C) Network sniffing — confirms ARP poisoning
- D) Fuzzing — confirms DNS misconfiguration

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 067</b></summary>

**Concept Review:** Offline binary inspection defines static analysis; entropy near `8.0` signals packing/encryption.

</details>

**Q68.** How does **metamorphic** malware differ from **polymorphic** malware?
- A) Metamorphic **rewrites its internal code structure** each generation; polymorphic keeps core code intact inside a newly encrypted wrapper/decryptor
- B) Polymorphic lives only on USB drives
- C) Metamorphic cannot run on Windows
- D) Both are harmless system utilities

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 068</b></summary>

**Concept Review:** Metamorphic malware rewrites code structure; polymorphic wraps intact logic with changing stubs.

</details>

**Q69.** Why is **fileless malware** harder for legacy signature-based antivirus scanners to catch?
- A) Executes primarily in memory abusing legitimate built-in OS tools (`LOLBins`), leaving minimal disk binary hashes
- B) Requires floppy disks to boot
- C) Only affects unpowered switches
- D) Uses plaintext HTTP `GET` headers exclusively

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 069</b></summary>

**Concept Review:** In-memory execution via legitimate OS binaries (`LOLBins`) leaves minimal disk hashes.

</details>

**Q70.** Which backup strategy protects best against modern double-extortion **ransomware**?
- A) **`3-2-1-1-0`** including at least one **immutable / offline air-gapped** copy verified with zero restore errors
- B) Copying nightly backups to an always-mounted writable `Z:` drive
- C) Keeping only one local disk copy
- D) Renaming the backup folder without changing permissions

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 070</b></summary>

**Concept Review:** `3-2-1-1-0` backups add immutable/offline recovery copies verified with zero restore errors.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 071</b></summary>

**Concept Review:** Reading another user's object ID reveals missing server-side ownership checks (IDOR/BOLA).

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 072</b></summary>

**Concept Review:** Minimal headers limit casual fingerprinting, while timely patching removes real software flaws.

</details>

**Q73.** What does **HTTP `403 Forbidden`** mean compared to **HTTP `401 Unauthorized`**?
- A) `403` = identity authenticated yet **permission denied**; `401` = authentication **missing or invalid**
- B) `403` = page moved permanently
- C) `401` = server crashed internally
- D) Both mean identical success

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 073</b></summary>

**Concept Review:** `401` indicates missing/invalid authentication; `403` denies an authenticated user permission.

</details>

**Q74.** A reverse proxy parses `Content-Length` while the backend server parses `Transfer-Encoding: chunked` on the same HTTP/1.1 connection. What vulnerability results, and what is the cleanest fix?
- A) **HTTP Request Smuggling (`CL.TE`)** — enforce end-to-end **HTTP/2** and reject ambiguous dual framing headers
- B) Slowloris — disable HTTPS
- C) Cache sizing — rename `robots.txt`
- D) MAC spoofing — enable Port Security

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 074</b></summary>

**Concept Review:** Mismatched `CL`/`TE` framing creates request smuggling; end-to-end HTTP/2 eliminates ambiguity.

</details>

**Q75.** An Apache document root inadvertently contains `.git/` and `config.php.bak`. What is the immediate risk?
- A) Exposure of source history, repo metadata, and readable configuration secrets via direct HTTP download
- B) Automatic browser font substitution
- C) Stronger TLS cipher negotiation
- D) Improved error handling

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 075</b></summary>

**Concept Review:** Exposed `.git/` folders and `.bak` files leak source history and readable secrets.

</details>

**Q76.** Why should unused **WebDAV** methods (`PUT`, `DELETE`) and **`TRACE`** be disabled on hardened web servers?
- A) Reduces unauthorized file upload, tampering, and diagnostic reflection surface
- B) Speeds up DNS cache propagation
- C) Enables directory auto-indexing safely
- D) Replaces Web Application Firewalls

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 076</b></summary>

**Concept Review:** Disabling unused WebDAV write methods and `TRACE` trims unnecessary web server surface.

</details>

**Q77.** A user submits untrusted text into a public review comment that is persisted in the database and executes JavaScript inside *every* visitor's browser. Which XSS class is this?
- A) **Stored (Persistent) XSS**
- B) Reflected XSS
- C) Self-XSS
- D) SSRF

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 077</b></summary>

**Concept Review:** Persisting untrusted scripts server-side affects every future visitor (Stored XSS).

</details>

**Q78.** Which combination serves as the primary defense against Cross-Site Scripting (**XSS**)?
- A) **Context-aware output encoding** + strict **Content Security Policy (CSP)** + `HttpOnly` cookies
- B) Disabling HTTPS globally
- C) Switching database engines
- D) Removing `SameSite` attributes

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 078</b></summary>

**Concept Review:** Context-aware output encoding plus strict CSP and `HttpOnly` counter XSS systematically.

</details>

**Q79.** A logged-in victim visits an unrelated website whose hidden form automatically submits a transfer request to the victim's bank, carrying session cookies automatically. Which flaw and defense apply?
- A) **CSRF** — unpredictable **anti-CSRF synchronizer token** + **`SameSite=Lax/Strict`** cookies
- B) SSRF — disable DNSSEC
- C) LFI — remove CSS files
- D) ARP spoofing — enable DHCP Snooping

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 079</b></summary>

**Concept Review:** Unpredictable anti-CSRF tokens paired with `SameSite` cookies halt cross-site forged forms.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 080</b></summary>

**Concept Review:** Internal link-local fetching indicates SSRF; outbound allowlists and IMDSv2 close credential access.

</details>

**Q81.** Which HTTP header blocks unauthorized third-party pages from framing a banking portal inside a transparent overlay (**Clickjacking**)?
- A) `X-Frame-Options: DENY` (or CSP `frame-ancestors 'none'`)
- B) `X-Powered-By`
- C) `Server`
- D) `Content-Length`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 081</b></summary>

**Concept Review:** `X-Frame-Options: DENY` or CSP `frame-ancestors 'none'` blocks Clickjacking overlays.

</details>

**Q82.** Which HTTP response header instructs browsers **not** to MIME-sniff uploaded files into executable scripts?
- A) `X-Content-Type-Options: nosniff`
- B) `Cache-Control: public`
- C) `Access-Control-Allow-Origin: *`
- D) `Retry-After`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 082</b></summary>

**Concept Review:** `X-Content-Type-Options: nosniff` prevents browsers from misinterpreting uploaded content types.

</details>

**Q83.** In **Burp Suite Intruder**, you load a list of `50` usernames and a separate list of `200` common passwords, expecting **`10,000`** total combinations. Which mode was selected?
- A) **Cluster Bomb**
- B) Sniper
- C) Battering Ram
- D) Pitchfork

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 083</b></summary>

**Concept Review:** Multiplicative testing across separate username and password lists defines Cluster Bomb.

</details>

**Q84.** Which security testing approach inspects **live running web endpoints externally** (black-box) rather than reading source files statically?
- A) **DAST** (Dynamic Application Security Testing)
- B) SAST (Static AST)
- C) Physical dumpster diving
- D) Offline BIOS inspection

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 084</b></summary>

**Concept Review:** DAST evaluates live running web endpoints externally without reading source code.

</details>

**Q85.** During an authorized conceptual SQLi audit, **zero error text** and **identical page HTML** return, yet one conditional check consistently adds a `5-second` delay. Which class is indicated?
- A) **Time-based blind (inferential) SQLi**
- B) Error-based in-band SQLi
- C) UNION-based in-band SQLi
- D) Clickjacking

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 085</b></summary>

**Concept Review:** Consistent latency shifts with no visible errors point to time-based blind inference.

</details>

**Q86.** What is the **single #1 primary remediation** for SQL Injection across all relational database stacks?
- A) **Parameterized queries (prepared statements)** separating SQL grammar from bound data literals
- B) Stripping single quotes with client-side JavaScript
- C) Hiding error pages behind HTTP `200 OK`
- D) Changing the DB port from `3306` to `3307`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 086</b></summary>

**Concept Review:** Prepared statements bind data separately from SQL syntax, eliminating concatenation root causes.

</details>

**Q87.** A developer needs user-selected **dynamic `ORDER BY` column sorting**. Since placeholders cannot bind SQL identifiers, which approach is safe?
- A) Validate requested column names strictly against an **immutable server-side allowlist**
- B) Concatenate raw query parameter text into `ORDER BY`
- C) Base64-encode the column string client-side
- D) Grant the web DB user `root`/`sa` privileges

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 087</b></summary>

**Concept Review:** Dynamic SQL identifiers cannot be bound as literals; map them through immutable allowlists.

</details>

**Q88.** Which defense directly breaks **out-of-band (OOB) DNS/HTTP SQLi callbacks** originating from a database host?
- A) Block unnecessary **outbound internet egress** from the database tier
- B) Disable TLS between web and DB servers
- C) Turn off database audit logging
- D) Allow anonymous public access

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 088</b></summary>

**Concept Review:** Restricting outbound DB egress blocks secondary out-of-band callback channels.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 089</b></summary>

**Concept Review:** Marking internal providers non-exported (or permission-guarded) stops cross-app exposure.

</details>

**Q90.** Which dedicated Apple chip isolates cryptographic keys and biometrics on modern iPhones?
- A) **Secure Enclave Processor (`SEP`)**
- B) Public DNS cache
- C) Plaintext SD card
- D) Ethernet trunk port

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 090</b></summary>

**Concept Review:** Apple's Secure Enclave Processor isolates cryptographic keys and biometrics in hardware.

</details>

**Q91.** Why is storing a cloud secret key inside an Android APK's `strings.xml` (even Base64-encoded) unsafe?
- A) Client binaries can be decompiled easily (`JADX-GUI`/`MobSF`); privileged keys belong strictly on backend servers
- B) Android cannot read Base64
- C) TLS strips XML strings during updates
- D) App stores automatically encrypt everything in `strings.xml`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 091</b></summary>

**Concept Review:** Packaged client secrets remain recoverable via decompilation; keep privileged keys server-side.

</details>

**Q92.** Which control protects employee-owned **BYOD** phones by wiping *only* corporate email and work containers during offboarding?
- A) **MAM** (Mobile Application Management) + **selective corporate wipe**
- B) Full factory erase of personal family photos
- C) Disabling device lock screens
- D) Sharing admin credentials

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 092</b></summary>

**Concept Review:** Containerized MAM with selective wipe protects work data while respecting personal BYOD privacy.

</details>

**Q93.** Which mobile attestation APIs verify that requests originate from genuine, untampered apps/devices?
- A) **Google Play Integrity API** & **Apple App Attest**
- B) Public WHOIS lookups
- C) Plaintext `SharedPreferences`
- D) Legacy WEP keys

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 093</b></summary>

**Concept Review:** Play Integrity and App Attest confirm genuine, untampered mobile app and device state.

</details>

**Q94.** Which hardware-backed Android mechanism replaces plaintext `SharedPreferences` for storing sensitive keys?
- A) **Android Keystore / StrongBox (`TEE`)**
- B) World-readable SD card files
- C) Unfiltered `logcat` output
- D) Static code comments

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 094</b></summary>

**Concept Review:** Android Keystore/StrongBox provides hardware-isolated key storage over plaintext XML files.

</details>

**Q95.** Which IoT messaging protocol defaults to **TCP `1883` unencrypted** and **TCP `8883` with TLS (`MQTTS`)**?
- A) **`MQTT`**
- B) `Modbus TCP`
- C) `BACnet`
- D) `DNP3`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 095</b></summary>

**Concept Review:** MQTT defaults to plaintext `TCP 1883` and TLS-protected `MQTTS` on `TCP 8883`.

</details>

**Q96.** Which tool unpacks embedded IoT firmware images to inspect bundled filesystems and outdated components during authorized audits?
- A) **`Binwalk`**
- B) `whois`
- C) `dig`
- D) `nbtstat`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 096</b></summary>

**Concept Review:** Binwalk extracts embedded filesystems and firmware layers for authorized review.

</details>

**Q97.** Which embedded hardware debug interfaces (`TX/RX/GND` serial and chip-level stepping) should be disabled/fused in production devices?
- A) **`UART`** and **`JTAG` / `SWD`**
- B) `HTTPS` and `SSH`
- C) `TLS 1.3` and `HSTS`
- D) `DNSSEC` and `DMARC`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 097</b></summary>

**Concept Review:** Production IoT boards should lock down UART and JTAG/SWD debug interfaces.

</details>

**Q98.** In the **Purdue Model**, what sits specifically at **Level 3.5** between Corporate IT (`Level 4`) and Site Operations (`Level 3`)?
- A) **Industrial DMZ (`IDMZ`)** — jump hosts, patch relay, historian mirror
- B) Physical motors and valves (`Level 0`)
- C) Public cloud blog servers (`Level 5`)
- D) Basic PLC logic (`Level 1`)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 098</b></summary>

**Concept Review:** Purdue Level 3.5 IDMZ buffers enterprise IT from site operations without direct links.

</details>

**Q99.** Which industrial protocol (`TCP 502`) carries **zero built-in authentication or encryption**, versus which modern protocol (`TCP 4840`) builds security in?
- A) **`Modbus TCP` (`502`)** vs. **`OPC UA` (`4840`)**
- B) `MQTT` vs. `Telnet`
- C) `FTP` vs. `SNMPv1`
- D) `BACnet` vs. `TFTP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 099</b></summary>

**Concept Review:** Legacy Modbus TCP (`502`) lacks native security; OPC UA (`4840`) builds security in.

</details>

**Q100.** Why must OT engineers choose **passive network monitoring** and **unidirectional data diodes** instead of aggressive active port scans on live Level 1 PLCs?
- A) OT prioritizes **Availability & physical Safety (`AIC`)** first; legacy controllers can freeze under active probes, and diodes enforce one-way export physically
- B) PLCs run solely on cellular Bluetooth
- C) OT ignores uptime completely
- D) Data diodes allow full two-way internet browsing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 100</b></summary>

**Concept Review:** OT favors availability/safety via passive monitoring and hardware-enforced one-way data diodes.

</details>

---

## Section 6 — Information Security & Ethical Hacking Overview (`Q101`–`Q107` | 7 Questions)

**Q101.** A penetration tester holding a signed Statement of Work strictly for `203.0.113.10–203.0.113.40` spots an internal HR host at `198.51.100.5` via a forgotten route. What must the tester do **FIRST**?
- A) Stop touching `198.51.100.5` immediately and report the scope boundary to the sponsor in writing
- B) Run a quick SYN scan to see what ports are open
- C) Pull one directory listing as proof of high risk
- D) Publish the internal IP on a public forum

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 101</b></summary>

**Concept Review:** Out-of-scope discoveries require stopping immediately and obtaining written sponsor direction.

</details>

**Q102.** Which security property guarantees a signer **cannot falsely deny** authorizing a digitally signed contract later?
- A) **Non-repudiation**
- B) Availability
- C) Confidentiality
- D) Compression

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 102</b></summary>

**Concept Review:** Non-repudiation ties digital signatures to identity so senders cannot falsely deny signing.

</details>

**Q103.** Under the **AAA** model, checking *which rooms an authenticated employee's badge may enter* represents which pillar?
- A) **Authorization**
- B) Authentication
- C) Accounting
- D) Encryption

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 103</b></summary>

**Concept Review:** Checking permitted areas after identity verification falls under Authorization.

</details>

**Q104.** Which team model unites **Red Team** emulation and **Blue Team** monitoring in a live collaborative feedback loop to close detection gaps?
- A) **Purple Team**
- B) Black-Hat team
- C) Unscoped Gray-Hat tester
- D) Shadow IT team

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 104</b></summary>

**Concept Review:** Purple Teaming merges Red emulation and Blue detection into a continuous feedback loop.

</details>

**Q105.** Calculate the **Annualized Loss Expectancy (`ALE`)** for a server worth **`$100,000`** (`AV`), where a single incident causes **`25%`** damage (`EF`), occurring **`2`** times per year (`ARO`):
- A) **`$50,000`** (`SLE = $25,000`; `ALE = $25,000 × 2`)
- B) `$25,000`
- C) `$200,000`
- D) `$100,000`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 105</b></summary>

**Concept Review:** `SLE = $100,000 × 0.25 = $25,000`; `ALE = $25,000 × 2 = $50,000`.

</details>

**Q106.** Which **NIST Cybersecurity Framework (CSF) 2.0** function was elevated as an overarching top-level pillar overseeing strategy, roles, and risk appetite?
- A) **Govern**
- B) Forget
- C) Exploit
- D) Obfuscate

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 106</b></summary>

**Concept Review:** NIST CSF 2.0 added **Govern** as the overarching pillar guiding risk strategy and roles.

</details>

**Q107.** Which intelligence sharing standard pair represents the **structured format language** and **transport protocol** for Cyber Threat Intelligence (`CTI`)?
- A) **`STIX`** (format) and **`TAXII`** (transport)
- B) `FTP` and `Telnet`
- C) `WEP` and `TKIP`
- D) `ARP` and `ICMP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 107</b></summary>

**Concept Review:** STIX structures threat intelligence content while TAXII transports feeds across platforms.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 108</b></summary>

**Concept Review:** Wildcard admin IAM roles breach least privilege; CIEM surfaces excessive entitlements.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 109</b></summary>

**Concept Review:** Privileged pods and mounted Docker sockets permit node escapes; block via admission policies.

</details>

**Q110.** Under the **Shared Responsibility Model**, who patches the **guest operating system** inside an **IaaS** virtual machine, versus inside a **SaaS** email suite?
- A) **Customer** patches the OS in IaaS; **Provider** patches the OS in SaaS (customer always owns data & IAM!)
- B) Provider patches guest OS in IaaS always
- C) Customer guards physical datacenter doors in both
- D) Neither patches operating systems

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 110</b></summary>

**Concept Review:** Customers always own data and IAM, plus guest OS patching under IaaS (provider-owned in SaaS).

</details>

**Q111.** Which unified cloud security platform merges **`CSPM` + `CWPP` + `CIEM`** into one pane?
- A) **`CNAPP`** (Cloud-Native Application Protection Platform)
- B) `CDN`
- C) `DHCP`
- D) `NTP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 111</b></summary>

**Concept Review:** CNAPP consolidates CSPM, CWPP, and CIEM into one unified cloud security platform.

</details>

**Q112.** Why should GitHub Actions workflows replace long-lived static cloud IAM keys with **OpenID Connect (`OIDC`)** federation?
- A) Issues **short-lived, workflow-scoped tokens** with zero permanent static secrets sitting in repository settings
- B) Disables TLS certificates
- C) Exposes cloud storage buckets publicly
- D) Removes IAM audit logging

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 112</b></summary>

**Concept Review:** OIDC federation replaces long-lived static CI/CD keys with ephemeral scoped tokens.

</details>

**Q113.** Why must Kubernetes **`etcd`** always be encrypted at rest and shielded from untrusted networks?
- A) `etcd` holds complete cluster state, config, and **Secrets**
- B) `etcd` assigns guest Wi-Fi SSIDs
- C) `etcd` hosts marketing images only
- D) `etcd` handles office printers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 113</b></summary>

**Concept Review:** `etcd` holds cluster state and Kubernetes Secrets, demanding encryption and strict isolation.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 114</b></summary>

**Concept Review:** TLS 1.3 with `AES-256-GCM`, PFS, valid chain, and stapled OCSP reflects modern transport posture.

</details>

**Q115.** Alice sends Bob a private contract requiring **both** confidentiality (only Bob reads it) and authenticity/integrity (proving Alice signed it). Which keys does Alice use?
- A) Encrypt with **Bob's public key** (or a random symmetric key wrapped with it); **sign the hash with Alice's private key**
- B) Encrypt with Alice's private key; sign with Bob's public key
- C) Encode with Base64; hash with MD5
- D) Encrypt with SHA-256; sign with AES-ECB

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 115</b></summary>

**Concept Review:** Confidentiality uses the recipient's public key; signatures use the sender's private key.

</details>

**Q116.** Why is **`AES-ECB`** flagged as insecure whenever encrypting structured files or repeated records?
- A) Identical plaintext blocks encrypt to **identical ciphertext blocks**, leaking recognizable patterns
- B) ECB uses 2048-bit asymmetric keys
- C) ECB cannot run on 64-bit servers
- D) ECB deletes original files automatically

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 116</b></summary>

**Concept Review:** ECB encrypts matching plaintext blocks identically, revealing structural ciphertext patterns.

</details>

**Q117.** Which algorithm family best protects **stored user passwords** against GPU cracking and rainbow tables?
- A) **`Argon2id`** (or `bcrypt`/`scrypt`) with a **unique per-user random salt**
- B) Unsalted `MD5`
- C) Unsalted `SHA-1`
- D) Fast `Base64` encoding

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 117</b></summary>

**Concept Review:** Slow, memory-hard salted KDFs like Argon2id raise cracking cost and defeat rainbow tables.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 118</b></summary>

**Concept Review:** IPsec `AH` authenticates without encrypting; switch to `ESP` for confidential VPN tunnels.

</details>

**Q119.** Which **NIST Post-Quantum Cryptography (`PQC`)** standards protect key exchange and digital signatures against future quantum computers running **Shor's algorithm**?
- A) **`ML-KEM` (Kyber)** and **`ML-DSA` (Dilithium)** (while **`AES-256`** mitigates Grover's algorithm!)
- B) Legacy `DES` and `RC4`
- C) `MD5` and `SHA-1`
- D) `WEP` and `TKIP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 119</b></summary>

**Concept Review:** NIST PQC (`ML-KEM`/`ML-DSA`) addresses Shor's threat; `AES-256` counters Grover's speedup.

</details>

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

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 120</b></summary>

**Concept Review:** Rogue clone SSIDs with deauth bursts require mandatory `802.11w` PMF and WIDS/WIPS.

</details>

**Q121.** Which **WPA3-Personal** handshake stops passive capture followed by offline dictionary cracking and provides forward secrecy?
- A) **SAE (Simultaneous Authentication of Equals / Dragonfly)**
- B) WEP Shared Key (`24-bit IV`)
- C) Deprecated TKIP
- D) Unencrypted captive portal

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 121</b></summary>

**Concept Review:** WPA3-Personal uses interactive forward-secret SAE to block offline dictionary cracking.

</details>

**Q122.** Why must **WPA2/3-Enterprise (`802.1X` / RADIUS / `EAP-TLS`)** replace shared passphrases for corporate staff?
- A) Unique per-user/device certificates enable instant revocation after staff turnover and eliminate shared-secret risk
- B) Shared passphrases automatically use quantum encryption
- C) `EAP-TLS` removes the need for access points
- D) Shared PSKs cannot run on `5 GHz`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 122</b></summary>

**Concept Review:** Per-device `EAP-TLS` certificates support individual revocation and avoid shared-PSK risk.

</details>

**Q123.** Which three **`2.4 GHz` Wi-Fi channels** do not overlap and prevent co-channel interference?
- A) **`1`, `6`, and `11`**
- B) `1`, `2`, and `3`
- C) `4`, `8`, and `12`
- D) `2`, `5`, and `9`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 123</b></summary>

**Concept Review:** Channels `1`, `6`, and `11` minimize overlap across the `2.4 GHz` Wi-Fi spectrum.

</details>

**Q124.** Which open-hotspot standard encrypts public coffee-shop Wi-Fi traffic automatically without requiring users to type a passphrase?
- A) **`OWE` (Opportunistic Wireless Encryption)**
- B) Legacy `WEP`
- C) Hidden SSID broadcasting
- D) Disabled wireless radios

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 124</b></summary>

**Concept Review:** OWE encrypts open hotspot links opportunistically without requiring shared passphrases.

</details>

**Q125.** Match the three Bluetooth attacks from **lowest** to **highest** severity:
- A) **Bluejacking** (unsolicited spam) -> **Bluesnarfing** (data theft) -> **Bluebugging** (remote device control)
- B) Bluebugging -> Bluejacking -> Bluesnarfing
- C) Bluesnarfing -> Bluebugging -> Bluejacking
- D) All three are harmless message pushes

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 125</b></summary>

**Concept Review:** Bluetooth impact escalates from Bluejacking (spam) to Bluesnarfing (theft) to Bluebugging (control).

</details>

---

## End-of-Exam Conceptual Review (All 9 Domains)

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q125`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[🏠 CEH v13 Hub](./README.md) • [📘 Complete Master Lesson](./CEHv13_COMPLETE_MASTER_LESSON.md) • [🎯 Exam Pattern & 50 MCQs](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [🗺️ Cyber-Blog Root](../README.md)**

*Original Educational Content Only — Never test systems without prior written authorization.*

</div>
