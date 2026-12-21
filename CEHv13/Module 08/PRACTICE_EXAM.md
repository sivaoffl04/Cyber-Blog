# CEH v13 — Module 08: Sniffing — Practice Exam

[Module 08 Guide](./README.md) • [Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [CEH v13 Hub](../README.md) • [Exam Pattern & Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

> **Scope & Safety Note:** All 30 items below are original educational questions aligned with **Certified Ethical Hacker (CEH) v13 (312-50) Blueprint v5.0 — Domain 4 (Network & Perimeter Hacking): 30 / 125 questions (24.0% / 24%), HIGH #1 Priority** (shared across Modules 08–12, the largest domain on the exam). Example addresses strictly use **Request for Comments (RFC) 5737** documentation blocks (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`).

---

## Part A — Multiple-Choice Questions (`Q1`–`Q20`)

### Q1
Why does a legacy **Layer-1 hub** allow trivial passive sniffing of unicast frames between two other hosts, whereas a standard **Layer-2 switch** does not?

- A) Hubs encrypt frames with weak ciphers before forwarding
- B) Hubs repeat every incoming electrical frame out all other ports inside one shared collision domain, while switches forward unicast frames only toward the destination Media Access Control (MAC) port
- C) Switches strip destination MAC addresses from Ethernet headers before delivery
- D) Hubs operate at Layer 3 and rewrite Internet Protocol (IP) headers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Layer-1 hubs share a single collision domain and repeat frames out every port, whereas Layer-2 switches learn MAC locations and isolate unicast traffic to destination ports.

</details>

### Q2
Which statement accurately summarizes **collision domains** and **broadcast domains** across hubs, switches, and routers?

- A) A switch creates one collision domain per port and one broadcast domain per Virtual Local Area Network (VLAN); a router separates broadcast domains per interface
- B) A hub creates one broadcast domain per physical port
- C) A router merges all VLANs into a single shared collision domain
- D) A switch blocks all Layer-2 broadcast frames by default

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Switches break up collision domains per port while preserving one broadcast domain per VLAN; routers terminate Layer-2 broadcasts and establish separate broadcast domains per interface.

</details>

### Q3
What changes when a wired **Network Interface Card (NIC)** is placed into **promiscuous mode**?

- A) It disables Transmission Control Protocol (TCP) checksum validation on outbound traffic
- B) It passes every frame arriving on the interface up to the operating system (OS) stack instead of filtering to only its own MAC, broadcast, and joined multicast addresses
- C) It automatically decrypts Transport Layer Security (TLS) 1.3 sessions
- D) It upgrades a 1 gigabit port to full-duplex optical aggregation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Promiscuous mode removes hardware destination-MAC filtering on a wired NIC so all frames reaching that port are delivered to the host operating system for capture or inspection.

</details>

### Q4
Which characteristic distinguishes **passive sniffing** from **active sniffing**?

- A) Passive sniffing injects forged Address Resolution Protocol (ARP) replies across switches
- B) Passive sniffing only listens on shared segments, mirrors, or taps without transmitting crafted frames, whereas active sniffing modifies forwarding behavior on switched networks
- C) Active sniffing never triggers alerts in Network Detection and Response (NDR) sensors
- D) Passive sniffing requires compromising Domain Name System (DNS) root servers first

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Passive capture merely observes existing traffic on hubs, mirrors, or taps, while active sniffing injects protocol frames to alter switch forwarding or host caches.

</details>

### Q5
When comparing a dedicated **hardware sniffer** with a general-purpose **software sniffer**, what is the primary advantage of the hardware option on high-speed core links?

- A) It is free to install on any employee laptop without cabling
- B) It captures at sustained line rate with minimal packet drops and lower host CPU contention
- C) It eliminates the need to restrict access to physical network closets
- D) It bypasses endpoint encryption protocols automatically

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Purpose-built hardware capture appliances avoid host OS scheduling bottlenecks, maintaining high line-rate capture fidelity with fewer dropped frames on busy core links.

</details>

### Q6
Which legacy remote-access and web protocols expose credentials directly in **cleartext**, and what are their standard encrypted replacements?

