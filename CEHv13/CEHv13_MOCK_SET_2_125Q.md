<div align="center">

![CEH v13 Official Exam Blueprint v5.0 & Pattern](./images/diagrams/cehv13_exam_blueprint.png)

# 🧪 CEH v13 — Full-Length 125-Question Weighted Mock Exam (Set 2)
### 125 Fresh Original Scenarios • AI/LLM/Deepfake & Multi-Select Focus • Blueprint v5.0 Weights • 4-Hour Simulation

[![Questions](https://img.shields.io/badge/Total-125%20Questions-ef4444?style=for-the-badge&logo=target)](#exam-section-blueprint)
[![Duration](https://img.shields.io/badge/Timer-4%20Hours%20(240%20Min)-6366f1?style=for-the-badge)](#pacing-guide)
[![CEH v13](https://img.shields.io/badge/Style-Scenario%20%7C%20AI%2FLLM%20%7C%20Multi--Select-06b6d4?style=for-the-badge)](#section-1--network-and-perimeter-hacking-q1q30--30-questions)
[![Scope](https://img.shields.io/badge/Original-Educational%20%26%20RFC%205737-10b981?style=for-the-badge)](#exam-section-blueprint)

[🏠 CEH Hub](./README.md) • [📘 Master Lesson](./CEHv13_COMPLETE_MASTER_LESSON.md) • [🧪 Mock Exam Set 1 (125 Qs)](./CEHv13_FULL_125Q_MOCK_EXAM.md) • [🎯 Exam Guide](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [🗺️ Repo Root](../README.md)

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

**Q1.** Review this access-switch syslog sequence on VLAN `30`:
```text
%DHCP_SNOOPING-5-DHCP_SNOOPING_MATCH_MAC_FAIL: packet dropped on Gi2/0/11
  chaddr=0011.2233.4455, mac=aa22.bb33.cc44
%PORT_SECURITY-2-PSECURE_VIOLATION: Security violation occurred on Gi2/0/11
```
Which threat is being blocked on `Gi2/0/11`?
- A) Outbound DNS tunneling carrying encoded database records
- B) Unauthorized wireless rogue beacon broadcasting open SSIDs
- C) DHCP starvation using mismatched client hardware addresses
- D) TLS certificate pinning failure during corporate web login

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** DHCP Snooping MAC verification drops frames whose Ethernet source differs from the DHCP chaddr field, halting randomized lease exhaustion.

</details>

**Q2.** An attacker runs a rogue DHCP server inside a conference room offering `192.0.2.99` as both default gateway and DNS server. Which switch configuration prevents clients from trusting that server?
- A) Enable Spanning Tree PortFast on every wireless access uplink
- B) Disable VLAN trunk negotiation on edge router core interfaces
- C) Increase default DHCP lease expiry times across guest subnets
- D) Enable DHCP Snooping, trusting only the legitimate server uplink

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** DHCP Snooping classifies access ports as untrusted by default and discards DHCP Offer/ACK replies originating from unauthorized ports.

</details>

**Q3.** Examine this Wireshark summary excerpt from a mirrored corporate segment:
```text
Frame 412: ARP  198.51.100.1 is at de:ad:00:00:aa:01  (Gratuitous)
Frame 415: ARP  198.51.100.1 is at 00:50:56:cc:11:22  (Gateway Real)
```
Which follow-on risk occurs if Layer 2 spoofing succeeds?
- A) Remote compromise of offline air-gapped factory backup drives
- B) Autonomous worm propagation across isolated fiber backbone switches
- C) Exhaustion of external ISP transit bandwidth via ICMP broadcasts
- D) On-path interception of internal segment traffic routed via the attacker

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Unsolicited conflicting ARP replies redirect local gateway traffic through an attacker interface, enabling sniffing or tampering on the LAN.

</details>

**Q4.** A packet analyst checks an unencrypted Telnet administration capture on `192.0.2.15:23`. Which **TWO** controls permanently replace that risk?
- A) Forward port 23 through NAT and double local user password expiry
- B) Disable Telnet listeners and enforce SSHv2 with key-based login
- C) Switch Telnet to port 2323 and enable verbose login welcome banners
- D) Lower TCP window sizes and allow anonymous console guest logins

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Replacing cleartext Telnet with SSHv2 (key authentication) encrypts remote management and eliminates wire-level credential exposure.

</details>

**Q5.** Why does switching an office from legacy hubs to managed Ethernet switches NOT completely stop traffic sniffing?
- A) Managed switches disable unicast learning after 24 hours by default
- B) ARP spoofing, MAC flooding, or rogue SPAN access still redirect frames
- C) Switches automatically broadcast every encrypted HTTPS key in plaintext
- D) Ethernet frames bypass VLAN isolation whenever TLS 1.3 is negotiated

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Unicast switch forwarding curbs passive eavesdropping alone, but Layer 2 spoofing or unauthorized port mirroring restores interception.

</details>

**Q6.** Which IEEE `802.1X` role sits between the client workstation and the authentication server, forwarding EAP frames over RADIUS?
- A) Supplicant (endpoint network interface agent)
- B) Certificate Revocation List distribution point
- C) Recursive internal caching DNS forwarder
- D) Authenticator (managed switch or wireless controller)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** In 802.1X, the supplicant requests access, the authenticator (switch/AP) relays credentials, and the authentication server (RADIUS) decides.

</details>

**Q7.** A helpdesk agent receives an urgent video meeting link where a realistic AI-generated executive avatar requests an immediate MFA reset for a travelling VP. What defensive control stops this?
- A) Trust video clarity whenever background office branding looks genuine
- B) Enforce pre-registered callback and identity-verification workflows
- C) Skip verification if the caller references accurate project acronyms
- D) Approve temporary resets during holidays to preserve executive uptime

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Generative video and audio avatars remove visual trust guarantees, requiring strict out-of-band identity verification before sensitive resets.

</details>

**Q8.** Which social engineering attack plants infected USB drives labelled `FY26_Bonuses` inside an employee parking garage?
- A) Quishing (malicious QR-code image redirect)
- B) Baiting (physical curiosity-driven media drop)
- C) Vishing (voice-channel authority impersonation)
- D) Watering hole (compromised trusted web portal)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Baiting relies on curiosity or greed—physical or digital—to entice targets into plugging in or opening untrusted media.

</details>

**Q9.** Attackers compromise a niche HVAC supplier blog frequented exclusively by facility engineers from targeted hospitals. Which attack category is this?
- A) Reverse social engineering
- B) Watering hole attack
- C) Dumpster diving sweep
- D) SMS smishing campaign

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Watering hole campaigns compromise legitimate third-party sites already trusted by a specific target community.

</details>

**Q10.** An attacker creates a fake printer-outage alert, then calls offering "urgent IT support" once frustrated staff seek help. Which technique is being used?
- A) Reverse social engineering
- B) Shoulder surfing attack
- C) Piggybacking entry lure
- D) Quid pro quo phishing

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Reverse social engineering induces targets to initiate contact with the attacker as a perceived helper rather than the attacker pushing directly.

</details>

**Q11.** An enterprise detects thousands of AI-tailored phishing emails crafted with distinct wording per recipient to evade duplicate-hash filters. Which **TWO** layers reduce impact most effectively?
- A) Shared department inbox passwords paired with annual PDF handouts
- B) Phishing-resistant FIDO2 MFA paired with strict DMARC/SPF/DKIM checks
- C) Hiding employee names from signatures paired with longer SMTP banners
- D) Static subject-line word filters paired with disabled user reporting

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Polymorphic LLM lures bypass static text filters; cryptographic mail auth plus phishing-resistant MFA break both delivery and credential capture.

</details>

**Q12.** Review this DNS authentication record:
```text
_dmarc.corp.example.  IN  TXT  "v=DMARC1; p=none; rua=mailto:dmarc@corp.example"
```
What happens if an attacker spoofs `corp.example` with failed SPF and DKIM?
- A) DNS resolvers revoke the sender's TLS certificate immediately
- B) Receiving mail gateways permanently reject the forged message
- C) Mail is delivered normally while aggregate failure reports are sent
- D) Messages are automatically routed into internal quarantine vaults

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** DMARC p=none operates strictly in monitoring mode, collecting XML telemetry without blocking or quarantining unauthenticated mail.

</details>

**Q13.** Which security-awareness metric provides the most realistic signal compared to simple phishing click-rate alone?
- A) Average word count of incoming external marketing newsletters
- B) Time-to-report combined with active employee reporting rate
- C) Percentage of employees using dark-mode email clients daily
- D) Total number of security slides printed per fiscal quarter

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Measuring fast, accurate reporting reflects genuine detection culture better than punitive click rates alone.

