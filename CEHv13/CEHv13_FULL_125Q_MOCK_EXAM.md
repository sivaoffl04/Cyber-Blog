<div align="center">

![CEH v13 Official Exam Blueprint v5.0 & Pattern](./images/diagrams/cehv13_exam_blueprint.png)

# 🧪 CEH v13 — Full-Length 125-Question Weighted Mock Exam (Set 1)
### Balanced Blueprint v5.0 Weights • AI/LLM/UEBA Integrated • Multi-Select & Artifact Scenarios • 4-Hour Simulation

[![Questions](https://img.shields.io/badge/Total-125%20Questions-ef4444?style=for-the-badge&logo=target)](#exam-section-blueprint)
[![Duration](https://img.shields.io/badge/Timer-4%20Hours%20(240%20Min)-6366f1?style=for-the-badge)](#pacing-guide)
[![CEH v13](https://img.shields.io/badge/Style-Scenario%20%7C%20AI%2FLLM%20%7C%20Multi--Select-06b6d4?style=for-the-badge)](#section-1--network-and-perimeter-hacking-q1q30--30-questions)
[![Scope](https://img.shields.io/badge/Original-Educational%20%26%20RFC%205737-10b981?style=for-the-badge)](#exam-section-blueprint)

[🏠 CEH Hub](./README.md) • [📘 Master Lesson](./CEHv13_COMPLETE_MASTER_LESSON.md) • [🧪 Mock Exam Set 2 (125 Qs)](./CEHv13_MOCK_SET_2_125Q.md) • [🎯 Exam Guide](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [🗺️ Repo Root](../README.md)

</div>

---

> [!IMPORTANT]
> **Original Educational Simulation Notice:** All **125 questions** below are **100% original**, written for defensive and exam-preparation practice using reserved **RFC 5737** addresses (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`). No copyrighted/leaked EC-Council exam items or offensive payloads appear here. Choice positions are evenly shuffled with zero bold formatting inside options.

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
- **Target Pace:** ~`90–100` seconds per question (finish Pass 1 at `~190 min`, reserve `50 min` for flagged scenarios and artifacts).
- **Question Mix:** Combines single-choice scenarios, log/command/config artifacts, multi-control pair prompts (`Which TWO`), and AI/LLM/deepfake/UEBA items integrated across existing domains.
- **Inline Reviews:** Expand **`🔍 View Answer`** beneath each question to check the concise underlying security mechanism after attempting the item.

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
- A) Spanning Tree topology change; requires BPDU Guard disabled on trunks
- B) MAC table exhaustion event; requires disabling VLAN trunk tagging
- C) Unicast flooding storm; requires replacing access ports with hubs
- D) ARP spoofing attempt; requires an active DHCP Snooping binding table

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Dynamic ARP Inspection validates IP-to-MAC mappings against the trusted binding database populated by DHCP Snooping.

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
- A) Relay 198.51.100.5 passed DKIM alignment, confirming authentic executive mail
- B) Headers must be parsed top to bottom only, so 203.0.113.19 is ignored
- C) The From display name overrides Authentication-Results during mail delivery
- D) Relay 203.0.113.19 failed SPF and DMARC checks, indicating likely spoofing

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Reading Received headers bottom to top identifies the originating relay; failing SPF and DMARC indicates unauthorized spoofing.

</details>

**Q3.** A SOC analyst sees this `tcpdump` capture summary on an internal Ethernet link:
```text
10:12:01.102 IP 192.0.2.50.54112 > 192.0.2.10.21: Flags [P.], seq 1:12
10:12:01.103 USER admin
10:12:01.201 PASS Winter2026!
```
Which protocol risk and primary remediation apply?
- A) Unencrypted Telnet session hijack; enforce SSH key authentication only
- B) Cleartext FTP credential exposure; migrate transfers to SFTP or FTPS
- C) Weak LDAP simple bind traffic; migrate directory queries to port 389
- D) Cleartext SNMP community leak; upgrade polling agents to SNMPv3 authPriv

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** TCP port 21 carries FTP credentials in plaintext; replacing legacy FTP with SFTP or FTPS protects transit confidentiality.

</details>

**Q4.** A switch port `Fa0/9` suddenly records `4,500` distinct source MAC addresses in `8` seconds and begins flooding unicast traffic to every port. Which feature stops this?
- A) Extending DHCP lease durations across all client access VLANs
- B) Enabling Spanning Tree PortFast on every uplink trunk interface
- C) Disabling IEEE 802.1X authentication on managed access switches
- D) Configuring switchport port-security with a low maximum MAC limit

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** CAM table flooding overflows switch MAC memory and triggers fail-open flooding; port-security caps learned MAC addresses per port.

</details>

**Q5.** Users on VLAN `20` lose connectivity after thousands of randomized DHCP Discover messages deplete the address pool. Which **TWO** switch protections work best together to stop this attack?
- A) Static ARP entries paired with open SNMPv2c write communities
- B) DHCP Snooping rate-limiting paired with port-security MAC caps
- C) Spanning Tree root guard paired with disabled VLAN pruning
- D) Telnet management access paired with doubled subnet lease times

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Combining DHCP Snooping rate-limiting with port-security restricts both spoofed MAC churn and excessive Discover floods.

</details>

**Q6.** Which Wireshark display filter isolates suspected duplicate IP-to-MAC ARP conflicts cleanly?
- A) arp.duplicate-address-detected
- B) bootp.option.dhcp == 5
- C) tcp.analysis.duplicate_ack
- D) icmp.type == 11 && icmp.code == 0

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Wireshark flags conflicting IP-to-MAC bindings directly with the arp.duplicate-address-detected display filter.

</details>

**Q7.** A network administrator needs lossless passive capture on a saturated `10 Gbps` core trunk link without dropping frames or injecting latency. Which hardware option fits best?
- A) Local endpoint packet capture over remote desktop
- B) Shared multi-port Ethernet repeater hub in line
- C) Oversubscribed switch SPAN mirror port on the trunk
- D) Dedicated passive fiber Test Access Point (TAP)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Passive optical TAPs split link light without switch CPU buffering limits, avoiding the drops common on oversubscribed SPAN ports.

</details>

**Q8.** A finance clerk receives a live phone call replicating the CEO's exact voice cadence and urging an immediate wire transfer using confidential deal terminology. What attack class and best verification step apply?
- A) DNS cache poisoning; flush local workstation resolver records first
- B) Email header spoofing; check SMTP banner timestamps in mail relays
- C) Session sidejacking; clear cached browser cookies and restart TLS
- D) AI deepfake vishing; verify via out-of-band callback to a directory number

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Synthetic voice cloning defeats caller-ID trust and voice recognition; out-of-band verification plus dual approval blocks unauthorized transfers.

</details>

**Q9.** An authorized employee politely holds a restricted server-room door open for an unbadged courier carrying heavy boxes. How is this physical intrusion classified?
- A) Tailgating (unauthorized entry slipped in without consent)
- B) Piggybacking (entry facilitated by unwitting staff consent)
- C) Dumpster diving (extraction of discarded physical records)
- D) Pretexting (fabricated scenario delivered over live audio)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Piggybacking exploits employee courtesy to gain entry with unwitting permission, whereas tailgating bypasses access without consent.

</details>

**Q10.** An email embeds a QR code pointing to a credential-harvesting site so text-only URL scanners miss the link. Which social engineering variant is used?
- A) Quishing (QR-code phishing bypassing text scanners)
- B) Watering hole (compromise of a trusted industry portal)
- C) Baiting (malicious removable media left in common areas)
- D) Shoulder surfing (direct visual observation of keystrokes)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Quishing conceals malicious destinations inside images so legacy text-based email gateways miss the embedded URL.

</details>

**Q11.** Attackers compromise a finance vendor's mailbox, deploy an LLM to match the vendor's phrasing across archived threads, and send tailored invoice revisions. Which **TWO** controls best reduce this AI-driven BEC risk?
- A) DMARC enforcement paired with out-of-band payment verification
- B) Manual grammar checking paired with larger mailbox storage quotas
- C) Hidden SSID broadcasting paired with renamed local accounts
- D) Complex email footer disclaimers paired with longer subject lines

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** LLM-generated lures erase traditional spelling clues, shifting defense to cryptographic mail authentication and out-of-band payment checks.

</details>

**Q12.** Which DNS record allows receiving mail servers to publish quarantine or reject enforcement policies when SPF and DKIM alignment fail?
- A) CAA certificate issuer policy record
- B) DMARC TXT record (_dmarc.domain)
- C) SRV service discovery priority record
- D) PTR reverse lookup mapping record

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** DMARC builds on SPF and DKIM alignment to direct receivers on quarantining, rejecting, and reporting spoofed messages.

</details>

**Q13.** Which phishing-resistant Multi-Factor Authentication (MFA) standard binds login assertions cryptographically to the exact website origin?
- A) Email magic links redirected through corporate proxies
- B) Time-based 6-digit codes copied manually into forms
- C) FIDO2 / WebAuthn hardware or passkey authenticators
- D) SMS one-time passcodes delivered over cellular lines

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** FIDO2/WebAuthn ties cryptographic signatures directly to the legitimate domain origin, defeating reverse-proxy phishing relays.

</details>

**Q14.** Review this NetFlow alert snippet:
```text
src=198.51.100.88:53  -> dst=203.0.113.10:49102  proto=UDP  bytes=3,840  (rate: 410k pps)
src=198.51.100.22:123 -> dst=203.0.113.10:49102  proto=UDP  bytes=4,600  (rate: 390k pps)
```
Which attack pattern and upstream anti-spoofing standard apply?
- A) TLS downgrade negotiation; mitigated on proxies via strict HSTS headers
- B) Internal TCP SYN flood; mitigated on edge routers via ARP snooping
- C) Layer 7 Slowloris exhaustion; mitigated locally via shorter HTTP timeouts
- D) Reflected UDP amplification (DRDoS); mitigated upstream via BCP 38 / uRPF

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Tiny spoofed UDP queries provoke oversized DNS/NTP replies to the victim; BCP 38 egress filtering stops forged source addresses upstream.

</details>

**Q15.** A web server log shows `800` simultaneous connections slowly transmitting incomplete HTTP header lines every `12` seconds until worker threads saturate. Which attack is occurring?
- A) Slowloris Layer 7 connection exhaustion
- B) Fraggle UDP echo amplification flood
- C) Teardrop overlapping fragment crash
- D) Smurf ICMP broadcast reflection storm

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Slowloris holds server sockets open with minimal bandwidth by dribbling incomplete headers; reverse-proxy buffering and header timeouts counter it.

</details>

**Q16.** A Linux edge firewall displays `60,000` half-open entries in `SYN-RECEIVED` state with unreachable spoofed sources. Which kernel defense maintains service without reserving full state table slots?
- A) Enabling stateless TCP SYN Cookies
- B) Expanding DNS recursive cache lifetimes
- C) Disabling stateful egress ACL rules
- D) Lowering ICMP Time-Exceeded TTL values

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** SYN Cookies encode handshake parameters in the initial sequence number, avoiding memory exhaustion until the client completes the handshake.

</details>

**Q17.** Which packet-level flood sends spoofed UDP traffic toward a network broadcast address to provoke amplified replies toward the victim host?
- A) Ping of Death oversize packet
- B) Fraggle amplification attack
- C) Land same-source loop attack
- D) Smurf ICMP reflection attack

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Fraggle mirrors the broadcast amplification concept of Smurf but uses UDP echo/chargen ports instead of ICMP requests.

</details>

**Q18.** During a sustained Layer 3/4 DDoS event, which **TWO** upstream mitigations work together to preserve reachability for critical enterprise services?
- A) Disabling ingress ACLs paired with unlimited anonymous FTP threads
- B) Open SNMPv1 traps paired with longer ARP cache timeouts on LANs
- C) Anycast scrubbing centers paired with BGP RTBH for targeted prefixes
- D) Removing TLS certificates paired with internal DNS zone transfers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Anycast scrubbing absorbs and filters malicious volume globally, while BGP RTBH drops saturation traffic upstream before transit links collapse.

</details>

**Q19.** Which Border Gateway Protocol (BGP) mechanism lets an operator signal an upstream ISP to discard traffic bound for an overwhelmed destination prefix before it crosses transit links?
- A) Reverse DNS PTR delegation updates
- B) Dynamic ARP Inspection (DAI) table lookups
- C) Remotely Triggered Black Hole (RTBH) routing
- D) ICMP Redirect gateway reassignment messages

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** BGP RTBH announces a tagged route causing upstream routers to null-route targeted flood traffic before local links saturate.

</details>

**Q20.** An AI-assisted botnet rotates randomized HTTPS beacon intervals and mimics normal CDN API payloads to blend into baseline egress traffic. Which defensive capability detects this C2 pattern best?
- A) Manual antivirus hash scans across desktop startup folders
- B) Fixed port-number ACLs permitting only outbound TCP 443
- C) UEBA and ML behavioral flow analysis over long time windows
- D) Static IP blocklists updated once every calendar quarter

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Behavioral analytics (UEBA) detect subtle periodicity, rare destinations, and session anomalies that evade static lists and port rules.

</details>

**Q21.** Review this HTTP response header:
```http
HTTP/1.1 200 OK
Set-Cookie: sid=8f92a31c; Path=/; HttpOnly; Secure; SameSite=Strict
```
What specific risk does the `HttpOnly` attribute mitigate?
- A) Prevents client-side JavaScript from reading the session cookie
- B) Forces browsers to compress HTTP response bodies automatically
- C) Stops cross-site form requests from carrying ambient cookies
- D) Restricts cookie transmission exclusively to encrypted HTTPS links

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** HttpOnly hides cookies from document.cookie scripts to curb XSS session theft, while Secure enforces TLS and SameSite mitigates CSRF.

</details>

**Q22.** A security tester visits a login page, notes pre-login cookie `sid=TEST123`, signs in, and observes the server keeps `sid=TEST123` unchanged. Which vulnerability and primary fix apply?
- A) HTTP smuggling; enforce strict Content-Length header parsing
- B) Session sidejacking; switch wireless links from WPA2 to WPA3
- C) Session fixation; regenerate a fresh CSPRNG session ID at login
- D) Cross-site scripting; append X-Content-Type-Options nosniff

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Reusing a pre-authentication token enables session fixation; rotating to a fresh unpredictable ID on privilege change breaks the reuse.

</details>

**Q23.** An infostealer exfiltrates an employee's signed-in browser cookies (`203.0.113.15`), bypassing both password and MFA prompts. Which **TWO** controls best limit post-theft reuse?
- A) Clearing local DNS caches paired with hiding server version banners
- B) Renaming browser bookmarks paired with shorter password expiration cycles
- C) Client-side Base64 cookie encoding paired with static IP whitelisting
- D) Immediate server-side token revocation paired with DPoP/device binding

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Server-side revocation invalidates stolen tokens immediately, while device-bound proofs (DPoP) and CAE block replay from unauthorized endpoints.

</details>

**Q24.** Which JSON Web Token (JWT) defect allows an untrusted client to forge role claims without knowing the server's signing secret?
- A) Validating asymmetric RS256 signatures against pinned public keys
- B) Accepting unsigned alg:none headers or guessable HMAC signing secrets
- C) Checking strict iss and aud claim values on every API request
- D) Enforcing short exp lifetimes with synchronized NTP clocks

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Honoring alg:none or weak shared secrets lets callers tamper with payload claims and bypass server signature verification.

</details>

**Q25.** An AI-driven UEBA platform flags a service account authenticating from an anomalous ASN at 03:00 and downloading 10× its normal database volume, then automatically suspends its session. What defensive strategy is demonstrated?
- A) Behavioral anomaly detection paired with automated response
- B) Physical network segmentation using unmanaged Layer 2 hubs
- C) Signature-based perimeter filtering against known packet hashes
- D) Manual offline log archival reviewed during annual compliance

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** UEBA models normal entity behavior to detect compromised credentials and trigger automated containment, shrinking attacker dwell time.

</details>

**Q26.** Which network control sits inline on the traffic path and actively drops frames violating policy rather than merely raising passive alerts?
- A) Intrusion Prevention System (IPS)
- B) Passive SPAN-connected NIDS sensor
- C) Offline syslog retention collector
- D) Read-only recursive DNS forwarder

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** An IPS operates inline to block policy-violating packets in real time, whereas a passive IDS only observes copied traffic and alerts.

</details>

**Q27.** Review this firewall deployment:
```text
[Internet] -> [Outer Firewall] -> [DMZ: Web, Mail] -> [Inner Firewall] -> [Internal LAN]
```
Which perimeter architecture is illustrated?
- A) Transparent Layer 2 bridge with no ACLs
- B) Screened subnet (three-tier DMZ architecture)
- C) Unsegmented dual-homed consumer gateway
- D) Single-homed bastion host on a flat subnet

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Placing public-facing services between outer and inner firewalls isolates compromises in a screened subnet (DMZ) away from internal assets.

</details>

**Q28.** An IPS produces zero alerts while real unauthorized data exfiltration traverses an uninspected encrypted tunnel. How is that outcome classified?
- A) True negative (benign traffic passed silently)
- B) True positive (genuine threat accurately flagged)
- C) False positive (benign activity flagged wrongly)
- D) False negative (missed genuine threat activity)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** A false negative occurs when a real malicious event goes undetected, often caused by encrypted blind spots or evasion.

</details>

**Q29.** How do blue teams defend reliably against fragmentation-based IDS evasion?
- A) Dropping all TCP sessions using port numbers above 1024 globally
- B) Stateful packet reassembly and normalization before signature inspection
- C) Disabling firewall connection-tracking timers during busy hours
- D) Logging only packet headers while ignoring reassembled payloads

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Reassembling and normalizing fragmented packets inline ensures sensors inspect the exact stream the destination host processes.

</details>

**Q30.** Why is an isolated low-interaction honeypot safer than a high-interaction real-OS decoy on an enterprise VLAN?
- A) Allows unrestricted outbound lateral connections to core domain hosts
- B) Replaces host patching schedules across adjacent production servers
- C) Emulates limited service banners, curbing full-OS compromise and pivot risk
- D) Stores live production databases to attract higher-value adversaries

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Low-interaction honeypots simulate protocol responses without exposing a full OS kernel, reducing the risk of attacker pivoting.

</details>

---

## Section 2 — Reconnaissance Techniques (`Q31`–`Q51` | 21 Questions)

**Q31.** Review this Nmap scan output:
```text
$ nmap -Pn -sS -sV -p 22,80,445 192.0.2.40
PORT    STATE    SERVICE      VERSION
22/tcp  open     ssh          OpenSSH 9.6
80/tcp  closed   http
445/tcp filtered microsoft-ds
```
What does `filtered` on port `445` indicate?
- A) Packet filtering dropped probes silently, hiding open vs. closed status
- B) The SMB service actively completed a full three-way TCP handshake
- C) The host kernel returned a TCP RST confirming no listening process
- D) The remote server is completely powered off and unreachable on L3

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Filtered indicates silent drops or blocking ICMP errors from a firewall prevent Nmap from determining whether a service listens.

</details>

**Q32.** An analyst runs `nmap -sF 198.51.100.12` against a Linux server compliant with RFC 793. Port `22` gives no response and port `23` returns `RST`. How does Nmap classify both ports?
- A) 22 unfiltered, 23 open|filtered
- B) 22 open|filtered, 23 closed
- C) 22 open, 23 filtered
- D) 22 closed, 23 open

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Under RFC 793, closed ports answer unexpected FIN probes with RST, while open or firewall-dropped ports send no reply (open|filtered).

</details>

**Q33.** Why does an RFC 793 `FIN`/`NULL`/`XMAS` scan fail to distinguish open from closed ports on default Microsoft Windows hosts?
- A) Windows responds with SYN-ACK packets whenever unexpected FIN flags arrive
- B) Windows networking stacks expose application services exclusively over UDP
- C) Windows kernels reject every inbound TCP flag except ICMP Echo Requests
- D) Windows sends RST for both open and closed ports, reporting reachable ports closed

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Windows deviates from RFC 793 by replying RST to unexpected FIN/NULL/XMAS probes regardless of port state, skewing results to closed.

</details>

**Q34.** Which Nmap scan flag maps firewall rulesets (`filtered` vs. `unfiltered`) rather than determining `open` vs. `closed` ports?
- A) -sT (TCP Connect scan)
- B) -sn (Host discovery sweep)
- C) -sU (UDP service scan)
- D) -sA (TCP ACK scan)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** ACK probes elicit RST on unfiltered ports and silence on stateful firewalls, mapping filtering policies instead of listening services.

</details>

**Q35.** Which Nmap port state is unique to the Idle/Zombie scan (`-sI`)?
- A) open|filtered
- B) syn-received
- C) closed|filtered
- D) unfiltered

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** When a zombie host's IP ID fails to increment cleanly, Nmap cannot distinguish a closed target port from a filtered one.

</details>

**Q36.** Examine this ping diagnostic line:
```text
64 bytes from 203.0.113.20: icmp_seq=1 ttl=57 time=14.2 ms
```
Assuming standard defaults and ~7 router hops, which OS family is most likely?
- A) Legacy Solaris host (initial TTL 254)
- B) Linux / Unix / macOS (initial TTL 64)
- C) Network router OS (initial TTL 255)
- D) Microsoft Windows (initial TTL 128)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Subtracting roughly 7 hops from an initial TTL of 64 lands at 57, consistent with Linux, Unix, and macOS defaults.

</details>

**Q37.** Which Nmap timing template balances fast scanning on reliable internal lab links without the severe packet-drop risk of `-T5`?
- A) -T1 (Sneaky)
- B) -T0 (Paranoid)
- C) -T4 (Aggressive)
- D) -T2 (Polite)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Aggressive (-T4) assumes a fast reliable network while retaining safer congestion safeguards than Insane (-T5).

</details>

**Q38.** Why does `nmap -sT` leave noisier traces in application logs than `-sS`?
- A) -sT wraps every discovery probe inside verbose TLS negotiation frames
- B) -sT finishes the full TCP 3-way handshake, creating logged connections
- C) -sT disables source-port randomization across the operating system
- D) -sT broadcasts ARP packets across every routed subnet simultaneously

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** TCP Connect (-sT) completes full handshakes accepted by applications, whereas half-open SYN scans (-sS) tear down before establishment.

</details>

**Q39.** Which passive reconnaissance source reveals subdomains issued TLS certificates without sending a single packet to the target?
- A) Certificate Transparency logs (e.g., crt.sh)
- B) SMTP VRFY mail-relay interrogation
- C) Active SMB anonymous share enumeration
- D) Direct Nmap -sV banner-grabbing scans

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Public Certificate Transparency logs archive issued TLS certificates, exposing subdomains purely through third-party passive lookups.

</details>

**Q40.** Inspect this `dig` output snippet:
```text
example.com.   3600  IN  TXT  "v=spf1 ip4:198.51.100.0/24 -all"
example.com.   3600  IN  CAA  0 issue "letsencrypt.org"
```
What does the `CAA` record enforce?
- A) Maps public IPv4 blocks back to authoritative reverse DNS hostnames
- B) Publishes DNSSEC signing keys used to verify zone integrity records
- C) Directs receiving mail servers to quarantine unaligned SPF messages
- D) Limits which Certificate Authorities may issue TLS certificates for the domain

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Certification Authority Authorization (CAA) restricts authorized certificate issuers for a domain, reducing mis-issuance risk.

</details>

**Q41.** Which DNS record type handles reverse lookups mapping an IP address back to a hostname?
- A) PTR
- B) SOA
- C) SRV
- D) MX

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Pointer (PTR) records reside in in-addr.arpa and ip6.arpa zones to resolve IP addresses back to domain names.

</details>

**Q42.** Which Google Dork query limits search hits exclusively to PDF documents hosted under `example.org`?
- A) site:example.org filetype:pdf
- B) cache:example.org type:pdf
- C) domain:example.org ext:txt
- D) link:example.org inurl:doc

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Combining site: with filetype: narrows search-engine indexing strictly to PDF files on the specified domain.

</details>

**Q43.** Inspect this traceroute snippet:
```text
1  192.0.2.1      1.2 ms
2  198.51.100.1   8.4 ms
3  203.0.113.10  19.7 ms
```
Which message do intermediate routers return when an incrementing probe's TTL reaches `0`?
- A) TCP RST/ACK reset segment
- B) ICMP Type 0 (Echo Reply)
- C) ICMP Type 8 (Echo Request)
- D) ICMP Type 11 (Time Exceeded)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Routers decrement TTL per hop and drop packets hitting zero while sending back ICMP Type 11, revealing each hop along the path.

</details>

**Q44.** An analyst uses an AI-assisted OSINT platform to correlate job postings, public code repos, and WHOIS ASN data to map a target's cloud tech stack passively. Which **TWO** governance/technical rules still apply?
- A) Send active SNMP walks automatically and post raw drafts publicly
- B) Upload confidential client findings into public consumer chat models
- C) Ignore source attribution completely and trust unverified inferences
- D) Verify AI summaries for hallucinations and keep collection within scope

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** AI accelerates OSINT synthesis but can hallucinate assets or leak data; analysts must verify outputs and stay strictly within authorized scope.

</details>

**Q45.** Why should public `robots.txt` files never list sensitive administrative URLs?
- A) Listed entries automatically disable role-based access control checks
- B) Browsers bypass TLS certificate validation for disallowed directories
- C) Search bots skip listed paths, yet OSINT scanners read robots.txt directly
- D) Web servers publish listed credentials inside HTTP response headers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** robots.txt is only a polite crawler hint; sensitive endpoints require proper authentication rather than public path listing.

</details>

**Q46.** Review this SNMP audit finding:
```text
Host: 192.0.2.33  Port: 161/udp  Version: SNMPv2c  Community: "public"
Result: Full interface list, routing table, and OS uptime enumerated
```
Which remediation resolves both credential weakness and cleartext exposure?
- A) Change transport polling to HTTP while retaining default read strings
- B) Migrate to SNMPv3 authPriv with AES encryption and restrict source ACLs
- C) Disable SSH management interfaces and keep legacy SNMPv1 polling active
- D) Rename the SNMPv2c community string while leaving UDP 161 open widely

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** SNMPv1/v2c transmit weak community strings in plaintext; SNMPv3 authPriv enforces authentication and encrypted telemetry.

</details>

**Q47.** Which protocol and port combination is exposed when an external host permits unauthenticated DNS zone transfers (`AXFR`), and what is the primary fix?
- A) UDP 161; rotate public community strings quarterly on all routers
- B) UDP 123; disable client synchronization using monlist query filters
- C) TCP 53; restrict allow-transfer to authorized secondaries signed with TSIG
- D) TCP 25; disable relay banners and require TLS client certificates

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Zone transfers run over TCP port 53; allow-transfer IP restrictions combined with TSIG authentication stop full-zone disclosure.

</details>

**Q48.** Which **TWO** SMB hardening measures defend Windows file-sharing endpoints (`TCP 445`) against legacy enumeration and downgrade risks?
- A) Permit guest read access and remove local workstation firewall rules
- B) Enable anonymous IPC$ shares and open NetBIOS port 139 publicly
- C) Disable SMBv1 and enforce SMB signing with blocked perimeter port 445
- D) Downgrade Kerberos authentication to unencrypted LAN Manager hashes

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Removing SMBv1, blocking anonymous sessions, requiring SMB signing, and filtering TCP 445 at the edge eliminate core SMB exposures.

</details>

**Q49.** Which legacy NTP query (`UDP 123`) leaks hundreds of recent client IPs and enables severe amplification risk?
- A) Standard stratum time sync request packet
- B) Legacy monlist (disabled via disable monitor)
- C) Symmetric key NTP authentication exchange
- D) DNSSEC automated trust-anchor rollover

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Disabling the deprecated monlist command stops both client-IP enumeration and massive UDP reflection ratios on NTP servers.

</details>

**Q50.** Which legacy SMTP commands permit direct account enumeration when left enabled on mail relays (`TCP 25`)?
- A) VRFY and EXPN (plus verbose RCPT TO replies)
- B) STARTTLS and AUTH negotiation extensions
- C) SHOWMOUNT and RPCINFO directory queries
- D) TRACE and OPTIONS web server verbs

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** VRFY and EXPN expose mailbox existence directly; hardening disables them and standardizes RCPT TO error handling.

</details>

**Q51.** Review this Linux NFS audit result:
```text
Export list for 198.51.100.45:
/srv/shared  *
```
What risk exists and how should `/etc/exports` be hardened?
- A) Wildcard * allows any host to mount; scope IPs and enforce root_squash
- B) Shares remain hidden over IPv4; add anonymous read access for guests
- C) Wildcard * blocks authorized users; grant rw with no_root_squash widely
- D) NFS exports ignore firewall ACLs; bind traffic to UDP 161 instead

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Wildcard exports expose data to any reachable host; restricting allowed subnets and enabling root_squash enforce least privilege.

</details>

---

## Section 3 — System Hacking Phases & Attack Techniques (`Q52`–`Q70` | 19 Questions)

**Q52.** Review this vulnerability scanner summary for an internal web host (`192.0.2.60`):
```text
Scan Type:   Unauthenticated external probe
Findings:    1 banner issue (Low)
Local Check: 14 outdated OS libraries missed
```
Why did the scan miss `14` vulnerable packages?
- A) Unauthenticated probes cannot read local package lists, causing false negatives
- B) Banner checks replace the need for inspecting installed kernel versions
- C) Credentialed scans disable port discovery and skip patch evaluation
- D) External TCP scans automatically suppress high-severity library findings

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Authenticated scanning inspects exact installed package versions via least-privilege read access, sharply reducing false negatives.

</details>

**Q53.** Which metric group inside CVSS captures intrinsic properties of a flaw that remain unchanged across time and environments?
- A) Base metrics
- B) Environmental metrics
- C) Threat / Temporal metrics
- D) Asset inventory tags

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Base metrics describe inherent flaw characteristics such as access complexity and CIA impact, independent of time or local controls.

</details>

**Q54.** Which scoring combination delivers the strongest risk-based patch prioritization instead of sorting solely by raw CVSS severity?
- A) CVSS paired with EPSS probability, CISA KEV status, and asset criticality
- B) Patching only low-impact cosmetic bugs before internet-facing flaws
- C) Alphabetical CVE identifiers sorted by initial disclosure calendar year
- D) Host naming conventions paired with physical datacenter rack locations

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Combining technical severity with exploit probability (EPSS), active-exploitation lists (KEV), and business criticality focuses remediation.

</details>

**Q55.** An AI-assisted triage platform clusters thousands of scanner alerts, deduplicates redundant findings, and ranks internet-exposed services with active exploits first. Which **TWO** checks remain essential?
- A) Assume zero false negatives and turn off credentialed baseline scans
- B) Validate critical AI rankings manually and confirm compensating controls
- C) Disable SIEM correlation and rely exclusively on raw vendor severity
- D) Auto-delete unresolved alerts and bypass change-management windows

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** AI accelerates alert prioritization, but human validation and compensating-control checks guard against mis-ranked or hallucinated guidance.

</details>

**Q56.** What is the key difference between a Vulnerability Assessment (VA) and a Penetration Test (PT)?
- A) VA catalogs and ranks flaws without exploiting; PT validates impact under scope
- B) VA requires signed authorization contracts; PT runs informally without scope
- C) VA targets live production uptime actively; PT inspects static backup tapes
- D) VA checks cryptographic keys exclusively; PT scans wireless channels only

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Vulnerability assessments measure breadth of exposure safely, whereas penetration tests validate real exploitability and attack paths within agreed scope.

</details>

**Q57.** Which CVSS numeric range corresponds to Critical severity?
- A) 7.0 – 8.9
- B) 0.1 – 3.9
- C) 4.0 – 6.9
- D) 9.0 – 10.0

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** CVSS maps 9.0–10.0 to Critical, 7.0–8.9 to High, 4.0–6.9 to Medium, and 0.1–3.9 to Low.

</details>

**Q58.** What is the correct order of the four classic CEH System Hacking phases?
- A) Escalating Privileges -> Clearing Logs -> Maintaining Access -> Gaining Access
- B) Maintaining Access -> Gaining Access -> Escalating Privileges -> Clearing Logs
- C) Gaining Access -> Escalating Privileges -> Maintaining Access -> Clearing Logs
- D) Clearing Logs -> Gaining Access -> Escalating Privileges -> Maintaining Access

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** System hacking progresses sequentially from initial entry to privilege elevation, persistence, and anti-forensics.

</details>

**Q59.** A defender reviews login telemetry showing one common password attempted across `1,200` distinct usernames over two hours. Which attack is this?
- A) Online dictionary burst
- B) Credential stuffing
- C) Rainbow table lookup
- D) Password spraying

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Password spraying tries one or two common passwords across many accounts to stay below per-account lockout thresholds.

</details>

**Q60.** Which attack replays already-leaked `email:password` pairs gathered from unrelated third-party breaches against a target portal?
- A) Kerberoasting sweep
- B) Credential stuffing
- C) Password spraying
- D) Hybrid brute forcing

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Credential stuffing exploits password reuse across websites by testing breached username-password pairs automatically.

</details>

**Q61.** Why do unique per-user random cryptographic salts neutralize precomputed rainbow tables?
- A) Salts convert one-way hashes into reversible Base64 encoding formats
- B) Identical passwords produce distinct digests, breaking shared lookup chains
- C) Salts allow servers to skip TLS encryption during credential transport
- D) Salts compress variable passwords into short four-byte checksum strings

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Per-user random salts force separate computation per account, invalidating precomputed hash chains across databases.

</details>

**Q62.** Which Active Directory service account type rotates long complex passwords automatically to neutralize offline Kerberoasting cracking?
- A) Shared domain account with non-expiring secret
- B) Group Managed Service Account (gMSA)
- C) Disabled pre-authentication standard user
- D) Default built-in local guest profile

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** gMSAs automate long random password generation and rotation, making offline service-ticket cracking infeasible.

</details>

**Q63.** Which **THREE** modern memory protections work together to mitigate classic stack-based buffer overflows?
- A) Open directory listings, wildcard CORS rules, and disabled firewalls
- B) Plaintext FTP banners, Telnet terminals, and static WEP keys
- C) Stack Canaries, DEP/NX non-executable memory, and ASLR randomization
- D) Unsalted MD5 hashes, Base64 text encoding, and AES-ECB mode

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Canaries detect stack tampering, DEP/NX blocks execution of injected data pages, and ASLR randomizes predictable memory addresses.

</details>

**Q64.** A standard user abuses a misconfigured privilege check to gain local Administrator rights on a workstation. Which escalation type occurred?
- A) Vertical privilege escalation
- B) Horizontal privilege escalation
- C) External DNS zone enumeration
- D) Passive metadata reconnaissance

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Moving from a lower-privileged role to a higher-privileged role on the same host defines vertical privilege escalation.

</details>

**Q65.** Why do blue teams immediately forward OS security logs off-host to immutable WORM SIEM storage?
- A) Reduces disk encryption overhead on legacy branch office workstations
- B) Eliminates the requirement for multi-factor authentication on endpoints
- C) Prevents local tampering or log clearing from erasing forensic timelines
- D) Replaces scheduled vulnerability patching across critical application tiers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Off-host immutable retention preserves audit integrity even if an attacker acquires administrator control and alters local logs.

</details>

**Q66.** What is the defining trait separating a worm from a virus and a Trojan?
- A) A virus runs natively in hardware firmware without attaching to files
- B) A Trojan self-replicates automatically across disconnected LAN switches
- C) A worm disguises itself strictly as a signed operating-system updater
- D) A worm self-propagates over networks without a host file or user click

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Worms spread autonomously over network services, viruses require host files/triggers, and Trojans rely on user deception.

</details>

**Q67.** An analyst examines a suspicious binary's hashes, PE headers, imports, strings, and Shannon entropy (`7.92 / 8.0`) without executing it. Which phase and entropy signal apply?
- A) Network sniffing; high entropy indicates duplicate Layer 2 ARP frames
- B) Static analysis; near-8.0 entropy signals probable packing or encryption
- C) Dynamic sandboxing; high entropy confirms uncompressed plain text strings
- D) Behavioral monitoring; entropy measures outbound C2 beacon frequency

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Static triage inspects file metadata without running code; Shannon entropy near 8.0 commonly indicates packed or encrypted sections.

</details>

**Q68.** How does metamorphic malware differ from polymorphic malware?
- A) Polymorphic uses static signatures forever; metamorphic skips memory execution
- B) Metamorphic executes solely inside browser caches; polymorphic targets BIOS
- C) Polymorphic modifies source code compilers; metamorphic alters DNS headers
- D) Metamorphic rewrites internal logic per generation; polymorphic wraps stable code

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Polymorphic variants keep the core body encrypted under shifting stubs, whereas metamorphic engines rewrite the actual instruction structure.

</details>

**Q69.** A sample mutates binary feature vectors using an adversarial ML loop to bypass static signature scanners, while running in memory via legitimate OS binaries (`LOLBins`). Which **TWO** defenses detect it best?
- A) Longer desktop passwords paired with weekly wallpaper rotation checks
- B) Renaming system utilities paired with relaxed outbound egress rules
- C) Behavioral EDR telemetry paired with strict application allowlisting
- D) Static file-hash blocklists paired with disabled command-line logging

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Adversarial evasion and fileless LOLBin execution defeat static hashes; behavioral monitoring and allowlisting catch abnormal process lineage.

</details>

**Q70.** Which backup strategy protects best against modern double-extortion ransomware?
- A) 3-2-1-1-0 with an immutable air-gapped copy tested for zero errors
- B) Single local mirror drive attached permanently to the domain server
- C) Nightly backups synced to an always-mounted writable network share
- D) Renaming backup folders periodically while sharing admin credentials

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Immutable or offline air-gapped copies validated through restore drills stop ransomware from encrypting recovery points alongside live data.

</details>

---

## Section 4 — Web Application Hacking (`Q71`–`Q88` | 18 Questions)

**Q71.** Review this HTTP exchange from an authorized audit:
```http
GET /api/v2/invoices/1042 HTTP/1.1
Host: app.example
Authorization: Bearer <user_A_token>
-> 200 OK { "owner": "user_B", "amount": 9420.00 }
```
Which vulnerability class is demonstrated?
- A) Server-Side Request Forgery against cloud metadata
- B) Broken Object Level Authorization (IDOR / BOLA)
- C) Cross-Site Request Forgery on form submissions
- D) HTTP Request Smuggling across reverse proxies

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Returning another customer's invoice by changing an identifier without checking ownership reflects Broken Object Level Authorization (IDOR/BOLA).

</details>

**Q72.** Review this web server response header snippet:
```http
HTTP/1.1 200 OK
Server: Apache/2.4.49 (Ubuntu)
X-Powered-By: PHP/8.1.2
```
What is the balanced hardening approach?
- A) Disable HTTP status codes on public responses to hide app health
- B) Minimize verbose version banners and keep underlying software patched
- C) Append custom debug headers exposing exact internal build paths
- D) Mask server banners while deferring supported security updates

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Suppressing version banners reduces passive fingerprinting, but timely patching remains the primary control eliminating real flaws.

</details>

**Q73.** What does HTTP `403 Forbidden` mean compared to HTTP `401 Unauthorized`?
- A) 401 denies valid admin privileges; 403 requests fresh DNS resolution
- B) 403 indicates missing server RAM; 401 denotes permanent page redirects
- C) 403 denies an authenticated caller; 401 signals missing or invalid auth
- D) 403 signals expired TLS certs; 401 confirms successful token refresh

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** HTTP 401 covers failed or absent authentication, while 403 refuses access even after identity has been established.

</details>

**Q74.** A reverse proxy parses `Content-Length` while the backend server parses `Transfer-Encoding: chunked` on the same request stream. Which vulnerability and primary fix apply?
- A) Stored XSS injection; add HttpOnly attributes to response cookies
- B) HTTP Request Smuggling (CL.TE); normalize framing or use end-to-end HTTP/2
- C) Cache poisoning; extend public CDN object expiration times widely
- D) Clickjacking framing; enforce X-Frame-Options DENY on public pages

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Disagreement over request length boundaries enables smuggling; uniform parsing and end-to-end HTTP/2 remove framing ambiguity.

</details>

**Q75.** An Apache document root inadvertently contains `.git/` and `config.php.bak`. What is the primary exposure risk?
- A) Silent redirection of outbound DNS queries to external resolvers
- B) Automatic downgrade of production TLS cipher suites to legacy SSLv3
- C) Direct HTTP download of source history and stored configuration secrets
- D) Unintended browser blocking of legitimate stylesheet rendering

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Exposing VCS metadata or backup files in web roots lets callers retrieve application code, commit history, and hardcoded credentials.

</details>

**Q76.** An enterprise customer-support chatbot wraps untrusted webpage text directly into its system context, and hidden instructions redirect the assistant to reveal backend API details. Which OWASP LLM risk applies?
- A) Unencrypted SMTP relay spoofing
- B) Model weight quantization drift
- C) Static buffer boundary corruption
- D) Indirect prompt injection

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Indirect prompt injection embeds untrusted instructions inside external data processed by an LLM, overriding developer system boundaries.

</details>

**Q77.** A user submits untrusted text into a public review comment that is persisted in the database and executes script code inside every visitor's browser. Which XSS variant is this?
- A) Reflected (non-persistent) XSS
- B) DOM-only URL fragment reflection
- C) Self-XSS social engineering lure
- D) Stored (persistent) XSS

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Stored XSS persists untrusted content server-side so it executes repeatedly in the browsers of subsequent viewers.

</details>

**Q78.** Which **TWO** controls form the strongest primary defense against Cross-Site Scripting (XSS)?
- A) Client-side length checks paired with disabled TLS compression flags
- B) Switching relational DB engines paired with hiding server port numbers
- C) Context-aware output encoding paired with a strict Content Security Policy
- D) Removing SameSite attributes paired with verbose stack-trace pages

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Context-aware output encoding neutralizes interpreted markup, while strict CSP limits script execution sources as defense in depth.

</details>

**Q79.** A logged-in victim visits an unrelated website whose hidden form automatically submits a transfer request using ambient session cookies. Which vulnerability and defense apply?
- A) CSRF; enforce unpredictable synchronizer tokens plus SameSite cookies
- B) LFI; canonicalize file paths against an explicit allowlist
- C) SSRF; configure egress allowlists plus IMDSv2 hop limits
- D) IDOR; check record ownership strictly on every REST endpoint

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** CSRF abuses ambient browser credentials across origins; anti-CSRF tokens and SameSite cookies prevent unauthorized forged submissions.

</details>

**Q80.** Inspect this backend fetch preview request inside a cloud app (`198.51.100.40`):
```http
POST /api/fetch-preview HTTP/1.1
Content-Type: application/json

{"url": "http://169.254.169.254/latest/meta-data/"}
```
Which vulnerability class and cloud defense pair apply?
- A) Clickjacking; emit CSP frame-ancestors none on portal responses
- B) CSRF; add random form tokens and enforce SameSite Strict cookies
- C) XSS; HTML-encode query strings prior to rendering error banners
- D) SSRF; enforce outbound allowlists and require IMDSv2 session tokens

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Server-side fetching of internal metadata endpoints defines SSRF; egress allowlists and IMDSv2 block unauthenticated metadata reads.

</details>

**Q81.** Which HTTP header blocks unauthorized third-party sites from embedding a banking portal inside a transparent overlay frame?
- A) X-Content-Type-Options: nosniff
- B) Access-Control-Allow-Origin: https://app.example
- C) X-Frame-Options: DENY (or CSP frame-ancestors 'none')
- D) Strict-Transport-Security: max-age=31536000

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** frame-ancestors and X-Frame-Options prevent unauthorized cross-origin framing used in clickjacking attacks.

</details>

**Q82.** A web app passes unvalidated LLM output directly into an HTML DOM renderer and backend shell helper. Which OWASP LLM risk and fix apply?
- A) Insecure output handling; encode, validate, and parameterize model outputs
- B) Model denial of service; increase GPU memory limits indefinitely
- C) Supply-chain drift; disable HTTPS certificate validation on workers
- D) Training data leakage; encrypt static training archives with AES-ECB

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** LLM output must be treated as untrusted input—sanitized, encoded, and parameterized before reaching browsers, databases, or OS interpreters.

</details>

**Q83.** During a knowledge-base poisoning audit, an attacker uploads subtly corrupted public wiki articles to skew a RAG chatbot's answers toward malicious links. Which **TWO** safeguards mitigate this risk?
- A) Source provenance verification paired with human curation before indexing
- B) Skipping authentication on uploads paired with anonymous admin portals
- C) Removing output encoding paired with expanding context-window lengths
- D) Enabling unrestricted write APIs paired with disabling audit logging

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Verifying document provenance, access controls, and moderation prior to RAG ingestion mitigates data poisoning and misinformation injection.

</details>

**Q84.** Which security testing approach inspects live running web endpoints externally (black-box) rather than parsing static source code?
- A) SAST (Static Application Security Testing)
- B) SBOM (Software Bill of Materials audit)
- C) SCA (Software Composition Analysis)
- D) DAST (Dynamic Application Security Testing)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** DAST evaluates running applications over HTTP to expose runtime misconfigurations, while SAST inspects static source code.

</details>

**Q85.** During an authorized conceptual SQLi audit, zero error text and identical page HTML return, yet response timing shifts measurably under conditional database checks. Which category is described?
- A) Error-based in-band SQLi
- B) Time-based blind (inferential) SQLi
- C) Out-of-band DNS callback SQLi
- D) UNION-based in-band SQLi

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Time-based inferential SQLi reveals boolean conditions solely through observable response delays when visible output stays identical.

</details>

**Q86.** What is the single primary remediation for SQL Injection across relational database stacks?
- A) Client-side JavaScript filters stripping punctuation before submission
- B) Rebinding the database service listener from default port 3306 to 3307
- C) Suppressing database exception banners behind generic HTTP 200 pages
- D) Parameterized queries separating SQL structure from bound data values

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Prepared statements bind inputs strictly as literal parameters so user-supplied data cannot alter executable SQL syntax.

</details>

**Q87.** A developer needs user-selected dynamic `ORDER BY` column sorting. Since placeholders cannot bind SQL identifiers, which approach is safest?
- A) Escape single quotes client-side before sending the sort parameter
- B) Validate requested column names strictly against a server-side allowlist
- C) Encode column names in Base64 and decode inside concatenated queries
- D) Elevate the web database account to read-write administrator scope

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Mapping user selections through a fixed server-side allowlist guarantees only pre-approved column identifiers enter the query.

</details>

**Q88.** Which defense directly breaks out-of-band (OOB) DNS or HTTP SQLi callbacks originating from a database server?
- A) Rotate web server session cookie names every fifteen minutes
- B) Enable verbose query error pages for internal QA staff only
- C) Encrypt web-to-browser traffic with TLS 1.3 and long HSTS headers
- D) Block unnecessary outbound internet egress from the database subnet

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Database tiers rarely require outbound internet connectivity; restrictive egress rules prevent external callback channels.

</details>

---

## Section 5 — Mobile Platform, IoT, and OT Hacking (`Q89`–`Q100` | 12 Questions)

**Q89.** Inspect this excerpt from an Android `AndroidManifest.xml`:
```xml
<provider
    android:name=".PatientRecords"
    android:authorities="com.clinic.records"
    android:exported="true" />
```
What exposure exists without a permission check?
- A) External DNS resolvers gain read access to clinic domain zone records
- B) TLS certificate pinning fails silently on all modern Android builds
- C) Co-installed apps can query PatientRecords; set exported false or add permissions
- D) The app cannot render user interface layouts in dark-mode themes

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Leaving a content provider exported without signature or explicit permissions lets other apps on the device read or alter its data.

</details>

**Q90.** Which dedicated Apple chip isolates cryptographic keys and biometric templates on modern iOS devices?
- A) Secure Enclave Processor (SEP)
- B) Application sandbox container daemon
- C) Baseband cellular modem controller
- D) Encrypted iCloud backup key escrow

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Apple's Secure Enclave keeps sensitive keys and biometrics isolated in dedicated hardware separated from the main OS processor.

</details>

**Q91.** Why is storing a cloud secret key inside an Android APK's `strings.xml` (even Base64-encoded) unsafe?
- A) HTTPS proxies decrypt and broadcast strings.xml files on every launch
- B) Client binaries decompile cleanly; privileged secrets belong on backends
- C) App-store signing strips XML resources automatically at download time
- D) Android runtimes reject Base64 characters during package installation

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Reversing tools recover hardcoded client secrets trivially regardless of encoding; sensitive credentials must stay server-side.

</details>

**Q92.** Which control protects employee-owned BYOD phones by wiping only corporate email and work containers during offboarding?
- A) Disabling biometric screen locks on work apps
- B) MAM (Mobile Application Management) selective wipe
- C) Shared corporate Apple or Google account sign-in
- D) Full factory-reset erase across personal storage

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** MAM containerizes corporate data so offboarding revokes work assets cleanly without touching an employee's personal files.

</details>

**Q93.** An attacker feeds synthesized deepfake video into a mobile banking app's selfie-onboarding KYC check to impersonate a customer. Which **TWO** defenses counter this best?
- A) Static screenshot comparison paired with disabled TLS pinning
- B) Extended session timeouts paired with verbose debug logging
- C) Active liveness detection paired with device attestation APIs
- D) Client-side resolution caps paired with SMS verification alone

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Liveness checks catch replayed or synthetic faces, while Play Integrity / App Attest verify requests originate from untampered hardware.

</details>

**Q94.** Which hardware-backed Android mechanism replaces plaintext `SharedPreferences` for storing sensitive encryption keys?
- A) Android Keystore / StrongBox (TEE)
- B) Unfiltered system logcat buffers
- C) World-readable external SD storage
- D) Hardcoded BuildConfig string constants

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Android Keystore (backed by TEE/StrongBox) protects cryptographic keys against direct extraction from app data files.

</details>

**Q95.** Which IoT messaging protocol defaults to `TCP 1883` unencrypted and `TCP 8883` over TLS?
- A) DNP3
- B) BACnet/IP
- C) Modbus TCP
- D) MQTT

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** MQTT runs unencrypted on TCP 1883 by default and requires TLS on TCP 8883 (MQTTS) plus authentication to protect telemetry.

</details>

**Q96.** An operator deploys edge-AI anomaly detection directly onto a factory passive SPAN feed to detect abnormal PLC command sequences without polling controllers actively. What core OT advantage does this preserve?
- A) Elimination of physical segmentation between IT and OT switches
- B) Direct cloud internet browsing enabled inside Level 0 sensors
- C) Zero active probe disruption while maintaining Availability and Safety
- D) Automatic firmware patching of legacy PLCs during live production

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Passive OT monitoring identifies anomalous industrial traffic without risking controller hangs caused by active network scans.

</details>

**Q97.** Which embedded hardware debug interfaces should be disabled or fused off on production IoT circuit boards?
- A) DNSSEC validation keys and DMARC TXT records
- B) TLS 1.3 cipher negotiation and HSTS preloading
- C) Encrypted SSH key logins and WPA3 SAE radios
- D) UART serial consoles and JTAG / SWD debug headers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Unprotected UART, JTAG, and SWD pins allow direct console access, firmware dumping, and runtime debugging on physical devices.

</details>

**Q98.** In the Purdue Model, what resides at Level `3.5` separating Enterprise IT (`Level 4`) from Site Operations (`Level 3`)?
- A) Physical actuators, valves, and motor drives (Level 0)
- B) Public SaaS marketing portals and customer wikis (Level 5)
- C) Industrial DMZ (IDMZ) with jump hosts and patch relays
- D) Basic programmable logic controllers and relays (Level 1)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Level 3.5 forms the Industrial DMZ mediating controlled data exchanges so enterprise IT cannot reach operational controllers directly.

</details>

**Q99.** Which industrial protocol (`TCP 502`) lacks built-in authentication or encryption, compared to which modern authenticated replacement (`TCP 4840`)?
- A) BACnet (47808) vs. TFTP (69)
- B) Modbus TCP (502) vs. OPC UA (4840)
- C) FTP (21) vs. SNMPv1 (161)
- D) MQTT (1883) vs. Telnet (23)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Legacy Modbus TCP carries unauthenticated plaintext commands, whereas OPC UA supports authentication, signing, and encryption.

</details>

**Q100.** Why must OT engineers pair passive monitoring with unidirectional data diodes instead of aggressive active vulnerability scanning?
- A) Safety controllers disregard uptime and tolerate frequent reboots
- B) Data diodes provide unrestricted bidirectional internet browsing
- C) OT favors Availability and Safety; active probes stall legacy PLCs
- D) Industrial PLCs operate exclusively on unencrypted 60 GHz Wi-Fi

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Cyber-physical safety prioritizes uptime (AIC); active scans can disrupt sensitive controllers, while diodes enforce one-way export physically.

</details>

---

## Section 6 — Information Security & Ethical Hacking Overview (`Q101`–`Q107` | 7 Questions)

**Q101.** A tester holding a signed Statement of Work strictly for `203.0.113.10–203.0.113.40` notices an intriguing host at `198.51.100.5`. What is the correct next action?
- A) Share the unlisted IP on a public research board for peer help
- B) Collect one directory listing solely to document exposure proof
- C) Stop touching 198.51.100.5 and notify the sponsor in writing
- D) Run a low-rate SYN scan to verify risk before filing a report

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Written authorization defines exact testing boundaries; probing out-of-scope assets violates Rules of Engagement and legal protections.

</details>

**Q102.** Which security property ensures a signer cannot falsely deny authorizing a digitally signed contract later?
- A) Data minimization
- B) Confidentiality
- C) Availability
- D) Non-repudiation

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Non-repudiation binds identity cryptographically to an action via digital signatures so origin cannot be credibly denied.

</details>

**Q103.** Under the AAA model, checking which rooms an authenticated employee's badge may enter represents which pillar?
- A) Authentication
- B) Accounting
- C) Attestation
- D) Authorization

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Authentication verifies identity, authorization enforces permitted actions, and accounting records auditable activity logs.

</details>

**Q104.** An organization authorizes its security team to feed internal pentest notes into an AI drafting tool. Which **TWO** governance guardrails are essential before adoption?
- A) Removing peer review paired with trusting invented CVE references
- B) Data-minimization/redaction rules paired with human accuracy verification
- C) Disabling client NDAs paired with sharing unredacted credential logs
- D) Using public free consumer tiers paired with auto-publishing drafts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** AI drafting introduces confidentiality leakage and hallucination risks; minimizing sensitive inputs and verifying facts protect engagements.

</details>

**Q105.** Calculate the Annualized Loss Expectancy (`ALE`) for a server worth `$100,000` (`AV`), where one incident damages `25%` (`EF = 0.25`) and occurs twice per year (`ARO = 2`).
- A) $50,000 (SLE $25,000 x ARO 2)
- B) $200,000 (AV $100,000 x ARO 2)
- C) $25,000 (SLE $25,000 x ARO 1)
- D) $100,000 (AV $100,000 x EF 1.0)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** SLE equals AV × EF ($25,000), and ALE multiplies SLE by ARO (2) to estimate $50,000 in expected annual loss.

</details>

**Q106.** Which NIST Cybersecurity Framework (CSF) 2.0 function was elevated as an overarching top-level pillar guiding strategy, policy, and supply-chain oversight?
- A) Protect
- B) Respond
- C) Govern
- D) Recover

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** CSF 2.0 added Govern as a sixth overarching function uniting cybersecurity strategy, policy, and third-party risk management.

</details>

**Q107.** Which intelligence-sharing standard pair represents the structured format language and transport protocol respectively?
- A) Syslog (format) and NetFlow (transport)
- B) STIX (format) and TAXII (transport)
- C) SNMP (format) and RADIUS (transport)
- D) SAML (format) and OAuth (transport)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** STIX structures machine-readable threat intelligence objects, while TAXII handles standardized encrypted exchange over HTTPS.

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
Which risk and remediation capability apply?
- A) Excessive wildcard admin privilege; right-size least privilege via CIEM
- B) Unencrypted TLS session negotiation; force HTTP/2 ALPN fallback
- C) Missing DNSSEC zone signing; enable automated key rollover
- D) Cross-origin framing exposure; add X-Frame-Options DENY headers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Wildcard Action and Resource permissions grant full administrative control; CIEM detects unused entitlements to enforce least privilege.

</details>

**Q109.** Review this Kubernetes Pod spec snippet:
```yaml
spec:
  containers:
    - name: web-worker
      image: nginx:1.27
      securityContext:
        privileged: true
```
What primary risk and policy guardrail apply?
- A) Wireless roaming drops; shift access points to non-overlapping channels
- B) High DNS query latency; migrate worker nodes to static host files
- C) Elevated container escape risk; enforce restricted Pod Security Standards
- D) Plaintext S3 bucket reads; rotate repository deployment webhooks

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Privileged containers expose broad host capabilities enabling node escape; admission policies (OPA/Kyverno, PSS) block them before scheduling.

</details>

**Q110.** Under the Shared Responsibility Model, who patches the guest operating system inside an IaaS virtual machine versus a SaaS application?
- A) Customer maintains physical racks in IaaS and SaaS equally
- B) Provider owns all customer data and IAM policies in IaaS
- C) Provider patches OS in IaaS; customer patches OS in SaaS
- D) Customer patches OS in IaaS; provider patches OS in SaaS

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** IaaS shifts OS patching to the customer while SaaS leaves OS management to the provider; data and IAM remain shared customer duties.

</details>

**Q111.** A team deploys an externally facing LLM inference API in the cloud. Which **TWO** controls best prevent abuse, cost exhaustion, and sensitive data leaks?
- A) Unauthenticated public endpoints paired with verbose prompt logging
- B) Static shared API keys paired with unlimited token context budgets
- C) Disabling TLS encryption paired with global anonymous write buckets
- D) Per-tenant rate limiting paired with PII redaction and RBAC policies

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Rate limits prevent resource/denial-of-wallet exhaustion, while RBAC and log redaction protect tenant data entering hosted LLM APIs.

</details>

**Q112.** Why should CI/CD workflows replace long-lived static cloud IAM keys with OpenID Connect (`OIDC`) federation?
- A) Removes the requirement for audit logging of deployment activity
- B) Eliminates TLS encryption overhead across build-pipeline webhooks
- C) Issues short-lived scoped tokens with zero permanent repo secrets
- D) Opens public bucket access automatically for faster image pulls

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** OIDC exchanges signed identity assertions for brief scoped cloud credentials, removing risky static access keys from CI repositories.

</details>

**Q113.** Why must Kubernetes `etcd` always be encrypted at rest and isolated from untrusted networks?
- A) etcd stores full cluster configuration state, RBAC rules, and Secrets
- B) etcd caches public static marketing assets and browser stylesheets
- C) etcd allocates guest Wi-Fi DHCP leases across branch office APs
- D) etcd manages local office printer queues and workstation fonts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Anyone with direct access to etcd can read cluster Secrets and alter workload definitions across the entire Kubernetes cluster.

</details>

---

## Section 8 — Cryptography (`Q114`–`Q119` | 6 Questions)

**Q114.** Inspect this `openssl` diagnostic output from a production web endpoint:
```text
Protocol  : TLSv1.3
Cipher    : TLS_AES_256_GCM_SHA384
Verify    : 0 (ok)
OCSP      : successful
```
Which assessment best summarizes this configuration?
- A) Strong TLS 1.3 AEAD cipher, forward secrecy, valid chain, OCSP Stapling
- B) Self-signed MD5 certificate failing modern browser trust checks
- C) Plaintext HTTP fallback exposing session cookies on untrusted links
- D) Deprecated SSLv3 negotiation using weak stream ciphers without PFS

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** TLS 1.3 enforces forward secrecy and AEAD ciphers like AES-256-GCM; Verify 0 and OCSP Stapling confirm valid, private revocation checks.

</details>

**Q115.** Alice sends Bob a private contract needing both confidentiality (only Bob reads it) and authenticity/integrity (proving Alice signed it). Which key sequence is correct?
- A) Encrypt body with SHA-256; sign digest with shared AES-ECB key
- B) Encode body with Base64; append an unsalted MD5 checksum digest
- C) Encrypt with Bob's public key (or hybrid AES key); sign with Alice's private key
- D) Encrypt with Alice's private key; sign hash with Bob's public key

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Public-key wrapping protects confidentiality for Bob alone, while Alice's private-key signature proves sender authenticity and integrity.

</details>

**Q116.** Why is `AES-ECB` flagged as insecure whenever encrypting structured files or repeated records?
- A) Identical plaintext blocks yield identical ciphertext, leaking patterns
- B) ECB forces 2048-bit asymmetric keys causing slow handshake timeouts
- C) ECB requires hardcoded initialization vectors synced via public DNS
- D) ECB truncates output records automatically on 64-bit CPU hosts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Without chaining or authenticated nonces, ECB preserves block equality and reveals structural patterns; use AEAD modes like AES-GCM.

</details>

**Q117.** Which **TWO** properties make `Argon2id` or `bcrypt` far superior to unsalted `SHA-256` for storing user passwords?
- A) Deterministic global salts paired with rapid rainbow-table lookup
- B) Configurable work factor/memory hardness paired with per-user salts
- C) Reversible key escrow paired with fast single-cycle GPU evaluation
- D) Fixed zero-byte padding paired with short truncated output strings

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Memory-hard adaptive cost slows GPU brute forcing dramatically, while unique random salts eliminate shared precomputed hash tables.

</details>

**Q118.** Review this IPsec site-to-site VPN configuration snippet:
```text
crypto map BRANCH-VPN 10 ipsec-isakmp
  transform-set LEGACY-AH  (ah-sha256-hmac)
```
What critical confidentiality flaw exists?
- A) SHA-256 disables encapsulation across routed branch gateways
- B) AH applies double encryption causing fragmentation on MTU links
- C) AH authenticates headers only with zero encryption; use ESP AES-GCM
- D) ISAKMP forbids encrypted tunnels unless paired with legacy DES

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Authentication Header (AH) supplies integrity and origin verification only; ESP in tunnel mode with AEAD ciphers provides confidentiality.

</details>

**Q119.** Which NIST Post-Quantum Cryptography (`PQC`) standards replace vulnerable asymmetric key exchange and digital signatures respectively?
- A) ML-KEM (Kyber) for key exchange and ML-DSA (Dilithium) for signatures
- B) Triple-DES for key exchange and HMAC-SHA1 for certificate signing
- C) AES-256-GCM for key exchange and SHA-512 for asymmetric signatures
- D) RSA-1024 for key exchange and ECDSA-192 for quantum signatures

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** NIST standardized lattice-based ML-KEM and ML-DSA against quantum factoring/discrete-log threats, while AES-256 mitigates Grover's speedup.

</details>

---

## Section 9 — Wireless Network Hacking (`Q120`–`Q125` | 6 Questions)

**Q120.** Review this wireless site-survey alert log:
```text
SSID: Corp-WiFi   BSSID: 00:11:22:33:44:55  Ch: 6   Security: WPA2-PSK (legit)
SSID: Corp-WiFi   BSSID: de:ad:be:ef:11:22  Ch: 6   Security: Open     (alert!)
Event: 640 unauthenticated 802.11 Deauth frames/min observed
```
What is happening, and which **TWO** controls defend best?
- A) Co-channel reflection; hide SSID labels and switch to legacy WEP
- B) Normal roaming handoff; disable encryption and widen channel spacing
- C) Wired DHCP starvation; enable Telnet management and lower leases
- D) Evil Twin with deauth burst; enforce 802.11w PMF and WIDS/WIPS alerts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** An unauthorized AP mimicking Corp-WiFi paired with deauth bursts indicates an Evil Twin; 802.11w PMF protects management frames while WIDS alerts.

</details>

**Q121.** Which WPA3-Personal handshake stops passive capture followed by offline dictionary cracking and provides forward secrecy?
- A) WEP Shared Key exchange using 24-bit static IVs
- B) Deprecated TKIP dynamic wrapper over legacy RC4
- C) Unauthenticated captive-portal web login screen
- D) SAE (Simultaneous Authentication of Equals / Dragonfly)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** SAE replaces WPA2's static 4-way PSK handshake with an interactive forward-secret exchange resistant to offline guessing.

</details>

**Q122.** Why must WPA2/3-Enterprise (`802.1X` / RADIUS / `EAP-TLS`) replace shared passphrases for corporate staff?
- A) EAP-TLS eliminates all managed access points from campus ceilings
- B) Shared passphrases prohibit connections across 5 GHz spectrum bands
- C) Per-user certificates allow instant revocation and remove shared secrets
- D) Enterprise SSIDs automatically encrypt wired LAN switches downstream

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Individual credentials or certificates provide accountability and clean revocation during staff turnover without rotating everyone's key.

</details>

**Q123.** Which three `2.4 GHz` Wi-Fi channels avoid overlapping spectrum and eliminate adjacent-channel interference in standard deployments?
- A) Channels 2, 5, and 9
- B) Channels 1, 6, and 11
- C) Channels 4, 8, and 12
- D) Channels 1, 2, and 3

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Spacing 2.4 GHz access points 25 MHz apart across channels 1, 6, and 11 prevents spectral overlap and adjacent-channel interference.

</details>

**Q124.** An enterprise deploys AI-assisted WIDS telemetry to learn normal RF client density, RSSI ranges, and AP vendor fingerprints across floors. Which wireless threat does this baseline catch fastest?
- A) Over-permissive IAM wildcard policies inside cloud accounts
- B) Spoofed Evil Twin APs exhibiting subtle RSSI or beacon anomalies
- C) Outdated kernel packages missed during unauthenticated scans
- D) Unencrypted database SQL syntax flaws on internal API hosts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** RF anomaly modeling identifies rogue or spoofed transmitters deviating from expected signal strength, timing, and hardware profiles.

</details>

**Q125.** Match the three classic Bluetooth attacks from lowest to highest severity:
- A) Bluebugging (spam) -> Bluesnarfing (theft) -> Bluejacking (control)
- B) Bluesnarfing (spam) -> Bluejacking (theft) -> Bluebugging (control)
- C) Bluejacking (theft) -> Bluebugging (spam) -> Bluesnarfing (control)
- D) Bluejacking (spam) -> Bluesnarfing (data theft) -> Bluebugging (control)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Bluetooth impact escalates from unsolicited messages (Bluejacking) to unauthorized data extraction (Bluesnarfing) to remote control (Bluebugging).

</details>

---

## End-of-Exam Conceptual Review (All 9 Domains)

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer`** toggle directly beneath each question above (`Q1`–`Q125`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[🏠 CEH v13 Hub](./README.md) • [📘 Complete Master Lesson](./CEHv13_COMPLETE_MASTER_LESSON.md) • [🧪 Mock Exam Set 2 (125 Qs)](./CEHv13_MOCK_SET_2_125Q.md) • [🎯 Exam Pattern & 50 MCQs](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [🗺️ Cyber-Blog Root](../README.md)**

*Original Educational Content Only — Never test systems without prior written authorization.*

</div>