- A) Secure Shell version 2 (SSHv2, TCP 22) and Hypertext Transfer Protocol Secure (HTTPS, TCP 443) are cleartext; Telnet and HTTP are encrypted
- B) Telnet (TCP 23) and HTTP (TCP 80) send plaintext; SSHv2 (TCP 22) and HTTPS with TLS 1.3 (TCP 443) provide encryption
- C) Both Telnet and SSHv2 rely on unencrypted User Datagram Protocol (UDP) broadcasts
- D) HTTP automatically encrypts form fields without requiring certificates

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Legacy protocols such as Telnet and HTTP transmit credentials and payloads in readable plaintext; encrypted equivalents (SSHv2 and HTTPS/TLS 1.3) protect confidentiality in transit.

</details>

### Q7
A network audit discovers unencrypted **Simple Network Management Protocol version 2c (SNMPv2c, UDP 161)**, **File Transfer Protocol (FTP, TCP 21)**, **Post Office Protocol version 3 (POP3, TCP 110)**, and **Lightweight Directory Access Protocol (LDAP, TCP 389)**. Which replacement set protects all four against passive sniffing?

- A) SNMPv3 (`authPriv`), SSH File Transfer Protocol (SFTP) or FTPS, POP3 over TLS (POP3S, TCP 995), and LDAP over TLS (LDAPS, TCP 636)
- B) SNMPv1, Trivial FTP (TFTP), Telnet, and plain Internet Message Access Protocol (IMAP, TCP 143)
- C) SNMPv2c with shorter strings, HTTP Basic Auth, Simple Mail Transfer Protocol (SMTP, TCP 25), and NetBIOS
- D) Layer-2 MAC filtering with default read/write community strings

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Migrating legacy plaintext management, file, mail, and directory protocols to TLS- or SSH-protected versions (SNMPv3 `authPriv`, SFTP/FTPS, POP3S, LDAPS) closes passive sniffing exposure.

</details>

### Q8
What typically happens to an unhardened Ethernet switch when **MAC flooding** exhausts its finite **Content Addressable Memory (CAM)** table?

- A) The switch permanently erases its running configuration and powers down
- B) It often fails open and floods unicast frames out all ports in the affected VLAN, mimicking a hub
- C) It automatically enables DNS Security Extensions (DNSSEC) across access ports
- D) It encrypts subsequent Ethernet frames with temporary session keys

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Exhausting a switch's fixed CAM table commonly forces fail-open behavior, broadcasting unicast traffic out all VLAN ports like a hub until capacity recovers.

</details>

### Q9
Which switch-port feature directly counters **MAC flooding** by capping how many learned source MAC addresses an access port accepts?

- A) Spanning Tree Protocol (STP) PortFast
- B) Port Security
- C) Link Aggregation Control Protocol (LACP)
- D) Quality of Service (QoS) policing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Port Security enforces per-port learned MAC thresholds and violation actions (restrict, protect, or shutdown) to prevent CAM-table saturation from rogue flooding.

</details>

### Q10
What is the correct four-step order of the **Dynamic Host Configuration Protocol (DHCP)** lease negotiation (**DORA**)?

- A) Deny → Offer → Release → Acknowledge
- B) Discover → Offer → Request → Acknowledge
- C) Direct → Observe → Reply → Authenticate
- D) Discover → Request → Offer → Acknowledge

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** IPv4 DHCP lease acquisition follows the four-message DORA exchange: client Discover, server Offer, client Request, and server Acknowledge.

</details>

### Q11
What is the primary operational impact of a **DHCP starvation** event targeting an unprotected subnet?

- A) It exhausts the legitimate DHCP server's available IP address pool, causing Denial of Service (DoS) for new clients
- B) It automatically negotiates encrypted Virtual Private Network (VPN) tunnels for hosts
- C) It alters authoritative DNS zone signatures globally
- D) It updates switch firmware to block promiscuous mode

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** DHCP starvation rapidly consumes the server's lease pool with varied requests, denying valid IP configuration to legitimate endpoints joining the subnet.

</details>

### Q12
When a **rogue DHCP server** answers client requests ahead of the legitimate server, how does it position traffic for **Man-in-the-Middle (MitM)** interception?

- A) By replacing fiber-optic transceivers inside patch panels
- B) By assigning an attacker-controlled address as the client's Default Gateway and/or DNS resolver
- C) By disabling Address Resolution Protocol broadcasts on all routers
- D) By forcing endpoints into wireless monitor mode

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Rogue DHCP servers distribute unauthorized configuration options—especially default gateway and DNS server addresses—to steer client flows toward attacker infrastructure.