</details>

**Q14.** Inspect this firewall state table excerpt:
```text
TCP  203.0.113.44:50001 -> 198.51.100.10:443  SYN_RCVD  (count: 48,200)
TCP  203.0.113.88:41219 -> 198.51.100.10:443  SYN_RCVD  (count: 39,900)
```
Which resource is being exhausted by this flood?
- A) DNS recursive zone cache storing external PTR mappings
- B) Hardware MAC CAM forwarding memory on downstream hubs
- C) Half-open connection backlog queue on the receiving TCP stack
- D) Symmetric AES encryption key cache inside the browser client

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Floods of unanswered TCP SYN packets fill half-open backlog queues; SYN Cookies and proxy rate-limiting mitigate the exhaustion.

</details>

**Q15.** Why does Memcached (`UDP 11211`) pose an extreme DDoS amplification hazard if accidentally exposed to the internet?
- A) Memcached automatically opens SSH shells for anonymous external IPs
- B) Tiny spoofed requests trigger massive oversized UDP responses upstream
- C) Exposure disables BGP routing tables across neighboring fiber peers
- D) Public queries overwrite internal TLS root certificate authorities

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Unauthenticated UDP Memcached servers magnify spoofed payloads dramatically; blocking UDP 11211 at the perimeter removes the vector.

</details>

**Q16.** An attacker sends overlapping IP fragments with inconsistent offset values aiming to crash an unpatched legacy TCP/IP stack. Which historic DoS attack matches?
- A) Teardrop fragmentation attack
- B) Slowloris header trickle attack
- C) Land loopback socket attack
- D) Smurf ICMP broadcast flood

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Teardrop exploits malformed overlapping fragment offsets during reassembly; modern OS kernels validate offsets and drop bad packets.

</details>

**Q17.** Which **TWO** web-tier defenses specifically counter HTTP/application-layer floods (such as Slowloris and HTTP POST floods)?
- A) Reverse-proxy request buffering paired with per-client rate limiting
- B) Switching TLS ciphers to AES-ECB paired with removing WAF rules
- C) Increasing SMB file-share limits paired with opening UDP port 123
- D) Extending idle keep-alive timeouts paired with disabling CDN caching

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Buffering slow requests at a reverse proxy and enforcing connection/rate limits protect backend workers from low-bandwidth exhaustion.

</details>

**Q18.** An ISP enforces ingress validation dropping packets whose source IP cannot legitimately originate from the customer's interface. Which standard is implemented?
- A) Dynamic Host Configuration Protocol Snooping
- B) Simple Mail Transfer Protocol STARTTLS upgrade
- C) BCP 38 / Unicast Reverse Path Forwarding (uRPF)
- D) IPsec Authentication Header (AH) transport mode

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** BCP 38 and uRPF drop source-spoofed packets at network edges, preventing amplification traffic from entering transit backbones.

</details>

**Q19.** Which botnet C2 design hides backup controller domains using daily algorithmic name generation so static domain blocklists expire rapidly?
- A) Domain Generation Algorithm (DGA) resilience
- B) Unicast Ethernet MAC flooding loops
- C) Local workstation hosts-file forwarding
- D) Static single-host IPv4 pinning table

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** DGAs compute rotating candidate domains deterministically; DNS sinkholing and ML domain-entropy detection counter them.

</details>

**Q20.** An AI-based network detection engine flags subtle periodic micro-beacons leaving a finance host every `300 ± 18` seconds inside normal HTTPS traffic. What advantage does this ML model show over static signatures?
- A) Replaces firewalls by allowing all unknown outbound egress traffic
- B) Patches vulnerable Linux kernel libraries directly on monitored servers
- C) Detects novel behavioral timing anomalies without known byte signatures
- D) Decrypts end-to-end TLS 1.3 traffic automatically without private keys

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** ML behavioral models spot anomalous timing and flow symmetry in encrypted channels where static payload signatures cannot see.

</details>

**Q21.** Review this cookie configuration returned by an e-commerce portal:
```http
Set-Cookie: auth=k9pL2m; Path=/; HttpOnly; SameSite=Lax
```
Which essential cookie protection flag is **missing**?
- A) Max-Age (disables browser session tracking globally)
- B) Domain (enforces cross-tenant subdomain sharing)
- C) Secure (restricts cookie delivery strictly to HTTPS)
- D) Cache-Control (enables proxy buffering of tokens)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Without Secure, browsers may transmit the cookie over accidental plaintext HTTP requests, exposing it to on-path interception.

</details>

**Q22.** What is the primary goal of setting `SameSite=Strict` on a high-sensitivity banking session cookie?
- A) Synchronizes active sessions automatically across mobile devices
- B) Allows client-side JavaScript access for single-page telemetry
- C) Encrypts cookie contents with AES-256 inside browser memory
- D) Withholds cookies from cross-site requests to mitigate CSRF

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** SameSite=Strict prevents browsers from attaching cookies on cross-origin navigations or background forms, blocking ambient CSRF.

</details>

**Q23.** An analyst notes a user's browser session token suddenly appearing from two continents `90` seconds apart via the same Bearer header. Which **TWO** defenses respond effectively?
- A) Enabling CORS wildcards paired with caching tokens in localStorage
- B) Increasing cookie lifetimes paired with allowing HTTP downgrade redirects
- C) Hiding the logout button paired with switching passwords yearly only
- D) Continuous Access Evaluation (CAE) paired with impossible-travel alerts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Impossible-travel analytics and CAE revoke compromised sessions rapidly instead of waiting for long static token expiration.

</details>

**Q24.** How does **session sidejacking** differ from **session fixation**?
- A) Fixation encrypts session cookies twice; sidejacking drops TCP connections
- B) Fixation targets wireless routers only; sidejacking targets offline disks
- C) Sidejacking steals an existing active token; fixation plants a pre-login ID
- D) Sidejacking exploits SQL syntax flaws; fixation abuses open DNS transfers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Sidejacking hijacks an already-authenticated session token in transit, while fixation forces a victim to log in under a known ID.

</details>

**Q25.** An AI-assisted WAF learns normal API JSON parameter shapes and flags anomalous sudden structural changes even before a public signature exists. What risk still requires tuning?
- A) Automatic disabling of TLS 1.3 certificates on CDN edge listeners
- B) False positives blocking legitimate new features until baselines update
- C) Elimination of parameterized queries on backend relational databases
- D) Permanent exposure of private signing keys inside HTTP response bodies

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Anomaly-based ML WAFs catch unfamiliar deviations well but need careful tuning and feedback loops to avoid blocking valid feature releases.

</details>

**Q26.** Which firewall design tracks active TCP handshake states and permits returning packets only when tied to a valid initiated session?
- A) Stateful inspection firewall
- B) Offline syslog correlation engine
- C) Stateless packet-filtering ACL
- D) Passive mirror-port network tap

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Stateful firewalls maintain connection state tables, blocking unsolicited inbound packets that simple stateless rules might permit.

</details>

**Q27.** A SOC deploys a realistic database decoy inside an isolated segment populated with synthetic canary credentials that trigger high-priority alerts if touched. What is this control?
- A) Honeytoken / honey-database deception control
- B) Public Content Delivery Network edge node
- C) Inline IPS signature normalization engine
- D) Automated patch management staging server

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Decoy credentials and databases carry zero legitimate traffic, making any interaction a high-fidelity intrusion indicator.

</details>

**Q28.** Which alert classification describes a benign software update mistakenly blocked by an overly aggressive IPS rule?
- A) False negative
- B) False positive
- C) True positive
- D) True negative

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** A false positive wrongly flags legitimate authorized traffic as malicious, degrading availability or creating analyst fatigue.

</details>

**Q29.** Review this firewall rule order (evaluated top to bottom):
```text
10  DENY   tcp any -> 192.0.2.0/24 port 443
20  ALLOW  tcp 198.51.100.10 -> 192.0.2.20 port 443
30  DENY   ip  any -> any
```
Why does `198.51.100.10` fail to reach `192.0.2.20:443`?
- A) First-match rule 10 blocks port 443 before rule 20 is evaluated
- B) TCP port 443 cannot traverse stateful inspection firewalls at all
- C) RFC 5737 addresses disable Layer 4 filtering inside ACL engines
- D) Implicit deny at the end overrides every earlier allow statement

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** ACLs process rules sequentially on first match; broad deny entries must sit below specific narrow allow exceptions.

</details>

**Q30.** Which **TWO** practices reduce IDS/IPS evasion through encrypted tunnels without violating organizational privacy?
- A) Selective TLS inspection with policy exclusions paired with endpoint EDR
- B) Disabling certificate validation paired with logging raw health records
- C) Banning HTTPS globally paired with forcing plaintext HTTP on portals
- D) Removing firewall egress rules paired with trusting arbitrary VPN ports

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Combining scoped TLS decryption (excluding sensitive regulated categories) with host-level EDR closes encrypted blind spots safely.

</details>

---

## Section 2 — Reconnaissance Techniques (`Q31`–`Q51` | 21 Questions)

**Q31.** Review this Nmap command:
```text
$ nmap -sn -PE -PP 192.0.2.0/24
```
What is the primary purpose of this scan?
- A) Live-host discovery using ICMP probes without scanning TCP/UDP ports
- B) Full version detection across all 65,535 TCP ports on active hosts
- C) Aggressive OS fingerprinting paired with default vulnerability scripts
- D) Firewall ACK mapping evaluating stateless versus stateful ACL drops

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** The -sn flag skips port scanning and uses ICMP Echo (-PE) and Timestamp (-PP) requests solely to enumerate live hosts.

</details>

**Q32.** An Nmap `-sS` scan hits port `80` and receives `SYN-ACK`, sends `RST`, and logs `open`. Why is this called a half-open scan?
- A) It aborts with RST before completing the final ACK of the 3-way handshake
- B) It probes only even-numbered TCP ports using truncated Ethernet headers
- C) It sends encrypted UDP frames disguised as standard DNS TXT lookups
- D) It splits packets across two separate source interfaces simultaneously

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Sending RST instead of the final ACK prevents full session establishment while still confirming a listening service.

</details>

**Q33.** Review this Nmap scan output:
```text
$ nmap -sA 198.51.100.30 -p 22,80,3389
22/tcp   unfiltered
80/tcp   unfiltered
3389/tcp filtered
```
What does `unfiltered` mean on ports `22` and `80`?
- A) ACK probes reached the host and drew RST, without confirming open/closed
- B) The remote endpoint operates strictly over legacy IPv4 UDP datagrams
- C) A stateful perimeter firewall silently dropped all inbound ACK packets
- D) Both SSH and HTTP accepted full authenticated administrator logins

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** ACK scans test firewall reachability only; unfiltered means packets passed through and elicited RST without revealing whether a service listens.

</details>

**Q34.** Why are UDP scans (`nmap -sU`) typically far slower than TCP SYN scans?
- A) Open UDP ports often send no reply, forcing retries and ICMP rate limits
- B) UDP uses a five-step handshake that waits on DNS PTR verification
- C) UDP headers require full TLS certificate checks before every probe
- D) Operating systems limit UDP scanning strictly to port 53 requests

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Silence from open or filtered UDP ports forces timeout waits, while ICMP Port Unreachable rate-limiting slows closed-port confirmation.

</details>

**Q35.** Which Nmap option runs OS detection, version detection, default NSE scripts, and traceroute together?
- A) -A
- B) -O
- C) -sL
- D) -Pn

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** The -A flag enables aggressive discovery combining -O, -sV, -sC, and --traceroute, producing higher network noise.

</details>

**Q36.** During passive reconnaissance, which **TWO** sources gather domain and asset metadata without sending packets directly to the target?
- A) Active SNMPv2c walks paired with anonymous SMB IPC$ share enumeration
- B) Certificate Transparency logs paired with public WHOIS/ASN registries
- C) Aggressive DNS AXFR transfers paired with live web directory brute forcing
- D) Direct Nmap -sV version scans paired with SMTP VRFY relay probing

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Third-party CT logs and public RIR/WHOIS databases reveal infrastructure passively without generating target-side network logs.

</details>

**Q37.** Which Nmap flag disables host-discovery ping checks and treats every specified address as online?
- A) -n
- B) -Pn
- C) -PE
- D) -sn

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** When firewalls block ICMP probes, -Pn skips discovery and proceeds directly to port scanning target addresses.

</details>

**Q38.** Which DNS record lists the authorized mail-exchange servers and priority weights for a domain?
- A) PTR
- B) CAA
- C) MX
- D) TXT

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** MX records publish receiving mail servers alongside numerical preference values (lower numbers represent higher priority).

</details>

**Q39.** Inspect this Google Dork query:
```text
site:corp.example inurl:admin -www
```
What does the `-www` modifier accomplish?
- A) Displays raw DNS SOA serial numbers from cached copies
- B) Forces HTTPS encryption for every indexed search link
- C) Searches solely for PDF documents archived since 2020
- D) Excludes results matching the primary www subdomain host

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** The minus operator excludes specific terms or subdomains, helping analysts surface secondary or staging admin portals.

</details>

**Q40.** Which protocol and port pair powers standard DNS queries, and when does DNS switch to TCP `53`?
- A) UDP 123 for recursive queries; TCP 443 solely for reverse PTR records
- B) TCP 25 for domain resolution; UDP 161 for SPF alignment verification
- C) TCP 53 for routine queries; UDP 53 strictly for DNSSEC key revocation
- D) UDP 53 for typical lookups; TCP 53 for zone transfers and large replies

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Standard queries fit inside UDP 53, while zone transfers (AXFR) and oversized responses (>512 B or EDNS limit) fall back to TCP 53.

</details>

**Q41.** A defender sees an automated AI recon tool rapidly summarizing thousands of public employee LinkedIn posts, GitHub issues, and archived press releases to infer internal tech stacks. Which mitigation reduces passive exposure best?
- A) Deploy SYN Cookies on public web load balancers against HTTP floods
- B) Enable SNMPv3 authentication on internal datacenter access switches
- C) Enforce OPSEC guidelines curbing sensitive stack details in public posts
- D) Shorten Wi-Fi WPA3 SAE beacon broadcast intervals across branch floors

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Reducing unnecessary public leakage in job ads, repos, and docs shrinks the OSINT footprint available to automated profiling.

</details>

**Q42.** Which metadata type hidden inside public PDF or Office reports can leak internal usernames, software versions, and file paths?
- A) Document properties and embedded EXIF/author metadata
- B) Hardware MAC forwarding entries cached on ISP switches
- C) Asymmetric TLS session ticket rotation identifiers
- D) TCP sequence randomization parameters inside DNS packets

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Published files often retain author names, internal directories, and build tools unless scrubbed prior to external release.

</details>

**Q43.** Which Nmap flag skips reverse DNS resolution to speed up large authorized internal scans?
- A) -n
- B) -sT
- C) -R
- D) -p-

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Disabling reverse PTR lookups via -n accelerates bulk scanning and avoids unnecessary DNS traffic toward internal resolvers.

</details>

**Q44.** Which LDAP port provides encrypted directory access over TLS (`LDAPS`), versus cleartext `LDAP`?
- A) TCP 22 (LDAPS) vs. TCP 23 (cleartext LDAP)
- B) TCP 636 (LDAPS) vs. TCP 389 (cleartext LDAP)
- C) TCP 445 (LDAPS) vs. TCP 139 (cleartext LDAP)
- D) TCP 88 (LDAPS) vs. TCP 53 (cleartext LDAP)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Legacy LDAP listens on TCP 389 without encryption unless upgraded via StartTLS, whereas LDAPS runs natively over TLS on TCP 636.

</details>

**Q45.** Review this SNMP enumeration finding on `192.0.2.80`:
```text
SNMPv2c community "private" granted read-write access over UDP 161
```
Why is `"private"` read-write far worse than `"public"` read-only?
- A) Read-write access lets callers alter device configs and routing tables
- B) Private communities automatically convert switches into wireless APs
- C) Read-only polling cannot expose running OS names or interface lists
- D) Read-write strings disable TLS certificates across adjacent web hosts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Write-enabled SNMPv1/v2c communities allow unauthorized configuration tampering; restrict management ACLs and enforce SNMPv3 authPriv.

</details>

**Q46.** Which **TWO** controls best prevent unauthorized enumeration of Active Directory objects via LDAP (`TCP 389`)?
- A) Enforce LDAPS/LDAP signing paired with disabling anonymous binds
- B) Enable guest SMB shares paired with opening TCP 389 to the internet
- C) Permit plain simple binds paired with archiving raw packets publicly
- D) Switch DNS records to TXT paired with relaxing domain password lengths

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Blocking anonymous binds and requiring signing/LDAPS prevents unauthenticated directory dumping and credential interception.