</details>

### Q13
Why is classic **Address Resolution Protocol (ARP)** vulnerable to **ARP poisoning (spoofing)** on local IPv4 VLANs?

- A) ARP requires multi-factor certificates that expire every second
- B) ARP is stateless and unauthenticated, so hosts frequently accept unsolicited mappings and overwrite cache entries
- C) ARP operates solely over unencrypted satellite uplinks
- D) ARP packets cannot traverse Layer-2 switches without router decryption

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Because classic ARP lacks state tracking or cryptographic authentication, endpoints may accept unsolicited updates that rewrite IP-to-MAC mappings inside local caches.

</details>

### Q14
Which prerequisite feature must be enabled and populated before **Dynamic ARP Inspection (DAI)** can reliably validate ARP frames on untrusted access ports?

- A) SNMPv1 polling
- B) DHCP Snooping (providing the trusted lease Binding Database)
- C) DNSSEC zone signing
- D) Wireless Wired Equivalent Privacy (WEP)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Dynamic ARP Inspection validates ARP packets on untrusted ports against the DHCP Snooping Binding Database (or static ARP ACLs), making DHCP Snooping a foundational prerequisite.

</details>

### Q15
What does **IP Source Guard (IPSG)** enforce on untrusted switch access ports using the DHCP Snooping Binding Database?

- A) It blocks inbound web traffic containing high-entropy compressed archives
- B) It verifies that source IP addresses match the lease binding assigned to that port and MAC, preventing IP spoofing
- C) It compresses duplicate packet logs before exporting to Zeek
- D) It replaces SSHv2 keys automatically on a weekly schedule

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** IP Source Guard filters frames on untrusted access ports against learned snooping bindings so attached hosts cannot spoof arbitrary source IP addresses.

</details>

### Q16
Which control cryptographically validates DNS resource records so recursive resolvers can reject forged responses during **DNS cache poisoning** attempts?

- A) Port Security with sticky MAC learning
- B) DNS Security Extensions (DNSSEC)
- C) Plaintext UDP source port pinning to port 53
- D) Spanning Tree Root Guard

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** DNSSEC adds cryptographic signatures to DNS records, enabling validating resolvers to detect forged or poisoned responses regardless of transport path.

</details>

### Q17
Why should enterprise administrators disable **Link-Local Multicast Name Resolution (LLMNR)** and **NetBIOS over TCP/IP (NBT-NS)** via Group Policy Objects (GPOs) when DNS handles naming?

- A) They permanently block all DHCP renewals on corporate laptops
- B) They rely on local broadcast/multicast trust when DNS fails, exposing hosts to same-subnet name-poisoning responses
- C) They disable TLS 1.3 cipher negotiation on web servers
- D) They prevent switches from aging out inactive CAM entries

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** When unicast DNS fails, legacy link-local fallbacks (LLMNR and NBT-NS) broadcast queries locally where unauthorized hosts can reply with spoofed mappings unless disabled.

</details>

### Q18
What is a key limitation of **Switch Port Analyzer (SPAN) / port mirroring** compared with a **passive optical Network Test Access Point (TAP)**?

- A) SPAN requires installing physical inline optical splitters during maintenance windows
- B) SPAN shares switch CPU/backplane capacity, can drop packets when combined Rx+Tx exceeds the mirror port speed, and often omits malformed Layer-1/2 error frames
- C) Passive optical TAPs cannot forward traffic in full-duplex mode
- D) Passive optical TAPs routinely transmit injected frames onto the monitored link

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** SPAN shares switch processing capacity and can drop mirrored frames under bidirectional saturation or strip physical errors, whereas passive optical TAPs avoid switch load entirely.

</details>

### Q19
How does a **Berkeley Packet Filter (BPF) capture filter** differ from a **Wireshark display filter**?

- A) A display filter permanently deletes unselected packets from the network wire; a capture filter keeps everything
- B) A capture filter limits which packets are recorded prior to saving, whereas a display filter only adjusts visibility of packets already captured
- C) Both filters require administrative rights on remote DNS root servers
- D) Capture filters support only application-layer HTTP body regex expressions

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** BPF capture filters discard unmatched traffic before writing to disk or buffer, while display filters only filter views over packets that have already been recorded.