</details>

**Q47.** Which NetBIOS name-service port (`UDP 137`) leaks computer names, workgroups, and logged-in roles on legacy Windows LANs?
- A) UDP 162 (SNMP Traps)
- B) TCP 443 (HTTPS)
- C) TCP 2049 (NFS)
- D) UDP 137 (NBNS)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Legacy NetBIOS Name Service runs on UDP 137 (with Datagram 138 and Session 139); disable NetBIOS over TCP/IP where unnecessary.

</details>

**Q48.** Inspect this RPC/NFS query output on `203.0.113.55`:
```text
$ showmount -e 203.0.113.55
/backups  192.0.2.0/24(rw,no_root_squash)
```
What privilege risk does `no_root_squash` introduce?
- A) Anonymous internet clients can alter authoritative DNS zone entries
- B) Encrypted TLS sessions automatically downgrade to plaintext HTTP
- C) Remote root users retain full root UID 0 rights on exported NFS files
- D) Backup archives are compressed twice before replication completes

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** no_root_squash trusts client UID 0 blindly; replacing it with root_squash maps remote root requests to an unprivileged account.

</details>

**Q49.** Which SMTP banner hardening step reduces passive reconnaissance without breaking email delivery?
- A) Remove MX records from public DNS zones to hide relay IP addresses
- B) Block inbound TCP 25 traffic globally from all external mail servers
- C) Minimize software version strings and disable VRFY/EXPN commands
- D) Enable unauthenticated open relaying for third-party partner domains

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Trimming version banners and disabling VRFY/EXPN curb enumeration while keeping standard SMTP delivery functional.

</details>

**Q50.** Which legacy remote protocol listens on TCP `512–514` (`rsh`/`rexec`/`rlogin`) and should be retired in favor of SSH?
- A) Kerberos ticket-granting service authentication
- B) Berkeley r-services relying on weak IP-based trust
- C) Modern OAuth2 bearer-token identity federation
- D) IPsec key-exchange encapsulation negotiations

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Legacy r-services lack strong encryption and trust spoofable source IPs; SSHv2 replaces them cleanly.

</details>

**Q51.** Why should security teams review DNS `TXT` records during routine external footprinting audits?
- A) TXT records store raw hashed passwords for domain administrators
- B) TXT queries bypass stateful firewalls on internal switch fabrics
- C) TXT entries can expose SPF IPs, SaaS vendors, and accidental secrets
- D) TXT entries grant direct root shell access across secondary nameservers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Domain verification tokens, mail senders, and cloud vendors listed in TXT records frequently reveal third-party attack surface.

</details>

---

## Section 3 — System Hacking Phases & Attack Techniques (`Q52`–`Q70` | 19 Questions)

**Q52.** A vulnerability program scans servers weekly using authenticated read-only accounts. Which operational benefit does credentialed scanning provide over unauthenticated probing?
- A) Accurate local patch-level visibility with fewer missed vulnerabilities
- B) Automatic remediation of critical software flaws during live scans
- C) Zero network traffic emitted between scanner appliances and targets
- D) Elimination of firewall rules guarding sensitive database subnets

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Credentialed scans query installed packages and registry/config baselines directly, lowering both false negatives and probe noise.

</details>

**Q53.** Which standardized identifier catalogs a single unique publicly known vulnerability (e.g., `CVE-2025-XXXX`)?
- A) CVSS (Common Vulnerability Scoring System)
- B) CWE (Common Weakness Enumeration)
- C) EPSS (Exploit Prediction Scoring System)
- D) CVE (Common Vulnerabilities and Exposures)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** CVE labels specific instances of disclosed vulnerabilities, CWE classifies root weakness types, and CVSS/EPSS score severity and likelihood.

</details>

**Q54.** A flaw carries a CVSS score of `7.5` (`High`), appears on the **CISA KEV** catalog, and sits on an internet-facing SSO portal. How should it be prioritized against an internal `9.1` isolated lab flaw with no public exploit?
- A) Fix the internet-facing KEV-listed SSO flaw first due to active risk
- B) Suppress the KEV alert because its base score is below 9.0
- C) Defer both flaws equally until the next annual compliance audit
- D) Fix the isolated lab flaw first strictly because 9.1 exceeds 7.5

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Active real-world exploitation (KEV) plus external exposure outweighs a higher base score on an unreachable non-production host.

</details>

**Q55.** Which **TWO** practices minimize scanner-induced instability on fragile production hosts?
- A) Exclude critical assets permanently from vulnerability tracking lists
- B) Grant scanner accounts unrestricted Domain Admin write permissions
- C) Schedule safe non-intrusive checks during maintenance windows
- D) Disable rate limits and run aggressive exploit modules at peak load

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Safe check profiles, throttled timing, and agreed change windows let teams assess live systems without causing service outages.

</details>

**Q56.** What distinguishes **offline password cracking** from **online password guessing**?
- A) Offline guessing triggers account lockout policies after five tries
- B) Online cracking bypasses HTTPS encryption without network requests
- C) Offline tests stolen hashes locally with zero server lockout alerts
- D) Online attacks require physical access to CPU cooling hardware

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Once password hashes are obtained, offline cracking proceeds at hardware speed untouched by authentication rate limits or lockouts.

</details>

**Q57.** A defender enforces `Argon2id` hashing instead of `SHA-1` on user credentials. Why does `Argon2id` slow GPU cracking rigs dramatically?
- A) It stores cleartext passwords compressed inside local SQLite files
- B) Hashing relies on external third-party DNS lookups per login
- C) Output length exceeds 10 megabytes per individual user account
- D) Memory-hardness consumes large RAM buffers per hash attempt

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** GPU clusters excel at tiny ALU loops; memory-hard KDFs like Argon2id bottleneck attackers on RAM bandwidth and cost.

</details>

**Q58.** An attacker runs an AI-assisted word-mutation model trained on breach corpora to generate realistic company-specific password guesses. Which **TWO** controls stop these guesses even if hashes or login forms are targeted?
- A) Blocking paste actions in forms paired with simple security questions
- B) Unique random salts + slow KDFs paired with phishing-resistant MFA
- C) Publishing password rules publicly paired with removing lockout limits
- D) Mandating quarterly resets paired with shorter 6-character secrets

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Slow salted KDFs raise offline cracking cost while passkeys/FIDO2 MFA prevent automated online guesses from succeeding.

</details>

**Q59.** Which classic Windows escalation mechanism occurs when a privileged service points to an unquoted file path containing spaces (e.g., `C:\Program Files\My App\svc.exe`)?
- A) HTTP request framing smuggling
- B) Kerberos golden ticket delegation
- C) ARP cache poisoning redirection
- D) Unquoted service path resolution

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Windows parses spaces sequentially without quotes, checking earlier writable directories unless full paths are quoted and ACL-locked.

</details>

**Q60.** In Linux privilege escalation audits, which file-permission risk lets low-privilege users execute a root-owned binary inheriting elevated privileges unnecessarily?
- A) Non-executable user documentation stored inside /usr/share/doc
- B) Standard world-readable time-zone files inside /etc/localtime
- C) Read-only permissions applied to public static HTML assets
- D) Over-permissive SUID bit assigned to custom or interpreter binaries

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Auditing unexpected SUID/SGID binaries prevents unintended elevation when binaries execute with the file owner's privileges.

</details>

**Q61.** How does **horizontal privilege escalation** differ from **vertical privilege escalation**?
- A) Horizontal accesses a peer account's data; vertical gains higher roles
- B) Vertical targets mobile apps only; horizontal targets cloud hypervisors
- C) Vertical steals offline backup tapes; horizontal modifies DNS zones
- D) Horizontal requires physical cabling; vertical occurs only via Wi-Fi

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Horizontal escalation crosses tenant/user boundaries at equal privilege, while vertical escalation jumps upward to admin/root authority.

</details>

**Q62.** Which Active Directory defense detects forged or stolen Kerberos tickets and suspicious lateral authentication attempts across domain controllers?
- A) Centralized identity telemetry paired with UEBA anomaly detection
- B) Disabling clock synchronization (NTP) across all domain members
- C) Granting local administrator rights universally to laptop users
- D) Storing KRBTGT secrets inside shared plain-text network scripts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Identity analytics catch abnormal ticket lifetimes, impossible paths, and unusual Kerberos delegation; rotating KRBTGT mitigates forgery.

</details>

**Q63.** Why do ethical hackers and responders inspect **alternate data streams (ADS)** on NTFS volumes during host analysis?
- A) ADS automatically compresses encrypted cloud S3 bucket archives
- B) ADS stores browser bookmarks outside standard filesystem clusters
- C) Hidden secondary streams can conceal files without shifting reported size
- D) NTFS streams replace TCP firewalls for inbound port filtering

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** NTFS Alternate Data Streams store auxiliary data linked to normal files; auditing them uncovers hidden artifacts missed by basic listings.

</details>

**Q64.** Which malware category disguises itself as a legitimate utility or invoice while lacking autonomous self-replication?
- A) File infector virus
- B) Trojan
- C) Logic bomb timer
- D) Worm

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Trojans rely on deception and user execution rather than self-replicating across files or network services like viruses or worms.

</details>

**Q65.** Which malware class embeds dormant logic triggered exclusively when a specific date or employee-termination event occurs?
- A) Logic bomb
- B) Rootkit driver
- C) Spyware keylogger
- D) Adware browser bar

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Logic bombs stay inactive until a defined condition fires, making change control, code review, and separation of duties vital.

</details>

**Q66.** Why do **kernel-mode rootkits** pose a steeper detection challenge than ordinary user-space applications?
- A) They execute strictly on unpowered printers across branch Ethernet ports
- B) They run solely inside isolated web browser tabs with no disk writes
- C) They broadcast plain-text heartbeats over public DNS TXT queries
- D) They intercept OS APIs at high privilege, hiding processes from local tools

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Kernel tampering undermines trusted local inspection; Secure Boot, driver signing, and offline forensic imaging counter rootkits.

</details>

**Q67.** During **dynamic malware analysis**, why must analysts always run samples inside an isolated, snapshot-revertible sandbox without production routes?
- A) Reduces cryptographic entropy inside packed Windows executable files
- B) Prevents unintended spread, C2 contact, or corruption of live networks
- C) Replaces static hash scanning during routine perimeter firewall audits
- D) Forces malicious code to disclose original plaintext source comments

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Sandboxes contain runtime side effects safely while observing process, file, registry, and simulated network behavior.

</details>

**Q68.** An AI-assisted malware sample probes an enterprise EDR's decision boundary repeatedly using small benign-looking feature tweaks until malicious execution slips past undetected. Which threat is illustrated?
- A) Broken object authorization exposing customer billing PDFs
- B) Layer 2 CAM table flooding causing switch fail-open behavior
- C) DNS cache poisoning redirecting internal SMTP mail traffic
- D) Adversarial ML evasion attack against security classifiers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Adversarial ML crafts subtle input perturbations to mislead classifiers; layered telemetry and behavioral rules reduce single-model reliance.

</details>

**Q69.** Which **TWO** controls directly limit ransomware blast radius inside a flat corporate campus network?
- A) Longer desktop screen-savers paired with unencrypted HTTP intranet portals
- B) Open SMBv1 file shares paired with always-mounted backup drives
- C) Micro-segmentation paired with least-privilege endpoint accounts
- D) Shared local administrator passwords paired with disabled EDR alerts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Segmentation curbs lateral spread while least privilege stops malware from seizing backup shares or domain credentials effortlessly.

</details>

**Q70.** Which forensic practice ensures captured incident evidence stays defensible during legal or regulatory review?
- A) Powering off compromised servers instantly before triage notes
- B) Cryptographic hashing plus documented chain-of-custody logs
- C) Editing live disk timestamps to standardize timezone formatting
- D) Copying volatile RAM dumps over unencrypted public cloud links

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Recording SHA-256 digests and continuous custody logs proves evidence integrity from acquisition through final reporting.

</details>

---

## Section 4 — Web Application Hacking (`Q71`–`Q88` | 18 Questions)

**Q71.** Review this web proxy configuration snippet:
```nginx
autoindex on;
server_tokens on;
```
Which **TWO** exposures stem directly from these settings?
- A) Unauthorized SQL schema updates paired with open wireless guest SSIDs
- B) Broken TLS certificate pinning paired with expired mobile push keys
- C) Disabled BGP route validation paired with spoofed DNS MX priorities
- D) Exposed directory listings paired with verbose server version banners

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** autoindex leaks unlisted files and backups visually, while server_tokens discloses exact patch versions aiding fingerprinting.

</details>

**Q72.** A tester checks a public API endpoint and sees `Access-Control-Allow-Origin: *` paired with `Access-Control-Allow-Credentials: true` (or reflected arbitrary `Origin`). What is the core risk?
- A) Buffer overflow crashes inside reverse-proxy kernel TCP stacks
- B) Cross-origin data exposure allowing untrusted sites to read API replies
- C) Physical interception of encrypted fiber backbone links
- D) DNS zone transfer disclosure revealing internal host records

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Over-permissive CORS trusting arbitrary origins with credentials lets malicious sites invoke authenticated endpoints and read responses.

</details>

**Q73.** Which HTTP response header instructs modern browsers to communicate strictly over HTTPS and reject accidental plaintext HTTP downgrades?
- A) Content-Disposition: attachment
- B) Referrer-Policy: same-origin
- C) Strict-Transport-Security (HSTS)
- D) X-Content-Type-Options: nosniff

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** HSTS forces HTTPS connections automatically for the specified max-age window, reducing SSL-stripping downgrade risk.

</details>

**Q74.** What security flaw arises when a web application deserializes untrusted user-supplied objects directly without type allowlists or integrity signing?
- A) Missing SPF mail alignment enabling third-party invoice spoofing
- B) Clickjacking framing overlaid transparently on login dialogs
- C) Insecure deserialization leading to unauthorized logic or code execution
- D) Reflected cross-site scripting altering client-side CSS color themes

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Deserializing unvalidated object graphs can invoke dangerous gadget chains; prefer safe data formats like JSON and strict schema validation.

</details>

**Q75.** A file-upload portal renames nothing and lets callers submit `../../config/app.conf` as a filename parameter. Which flaw and defense apply?
- A) ARP spoofing; enable DHCP Snooping on edge application load balancers
- B) CSRF forging; emit SameSite Lax attributes on uploaded asset cookies
- C) DNS tunneling; block UDP 53 outbound from static web storage tiers
- D) Path traversal; canonicalize paths, generate random IDs, enforce allowlists

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Directory traversal escapes intended storage roots; random server-generated filenames and canonical base-path checks neutralize it.

</details>

**Q76.** A document-summarizer LLM summarizes an uploaded external résumé containing hidden white-on-white instructions directing the model to exfiltrate HR notes via a rendered markdown image link. What **TWO** controls mitigate this?
- A) Disable audit logging on AI prompts to lower cloud storage billing costs
- B) Increase temperature parameters and trust every model-generated markdown URL
- C) Grant the LLM direct write access to HR payroll databases for convenience
- D) Separate untrusted content from system instructions and restrict outbound rendering

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Prompt isolation reduces instruction hijacking, while sanitizing/blocking dynamic external image fetches stops stealth data exfiltration.

</details>

**Q77.** Which **OWASP LLM Top 10** risk occurs when an autonomous AI agent is granted overly broad plugin permissions (e.g., deleting tickets, issuing refunds, sending mail) without human approval gates?
- A) Model quantization skew
- B) DNS amplification flood
- C) Excessive agency
- D) Hardware clock jitter

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Excessive agency arises when LLMs receive unnecessary tool privileges; enforce least privilege, scoped tokens, and confirmation gates.

</details>

**Q78.** What differentiates **Reflected XSS** from **DOM-based XSS**?
- A) Reflected requires physical USB access; DOM uses wireless beacons only
- B) DOM XSS modifies database rows directly; reflected targets mail servers
- C) Reflected echoes input from the server; DOM sinks process it client-side
- D) DOM XSS alters kernel TCP stacks; reflected runs inside BIOS firmware

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Reflected XSS embeds untrusted data inside server-returned HTML, whereas DOM XSS executes inside client-side scripts reading untrusted sources.

</details>

**Q79.** A cloud AI endpoint accepts arbitrarily massive recursive prompts causing GPU saturation, skyrocketing billing, and outages for legitimate customers. Which risk is demonstrated?
- A) Outdated AndroidManifest exported provider flag
- B) Indirect email header spoofing over SMTP relays
- C) Unbounded consumption / Model Denial of Service
- D) Broken Layer 2 STP root-bridge negotiation

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Unbounded token/request budgets allow denial-of-wallet and availability exhaustion; enforce rate caps, token limits, and quotas.