</details>

### Q20
How does the classic **ping method** help defenders check whether a host on an authorized subnet is operating in **promiscuous mode**?

- A) Sending a standard broadcast ping to `255.255.255.255` and checking MAC vendor prefixes
- B) Sending an Internet Control Message Protocol (ICMP) Echo Request carrying the target's real IP address paired with a non-existent destination MAC; a reply indicates the NIC bypassed normal hardware MAC filtering
- C) Flooding the switch CAM table until latency doubles
- D) Disabling DHCP Snooping on the uplink trunk temporarily

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Pairing a suspect's real IP with a bogus destination MAC tests whether the NIC ignores hardware MAC filtering—a side effect typical of promiscuous capture stacks.

</details>

---

## Part B — Scenario-Based Questions (`Q21`–`Q25`)

### Q21
A SOC team must feed a 10 gigabits per second (Gbps) full-duplex core link into an NDR sensor. Requirements mandate zero switch CPU overhead, capture of 100% of frames (including corrupted runt/error frames), and physical assurance that the sensor cannot transmit back onto production fiber. Which visibility design meets all three requirements?

- A) Local SPAN port on an access switch
- B) Passive optical Network TAP
- C) Wireless monitor-mode adapter near the wiring closet
- D) Endpoint software capture on a single workstation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Passive optical TAPs split light cleanly at full-duplex line rate with zero switch CPU impact, preserve malformed frames, and function physically as one-way data diodes.

</details>

### Q22
On VLAN 10, several workstations suddenly lose access to internal servers after receiving default-gateway settings pointing to `192.0.2.200` instead of the authorized gateway `192.0.2.1`. Which switch configuration immediately restricts DHCP server replies to authorized infrastructure?

- A) Configuring **DHCP Snooping** with only the legitimate DHCP server uplink marked **trusted** and all user ports marked **untrusted**
- B) Enabling Telnet management across every VLAN interface
- C) Turning off STP across distribution switches
- D) Increasing CAM table aging timers to 24 hours

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** DHCP Snooping separates trusted uplink ports facing legitimate servers from untrusted user ports, dropping unauthorized server replies at the access edge.

</details>

### Q23
After a burst of thousands of randomized source MAC frames hits an unhardened access port, neighboring laptops in VLAN 20 begin seeing each other's unicast frames, and link latency climbs steeply. Which root event and corrective control pair best match the scenario?

- A) DNS spoofing; deploy SMTP over TLS
- B) MAC flooding causing CAM table overflow; enable Port Security with a strict MAC limit and violation action
- C) Wireless beacon hijacking; enable WEP static keys
- D) Rogue NTP server; disable ICMP replies

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Sudden VLAN-wide unicast visibility combined with high latency points to CAM exhaustion; Port Security caps per-port MAC learning to prevent recurrence.

</details>

### Q24
During authorized post-incident packet review of `198.51.100.0/24`, an analyst wants to record DNS traffic headlessly on a Linux sensor with **`tcpdump`**, then extract structured tab-separated summaries with **`tshark`**, while cross-checking long-term connection metadata in **Zeek** logs (such as `conn.log` and `dns.log`). Which operational workflow is accurate?

- A) Using a BPF capture filter in `tcpdump` (e.g., `port 53`), applying field extraction / display filtering in `tshark` (e.g., focusing on `ip.addr == 198.51.100.25`), and correlating structured metadata inside Zeek logs
- B) Using `tcpdump` solely for editing images while running Wireshark GUI headless on core ASICs
- C) Disabling `tshark` read-only parsing so raw packets execute directly inside browsers
- D) Replacing all Zeek structured logs with unencrypted FTP transfers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Combining lightweight BPF collection (`tcpdump`), structured field extraction (`tshark`), and Zeek connection/protocol logs supports scalable, read-only defensive triage.

</details>

### Q25
Because over 85% of enterprise sessions now use **TLS 1.3**, passive packet inspection can no longer read most HTTP payloads. How does **AI-assisted NDR** extract actionable security visibility without decrypting user content?

- A) By automatically downgrading all clients to cleartext HTTP on TCP 80
- B) By baselining east-west flow behaviors, inspecting encrypted handshake metadata (such as JA3/JA4 fingerprints), and detecting anomalous DNS query patterns
- C) By disabling DHCP Snooping so all packets broadcast globally
- D) By turning off certificate validation on corporate firewalls

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** When payloads are encrypted by TLS 1.3, AI-assisted NDR shifts detection to metadata—flow baselines, handshake fingerprints (JA3/JA4), and DNS anomalies—without breaking encryption.