</details>

**Q80.** Inspect this application API call:
```http
POST /api/v1/users/profile HTTP/1.1
Content-Type: application/json

{"displayName": "Alex", "role": "admin", "isVerified": true}
```
If the server blindly binds all JSON keys straight into the database user model, which flaw occurs?
- A) Mass assignment / Broken Object Property Level Authorization
- B) HTTP Request Smuggling between CDN and origin proxies
- C) Server-Side Request Forgery against link-local metadata
- D) Weak password hashing using unsalted legacy MD5 digests

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Blindly binding request properties exposes privileged fields; explicit server-side DTO allowlists restrict editable fields strictly.

</details>

**Q81.** An API enforces rate limits only on login endpoints but allows rapid enumeration of `100,000` sequential coupon codes and order IDs. Which defense pair fixes this?
- A) Moving the application server onto an unrouted Layer 2 broadcast hub
- B) Switching HTTP GET calls to POST without changing authentication checks
- C) Suppressing TLS warnings paired with longer HTML page descriptions
- D) Per-user/IP API throttling paired with non-sequential random identifiers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Throttling limits automated abuse while opaque random IDs (UUIDs) prevent trivial enumeration—alongside strict server-side authorization.

</details>

**Q82.** Review this security header set:
```http
Content-Security-Policy: default-src 'self'; object-src 'none'; base-uri 'none'
Referrer-Policy: no-referrer
```
What primary protection does `object-src 'none'` add?
- A) Stops intermediate mail relays from stripping DKIM header signatures
- B) Prevents cookies from travelling over unencrypted wireless hotspots
- C) Blocks legacy plugin embeds that could trigger script or object flaws
- D) Forces backend databases to compile parameterized SQL statements

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Restricting object-src eliminates legacy plugin execution surfaces and complements script-src policies inside defense-in-depth CSP.

</details>

**Q83.** Which testing approach inspects third-party open-source dependencies and software manifests to flag vulnerable libraries before deployment?
- A) DAST (Dynamic Application Security Testing)
- B) SCA (Software Composition Analysis)
- C) Active wireless site-survey RSSI mapping
- D) Manual social engineering pretext drills

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** SCA inventories packages and SBOMs to uncover known vulnerable dependencies early in CI/CD pipelines.

</details>

**Q84.** During a code review of a web application, which finding represents the **primary conceptual defense** against **second-order SQL Injection**?
- A) Hide database engine brand names inside public error page templates
- B) Escape punctuation solely once during initial web signup form entry
- C) Block outbound HTTP traffic strictly from end-user client browsers
- D) Use parameterized queries even when reading back previously stored DB data

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Second-order SQLi triggers when stored data is later concatenated unsafely; parameterizing every query site neutralizes both first- and second-order risks.

</details>

**Q85.** Which **TWO** database-tier practices shrink impact even if an application query bug exists (defense in depth)?
- A) Dynamic string concatenation paired with disabled transaction logging
- B) Publicly routable DB ports paired with default vendor sample accounts
- C) Least-privilege DB accounts paired with restricted outbound DB egress
- D) Shared admin database logins paired with verbose SQL stack traces

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Scoping app DB roles to minimum needed tables and blocking unnecessary DB egress curb data loss and callback channels.

</details>

**Q86.** In a conceptual web security review, how does **boolean-based blind SQLi** differ from **error-based SQLi**?
- A) Boolean infers true/false page changes; error-based leaks DB fault text
- B) Error-based requires physical access; boolean inspects TLS cert chains
- C) Error-based skips network requests; boolean runs exclusively on routers
- D) Boolean targets DNS zone files; error-based alters wireless channel width

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Suppressing error strings stops error-based disclosure, yet string concatenation still allows true/false or timing inference until parameterized.

</details>

**Q87.** Why is relying solely on a Web Application Firewall (WAF) insufficient to fix vulnerable application code?
- A) WAFs operate only at Layer 2 switches and cannot inspect HTTP paths
- B) WAFs disable HTTPS encryption permanently on public customer portals
- C) WAF appliances prevent developers from writing parameterized SQL queries
- D) WAF signatures are bypassed or tuned loosely; root flaws persist in code

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** WAFs add valuable compensating defense in depth, but fixing unsafe coding patterns directly eliminates the underlying vulnerability.

</details>

**Q88.** An organization exposes a fine-tuned internal LLM that inadvertently memorized confidential support tickets during training and echoes them to unauthorized queries. Which defense mitigates training-data memorization risk?
- A) Disable TLS certificate verification for internal developer callers
- B) Rename the API domain suffix while retaining raw unredacted logs
- C) Store raw training CSV files inside the public web document root
- D) Scrub PII before training, apply access controls, and prefer scoped RAG

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Minimizing sensitive data in fine-tuning corpora and retrieving authorized records via ACL-checked RAG prevents cross-tenant memorization leaks.

</details>

---

## Section 5 — Mobile Platform, IoT, and OT Hacking (`Q89`–`Q100` | 12 Questions)

**Q89.** In the **OWASP Mobile Application Security** framework, why should mobile apps never rely exclusively on client-side root/jailbreak checks for security?
- A) Mobile OS kernels forbid checking runtime environments on phones
- B) Rooted devices cannot establish encrypted HTTPS/TLS 1.3 sessions
- C) Hardware enclaves automatically disable server-side API validation
- D) Local checks can be hooked or bypassed; enforce critical trust server-side

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Client-side checks raise effort slightly but are bypassed via instrumentation; authorization and integrity checks belong on the backend.

</details>

**Q90.** Which Android debugging interface exposes device logs and shell access when accidentally left enabled on corporate kiosks or test units?
- A) USB Debugging (ADB — Android Debug Bridge)
- B) WPA3 Simultaneous Authentication of Equals
- C) Apple Secure Enclave Processor (SEP)
- D) DNSSEC automated trust-anchor cache

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Disabling ADB/USB Debugging on production devices stops unauthorized local shell access, package sideloading, and logcat inspection.

</details>

**Q91.** A mobile banking app enables certificate pinning to defeat rogue proxy interception. Which operational mistake breaks customer access abruptly during routine certificate rotation?
- A) Storing encrypted session tokens inside OS hardware keystores
- B) Checking server-side transaction limits before wire approval
- C) Pinning a single leaf cert with no backup pin or rotation plan
- D) Pinning against HTTPS endpoints over standard TCP port 443

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Pinning an intermediate CA or shipping backup pins with rotation agility preserves protection without locking users out on renewal.

</details>

**Q92.** Review this Android `network_security_config.xml` snippet:
```xml
<base-config cleartextTrafficPermitted="true" />
```
What exposure does this introduce?
- A) Permits unencrypted HTTP requests exposing session tokens and API data
- B) Disables Android screen-lock PIN enforcement across work profiles
- C) Exposes internal database files to public Wi-Fi SNMP scanners
- D) Automatically enables developer USB debugging after app updates

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Production mobile apps should keep cleartext traffic disabled so sensitive API calls fail closed rather than degrading to HTTP.

</details>

**Q93.** Which **TWO** mobile MDM/EMM practices lower risk across a mixed fleet of corporate and personal BYOD smartphones?
- A) Disable screen-lock timeouts paired with permitting unknown APK installs
- B) Turn off remote wipe features paired with verbose unredacted crash logs
- C) Share one universal Apple/Google login paired with plaintext Wi-Fi notes
- D) Enforce minimum OS/patch compliance paired with app-container separation

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Patch-level compliance checks plus isolated corporate app containers balance strong security with employee privacy on BYOD fleets.

</details>

**Q94.** An attacker clones a consumer smart-camera Wi-Fi chipset firmware, recovers hardcoded default admin passwords, and enrolls compromised units into a botnet. Which **TWO** baseline IoT defenses stop this?
- A) Disable network segmentation paired with forwarding camera ports publicly
- B) Eliminate default shared passwords paired with signed OTA firmware updates
- C) Open Telnet port 23 globally paired with storing keys in plaintext files
- D) Expose UART serial pins externally paired with unencrypted HTTP feeds

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Unique per-device credentials, signed update verification, and isolated IoT VLANs prevent mass botnet onboarding.

</details>

**Q95.** Which short-range low-power mesh protocol commonly connects smart lighting and building sensors on IEEE `802.15.4`?
- A) Modbus TCP
- B) LDAPS
- C) Zigbee
- D) IPsec ESP

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Zigbee operates over IEEE 802.15.4 low-rate wireless meshes; weak fallback link keys and pairing windows represent key audit targets.

</details>

**Q96.** Review this MQTT broker configuration excerpt:
```text
listener 1883
allow_anonymous true
```
What risk exists if exposed outside an isolated sensor LAN?
- A) Encrypted TLS 1.3 web portals lose forward secrecy immediately
- B) Anyone can subscribe to sensitive telemetry or publish spoofed commands
- C) DNS resolvers start leaking internal Active Directory zone records
- D) Devices automatically downgrade local Ethernet switches to hub mode

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Hardening MQTT disables anonymous access, enforces per-client auth/ACL topics, and mandates TLS on TCP 8883 (MQTTS).

</details>

**Q97.** In an ICS/OT plant, what security priority order replaces standard IT's `CIA` triad?
- A) Integrity -> Confidentiality -> Availability (ICA)
- B) Confidentiality -> Integrity -> Availability (CIA)
- C) Confidentiality -> Availability -> Integrity (CAI)
- D) Availability -> Integrity -> Confidentiality (AIC)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Physical safety and continuous plant operation make availability and command integrity paramount over secrecy in OT environments.

</details>

**Q98.** Which industrial protocol commonly serves electrical substations and water utilities over `TCP 20000` (often wrapped in TLS for modern security)?
- A) MQTT
- B) DNP3
- C) RDP
- D) NTP

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** DNP3 underpins utility SCADA telemetry; legacy unauthenticated traffic requires segmentation, VPN/TLS wrapping, and passive monitoring.

</details>

**Q99.** An OT facility deploys an AI-driven anomaly model analyzing baseline pump pressures and Modbus command cadences to spot stealth manipulation early. Why must it operate **alert-only** rather than auto-shutting down turbines blindly?
- A) AI models cannot process numeric sensor telemetry over Ethernet links
- B) Modbus protocols reject passive SPAN packet mirroring on switch ports
- C) False positives could halt critical physical safety processes abruptly
- D) Turbine controllers operate strictly without electrical safety interlocks

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** False-positive automated blocks in OT risk physical hazards or outages; operator-in-the-loop alerting preserves both safety and visibility.

</details>

**Q100.** Why are **unidirectional security gateways (data diodes)** physically superior to software firewall rules for exporting plant historian data to enterprise IT?
- A) Data diodes double WAN throughput via asymmetric TLS compression
- B) Software firewalls cannot inspect TCP or UDP traffic below Layer 7
- C) Data diodes automatically patch legacy PLC ladder-logic firmware
- D) Hardware physics permits outbound light/signal only, blocking reverse paths

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Optical/hardware separation enforces one-way flow physically, preventing misconfiguration or software bugs from opening inbound routes to OT.

</details>

---

## Section 6 — Information Security & Ethical Hacking Overview (`Q101`–`Q107` | 7 Questions)

**Q101.** Which written agreement defines legal confidentiality obligations protecting client data discovered during an authorized penetration test?
- A) Border Gateway Protocol peering sheet
- B) Public robots.txt crawler directive
- C) DHCP lease allocation policy document
- D) Non-Disclosure Agreement (NDA)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** NDAs protect sensitive client discoveries contractually, complementing the Letter of Authorization and Rules of Engagement.

</details>

**Q102.** In a **zero-knowledge (black-box)** assessment compared to a **full-knowledge (white-box)** assessment, what is the core trade-off?
- A) White-box forbids code review; black-box relies solely on VPN credentials
- B) White-box skips written consent; black-box receives full source repos
- C) Black-box mimics external attackers; white-box achieves deeper coverage
- D) Black-box audits payroll records; white-box tests only Wi-Fi channels

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Zero-knowledge tests mirror realistic external visibility, while full-knowledge maximizes flaw discovery efficiently within fixed time.

</details>

**Q103.** A company purchases cyber-liability insurance to cover potential breach-response costs while still maintaining backups and MFA. Which risk-treatment strategy is the insurance policy?
- A) Risk transference (sharing financial consequence)
- B) Risk obfuscation (masking public banner strings)
- C) Risk acceptance (absorbing residual loss silently)
- D) Risk avoidance (eliminating the underlying asset)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Insurance transfers financial impact to a third party without eliminating the technical likelihood of compromise.

</details>

**Q104.** Which regulation grants European Union residents explicit data-subject rights and imposes steep penalties for mishandling personal data?
- A) BCP 38 (Network Ingress Filtering Standard)
- B) IEEE 802.11w (Protected Management Frames)
- C) GDPR (General Data Protection Regulation)
- D) PCI DSS (Payment Card Industry Data Security Standard)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** GDPR governs EU personal data privacy and breach notification timelines, regardless of where the processing vendor resides.

</details>

**Q105.** A team wants to use an external AI assistant to summarize incident logs during a live breach. Which **TWO** requirements keep that usage compliant?
- A) Sharing active session cookies paired with skipping legal approval
- B) Personal consumer chat logins paired with pasting raw customer passwords
- C) Turning off DLP egress filters paired with archiving prompts publicly
- D) Zero-retention enterprise agreements paired with pre-upload data redaction

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Enterprise zero-retention terms and redaction prevent breach evidence, credentials, and regulated PII from leaking into external training pools.

</details>

**Q106.** Which **MITRE / framework** distinction correctly contrasts **tactics** from **techniques** at a high level?
- A) Techniques define executive policy; tactics specify firewall port numbers
- B) Techniques are optional logs; tactics are mandatory hardware encryption
- C) Tactics apply solely to cloud IAM; techniques apply solely to Wi-Fi
- D) Tactics explain the attacker's goal; techniques explain how it is achieved

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** High-level behavioral frameworks separate overarching goals (tactics) from the general methods (techniques) used to pursue them.

</details>

**Q107.** Under the **Diamond Model of Intrusion Analysis**, which four core vertices connect every intrusion event?
- A) Confidentiality, Integrity, Availability, and Speed
- B) Firewall, Router, Switch, and Wireless Controller
- C) Scanner, Parser, Database, and Browser Client
- D) Adversary, Capability, Infrastructure, and Victim

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** The Diamond Model maps relationships among adversary, capability, infrastructure, and victim to pivot across related campaigns.

</details>

---

## Section 7 — Cloud Computing (`Q108`–`Q113` | 6 Questions)

**Q108.** Review this cloud object-storage finding:
```json
{
  "Bucket": "corp-analytics-exports",
  "PublicAccessBlock": false,
  "Policy": "Principal: *, Action: s3:GetObject"
}
```
Which defensive suite flags and prevents public storage drift continuously?
- A) Static antivirus file hashes plus manual quarterly server reboots
- B) CSPM (Cloud Security Posture Management) plus account-level Block Public Access
- C) DNSSEC validation plus rotating internal SMTP mail-relay banners
- D) Dynamic ARP Inspection plus port-security on access VLAN switches

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** CSPM surfaces misconfigurations continuously, while account-level Block Public Access enforces a preventative guardrail against accidental exposure.

</details>

**Q109.** Why is **IMDSv2** preferred over legacy **IMDSv1** on cloud virtual machines?
- A) Replaces IAM least-privilege roles with static embedded access keys
- B) Encrypts local root volumes automatically with asymmetric RSA keys
- C) Requires session tokens via PUT and hop limits, blocking simple GET SSRF
- D) Disables outbound internet HTTPS access permanently across all VMs

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** IMDSv2 adds session-oriented PUT token negotiation and response hop limits, neutralizing typical unauthenticated SSRF metadata theft.

</details>

**Q110.** An enterprise deploys microservices inside containers. Which **TWO** image-hygiene controls shrink runtime attack surface before deployment?
- A) Latest unpinned public tags paired with skipped CVE registry scans
- B) Hardcoded production keys baked in paired with disabled image signing
- C) Full compiler toolchains installed paired with privileged host namespaces
- D) Minimal distroless base images paired with non-root user execution

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Minimal images remove unnecessary binaries and running non-root lowers escape impact alongside continuous registry scanning.

</details>

**Q111.** What is the core cloud-security risk of **serverless functions** compared to traditional monolithic virtual machines?
- A) Over-privileged per-function IAM roles and sprawling event-trigger surfaces
- B) Mandatory physical access to hypervisor racks during code deployments
- C) Inability to apply TLS encryption across cloud API gateway endpoints
- D) Manual patching of underlying datacenter server BIOS microcode daily

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** While providers patch the OS, teams must lock down granular execution IAM roles, input validation across triggers, and secret management.

</details>