</details>

---

## Part C — Concept-Differentiation Questions (`Q26`–`Q30`)

### Q26
How does wired **promiscuous mode** differ from wireless **802.11 monitor mode**?

- A) Promiscuous mode captures wired frames reaching a NIC regardless of destination MAC; monitor mode captures raw wireless radio frames across channels without associating to an access point
- B) Promiscuous mode only applies to Wi-Fi; monitor mode only applies to fiber-optic hubs
- C) Monitor mode automatically decrypts WPA3 traffic without credentials
- D) Promiscuous mode blocks all broadcast and multicast Ethernet frames

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Wired promiscuous mode accepts all frames arriving on an Ethernet link, whereas 802.11 monitor mode passively records raw wireless frames across radio channels without associating.

</details>

### Q27
Which contrast accurately differentiates **DHCP starvation** from a **rogue DHCP server**?

- A) Starvation exhausts available IP leases (DoS); a rogue server hands out unauthorized network parameters such as gateway or DNS (MitM positioning)
- B) Starvation signs DNS records; a rogue server rotates TLS certificates
- C) Both attacks exclusively target Layer-1 optical splitters
- D) A rogue DHCP server only consumes switch CPU memory without replying to clients

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Starvation aims at pool exhaustion (availability), while rogue DHCP servers steer routing or DNS resolution (confidentiality/integrity via MitM positioning).

</details>

### Q28
Compare **on-path DNS spoofing** with **off-path DNS cache poisoning**. Which statement is accurate?

- A) On-path spoofing requires already intercepting traffic (e.g., via MitM) to race forged replies back; off-path cache poisoning targets a recursive resolver's cache remotely without sitting inline
- B) Both require disabling HTTPS globally before any domain query occurs
- C) Off-path cache poisoning can only target local hosts using static `hosts` files
- D) DNSSEC prevents on-path ARP flooding directly at Layer 2

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** On-path spoofing leverages an existing interception point to race replies to clients, whereas off-path cache poisoning manipulates recursive resolvers remotely.

</details>

### Q29
Which comparison correctly matches **Wireshark**, **`tcpdump`**, **`tshark`**, and **Zeek** to their best-fit defensive strengths?

- A) Wireshark = interactive GUI dissection; `tcpdump` = lightweight headless CLI capture; `tshark` = scriptable CLI Wireshark dissectors; Zeek = structured network security metadata logging
- B) Wireshark = hardware optical TAP; `tcpdump` = DHCP server; `tshark` = firewall appliance; Zeek = password vault
- C) Zeek stores only screenshots of web pages; `tcpdump` requires a graphical desktop
- D) `tshark` cannot read `.pcap` files saved by `tcpdump`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Wireshark provides interactive GUI dissection, `tcpdump` offers minimal CLI capture, `tshark` scripts Wireshark dissectors, and Zeek transforms packets into structured security logs.

</details>

### Q30
Match each defensive control—**Port Security**, **DHCP Snooping**, **DAI**, and **DNSSEC**—to the exact threat it mitigates.

- A) Port Security → MAC flooding; DHCP Snooping → rogue DHCP / lease exhaustion; DAI → ARP poisoning; DNSSEC → tampered DNS responses
- B) Port Security → DNSSEC validation; DHCP Snooping → ransomware backups; DAI → TLS certificate pinning; DNSSEC → CAM overflow
- C) Port Security → ARP poisoning alone; DAI → wireless monitor mode; DNSSEC → Layer-1 hub wiring
- D) DHCP Snooping → encrypted traffic fingerprinting; Port Security → HTTP cookie replay

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Layered defense pairs Port Security (MAC flooding), DHCP Snooping (rogue/starvation), DAI (ARP poisoning via snooping DB), and DNSSEC (tampered DNS answers).

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

[⬅️ Previous: Module 07 — Malware Threats](../Module%2007/PRACTICE_EXAM.md) • [📖 Module 08 Guide](./README.md) • [💡 Important Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [Next: Module 09 — Social Engineering ➡️](../Module%2009/PRACTICE_EXAM.md)

</div>