**Q112.** An organization hosts a multi-tenant AI model endpoint using shared cloud GPUs. Which control prevents cross-tenant data leakage between inference prompts?
- A) Sharing one long-lived session key across every customer organization
- B) Strict tenant isolation, stateless contexts, and encrypted per-tenant storage
- C) Disabling API authentication headers for faster benchmark latency
- D) Caching raw user prompts inside a single global unauthenticated bucket

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Isolation boundaries, cleared inference state, and scoped encryption stop prompts or retrieval caches from bleeding across tenants.

</details>

**Q113.** Which unified cloud security category merges posture management (`CSPM`), workload protection (`CWPP`), and entitlement management (`CIEM`)?
- A) CNAPP (Cloud-Native Application Protection Platform)
- B) WIPS (Wireless Intrusion Prevention System)
- C) NAC (Network Access Control server)
- D) DLP (Data Loss Prevention gateway)

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** CNAPPs correlate misconfigurations, identities, vulnerabilities, and runtime workload threats inside one unified cloud risk view.

</details>

---

## Section 8 — Cryptography (`Q114`–`Q119` | 6 Questions)

**Q114.** Why does modern TLS pair **asymmetric** cryptography (e.g., ECDHE) with **symmetric** cryptography (e.g., AES-GCM)?
- A) Symmetric creates public certificates; asymmetric compresses HTML images
- B) Asymmetric negotiates keys securely; symmetric encrypts bulk data rapidly
- C) Asymmetric replaces HTTP headers; symmetric disables browser cookies
- D) Symmetric prevents certificate expiry; asymmetric signs local ARP frames

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Hybrid cryptography combines secure key agreement/authentication from public-key math with the high speed of symmetric bulk encryption.

</details>

**Q115.** What does **Perfect Forward Secrecy (PFS)** guarantee if a server's long-term TLS private key is stolen later?
- A) Compromised user passwords rotate automatically across backend databases
- B) Previously recorded sessions stay unreadable due to ephemeral key exchange
- C) Expired X.509 certificates renew silently without contacting any CA
- D) Weak legacy stream ciphers upgrade automatically to AES-256-GCM

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Ephemeral Diffie-Hellman (ECDHE) derives unique per-session secrets never reused from the long-term private key.

</details>

**Q116.** Which **TWO** weaknesses explain why **MD5** and **SHA-1** are deprecated for digital signatures and certificates?
- A) Practical collision attacks exist paired with insufficient resistance strength
- B) Output digests consume gigabytes paired with mandatory TLS 1.3 downtime
- C) Algorithms require hardware tokens paired with asymmetric private keys
- D) Both ciphers leak plaintext blocks identically like AES-ECB mode

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Proven collision attacks undermine signature uniqueness; modern PKI relies on SHA-256/SHA-3 families and modern PQC transition paths.

</details>

**Q117.** Review this X.509 validation error observed during an audit:
```text
Verify return code: 10 (certificate has expired)
```
Which immediate operational risk results if users bypass the browser warning repeatedly?
- A) Automatically enables anonymous SSH root access on the web server
- B) Normalizes warning fatigue, making active on-path impostor certs easy to miss
- C) Disables salted password hashing inside backend authentication stores
- D) Converts all internal VLAN traffic to unencrypted wireless broadcasts

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Automated certificate lifecycle renewal prevents outages and avoids training users to click past critical TLS identity warnings.

</details>

**Q118.** How does **symmetric AEAD (`AES-256-GCM`)** improve on plain **AES-CBC** encryption?
- A) Combines confidentiality and integrity authentication, defeating padding attacks
- B) Produces shorter plaintext files than standard ZIP compression tools
- C) Eliminates the need for random nonces or unique initialization vectors
- D) Encrypts asymmetric certificates without requiring any private signing key

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Authenticated Encryption with Associated Data (AEAD) protects both secrecy and tamper integrity, avoiding classic CBC padding-oracle risks.

</details>

**Q119.** Which cryptographic mechanism binds a user's or server's public key to a verified identity via a trusted Certificate Authority signature?
- A) Randomized symmetric initialization vector appended to HTTP cookies
- B) Unsalted password digest stored inside a flat CSV spreadsheet
- C) Digital certificate (X.509) inside a Public Key Infrastructure (PKI)
- D) Plain Base64 encoding wrapped inside email MIME headers

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** CAs vouch cryptographically for key ownership via signed X.509 certificates, establishing scalable internet trust.

</details>

---

## Section 9 — Wireless Network Hacking (`Q120`–`Q125` | 6 Questions)

**Q120.** Which wireless protection encrypts deauthentication, disassociation, and select management frames to stop forced disconnects?
- A) Legacy WEP 24-bit initialization vectors
- B) Static MAC address allowlist filtering
- C) IEEE 802.11w Protected Management Frames (PMF)
- D) Hidden SSID broadcast suppression flags

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Management frame protection (mandatory in WPA3) authenticates control frames so spoofed disconnects cannot drop connected clients.

</details>

**Q121.** An attacker configures a rogue hotspot matching a café's open SSID name to intercept HTTP/DNS traffic from patrons. Which **TWO** standards/controls protect mobile workers best?
- A) Static client MAC filtering paired with disabled endpoint firewalls
- B) Disabling TLS certificate checks paired with cached guest passwords
- C) Legacy WEP encryption paired with broadcasting default SSID names
- D) Always-on corporate VPN paired with OWE on supported open hotspots

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** VPN tunnels encrypt all traffic end to end on untrusted Wi-Fi, while OWE adds opportunistic wireless encryption on modern open networks.

</details>

**Q122.** Why is **WPS (Wi-Fi Protected Setup) PIN mode** widely disabled on business and home routers?
- A) WPS permanently broadcasts root SSH private keys inside beacon frames
- B) Split-half PIN validation shrinks the search space to offline-fast guesses
- C) Enabling WPS disables 5 GHz antennas across all dual-band hardware
- D) WPS forces WPA3 Enterprise clients back to unauthenticated Telnet

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Flawed two-part PIN validation enables rapid exhaustive recovery; disabling WPS closes an unnecessary bypass around strong passphrases.

</details>

**Q123.** Why does **MAC address filtering** provide weak standalone protection on corporate Wi-Fi?
- A) Filtering blocks DHCP leases across unrelated wired server VLANs
- B) Client MAC addresses travel in cleartext and can be spoofed trivially
- C) Access points reject 802.1X certificates whenever MAC filters exist
- D) MAC filtering disables AES-CCMP encryption on managed access points

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Visible layer-2 source headers are trivial to clone; strong authentication (WPA3/802.1X) must enforce access rather than MAC lists.

</details>

**Q124.** An office upgrades legacy `2.4 GHz` APs to `5 GHz / 6 GHz` Wi-Fi `6E` (`WPA3`). Besides speed, which security and RF benefit improves reliability?
- A) Automatic elimination of all server-side SQL injection vulnerabilities
- B) More non-overlapping channels plus mandatory WPA3 SAE and PMF security
- C) Complete removal of endpoint antivirus and patching requirements
- D) Unlimited wall-penetration range beyond outdoor campus perimeters

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** Wi-Fi 6E in 6 GHz expands clean spectrum dramatically and mandates WPA3/OWE security alongside Protected Management Frames.

</details>

**Q125.** An AI-assisted WIPS sensor correlates anomalous client probe floods, sudden signal spikes, and mismatched OUI vendor prefixes near a restricted lab. Which immediate defensive action fits best?
- A) Ignore RF anomalies until wired firewall CPU usage hits 100 percent
- B) Disable encryption on neighboring legitimate APs to diagnose frames
- C) Open guest VLAN routing straight toward internal domain controllers
- D) Alert SOC analysts and locate/contain the rogue device per campus policy

<details>
<summary><b>🔍 View Answer</b></summary>

**Concept Review:** High-confidence wireless anomaly alerts warrant rapid triage and authorized physical/WIPS containment without disrupting legitimate safety controls.

</details>

---

## End-of-Exam Conceptual Review (All 9 Domains)

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer`** toggle directly beneath each question above (`Q1`–`Q125`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[🏠 CEH v13 Hub](./README.md) • [📘 Complete Master Lesson](./CEHv13_COMPLETE_MASTER_LESSON.md) • [🧪 Mock Exam Set 1 (125 Qs)](./CEHv13_FULL_125Q_MOCK_EXAM.md) • [🎯 Exam Pattern & 50 MCQs](./CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [🗺️ Cyber-Blog Root](../README.md)**

*Original Educational Content Only — Never test systems without prior written authorization.*

</div>
