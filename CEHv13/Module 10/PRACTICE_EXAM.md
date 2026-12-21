# CEH v13 — Module 10: Denial-of-Service Practice Exam

[Module 10 Guide](./README.md) • [Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [CEH v13 Hub](../README.md) • [Master Exam Pattern](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

> **Exam Metadata:** Certified Ethical Hacker (CEH) v13 (`312-50`) • Blueprint v5.0 **Domain 4: Network and Perimeter Hacking** (`30 / 125` questions, `24.0%`, shared across Modules 08–12) • Educational, original Multiple-Choice Questions (MCQs) — zero leaked dumps, zero attack scripts, Request for Comments (RFC) 5737 example Internet Protocol (IP) addresses only. Attempt all 30 questions before reviewing the end summary.

---

## Part A — Multiple-Choice Questions (Q1–Q20)

**Q1.** Which pillar of the Confidentiality, Integrity, and Availability (CIA) triad is directly targeted by Denial-of-Service (DoS) and Distributed Denial-of-Service (DDoS) attacks?
- A) Confidentiality
- B) Integrity
- C) Availability
- D) Non-repudiation

**Q2.** Which DoS architecture explicitly requires source IP spoofing so innocent third-party servers send larger replies to the victim?
- A) Single-source DoS
- B) Distributed Reflective Denial-of-Service (DRDoS)
- C) Physical power outage
- D) Insider data deletion

**Q3.** Which botnet Command and Control (C2) architecture lacks a single point of failure, making takedowns substantially harder?
- A) Centralized Internet Relay Chat (IRC)
- B) Single Hypertext Transfer Protocol (HTTP) hub
- C) Peer-to-Peer (P2P) decentralized mesh
- D) Static Domain Name System (DNS) alias

**Q4.** A surge measured in gigabits or terabits per second that saturates upstream transit links belongs to which attack category?
- A) Volumetric
- B) Protocol / State-Exhaustion
- C) Application-Layer (L7)
- D) Social Engineering

**Q5.** What server resource becomes exhausted during a Transmission Control Protocol (TCP) Synchronize (SYN) flood that never completes the final acknowledgment?
- A) Hard-disk inode count
- B) Half-open Transmission Control Block (TCB) backlog queue (`SYN-RECEIVED`)
- C) Printer spool buffer
- D) DNS zone transfer cache

**Q6.** How do SYN Cookies (`RFC 4987`) prevent half-open state exhaustion without blocking legitimate clients?
- A) By dropping every incoming SYN packet permanently
- B) By encoding handshake metadata cryptographically into the 32-bit Initial Sequence Number (ISN) and deferring TCB allocation until a valid acknowledgment returns
- C) By disabling TCP across all perimeter firewalls
- D) By routing traffic over User Datagram Protocol (UDP)

**Q7.** Which classic broadcast-reflection attack sends spoofed Internet Control Message Protocol (ICMP) Echo Requests to a third-party network's directed broadcast address?
- A) Fraggle
- B) Land
- C) Smurf
- D) Teardrop

**Q8.** How does a Fraggle attack differ operationally from a Smurf attack?
- A) It targets UDP Echo (`7`) and Character Generator (`Chargen`, `19`) ports instead of ICMP
- B) It sends malformed HTTP headers slowly
- C) It corrupts firmware flash memory permanently
- D) It requires no network broadcast address

**Q9.** Which legacy fragmentation attack reassembles an ICMP packet exceeding the 65,535-byte IP version 4 (IPv4) maximum packet limit?
- A) Slowloris
- B) Ping of Death
- C) Land Attack
- D) Smurf

**Q10.** Sending malformed IPv4 packets with overlapping fragment offsets to disrupt reassembly logic describes which attack?
- A) Teardrop
- B) Fraggle
- C) HTTP Flood
- D) Memcached Amplification

**Q11.** A packet crafted so the source IP equals the destination IP (and often the same port), causing vulnerable legacy stacks to loop against themselves, is known as which attack?
- A) Smurf
- B) Ping of Death
- C) Land Attack
- D) Teardrop

**Q12.** Which low-and-slow Layer-7 attack opens numerous valid TCP connections and sends incomplete HTTP headers slowly without terminating them?
- A) UDP Flood
- B) Slowloris
- C) Smurf
- D) Chargen Reflection

**Q13.** An attacker declares a huge `Content-Length` header on a form submission and sends the HTTP request body one byte at a time to tie up worker threads. Which attack is this?
- A) R-U-Dead-Yet (RUDY / Slow HTTP POST)
- B) Ping of Death
- C) Fraggle
- D) SYN Flood

**Q14.** Which metric best characterizes an HTTP GET/POST flood targeting expensive uncached search and login endpoints?
- A) Bits per second only
- B) Requests per second (`rps`)
- C) Fragment offset overlap count
- D) ARP cache size

**Q15.** Which exposed UDP amplification service operating on port `11211` historically exhibits the largest amplification factor?
- A) Simple Service Discovery Protocol (SSDP)
- B) DNS
- C) Memcached
- D) ICMP Echo

**Q16.** Which legacy Network Time Protocol (NTP) command on UDP port `123` returns up to the last 600 client addresses, enabling high reflection amplification?
- A) `monlist`
- B) `zone-transfer`
- C) `uptime`
- D) `status-short`

**Q17.** Which pair correctly matches two commonly abused reflection services with their default UDP ports and primary defenses?
- A) DNS (`53`) with Response Rate Limiting (RRL) / restricted recursion; SSDP (`1900`) with Universal Plug and Play (UPnP) disabled on Wide Area Network (WAN) interfaces
- B) DNS (`19`) with SYN Cookies; SSDP (`123`) with DMARC
- C) DNS (`11211`) with HTTP timeouts; SSDP (`7`) with password rotation
- D) DNS (`443`) with BGP blackholing; SSDP (`80`) with file hashing

**Q18.** What separates Permanent Denial-of-Service (PDoS / phlashing) from Ransom Denial-of-Service (RDoS)?
- A) PDoS temporarily slows DNS; RDoS disables cabling physically
- B) PDoS corrupts hardware or firmware beyond normal reboot; RDoS threatens or launches DDoS floods to extort payment
- C) PDoS uses email lures; RDoS uses Wi-Fi jamming
- D) Both terms refer strictly to benign stress testing

**Q19.** Why do large mitigation platforms deploy Border Gateway Protocol (BGP) Anycast across multiple Points of Presence (PoPs)?
- A) To encrypt internal Virtual Local Area Network (VLAN) frames
- B) To distribute and absorb volumetric traffic across global scrubbing centers near the source
- C) To assign dynamic addresses inside private offices
- D) To replace endpoint antivirus scanning

**Q20.** Which standard (`RFC 2827`) directs Internet Service Providers (ISPs) to drop egress packets carrying spoofed source IP addresses using Unicast Reverse Path Forwarding (uRPF)?
- A) RFC 1918
- B) Best Common Practice 38 (BCP 38)
- C) Simple Network Management Protocol (SNMP) v1
- D) Transport Layer Security (TLS) 1.0

---

## Part B — Scenario-Based Questions (Q21–Q25)

**Q21.** A thread-per-connection web server at `203.0.113.10` stops accepting users while ISP graphs show minimal bandwidth usage. Packet logs reveal hundreds of established HTTP sessions sending partial header lines every few seconds without finishing headers. Which attack and defense apply?
- A) Memcached amplification; enable BCP 38 on the web host
- B) Slowloris; deploy an event-driven reverse proxy with tight header timeouts and per-IP connection caps
- C) Ping of Death; disable TLS 1.3
- D) Smurf; block UDP port `19`

**Q22.** Flow telemetry (`sFlow` / `NetFlow`) during an outage at `192.0.2.50` reveals massive inbound UDP replies originating from port `11211` across unrelated third-party servers. Which vector is occurring, and which edge standard stops spoofing from customer networks?
- A) Fraggle; disable ICMP Echo on the victim
- B) Land attack; tune TCP window scaling
- C) Memcached DRDoS amplification; upstream scrubbing plus BCP 38 / uRPF anti-spoofing filtering
- D) RUDY slow POST; expand the SYN backlog queue

**Q23.** A payment Application Programming Interface (API) hosted at `198.51.100.25` shows its `SYN-RECEIVED` queue completely saturated during a packet-per-second spike, dropping legitimate checkout attempts. What host-level control restores valid handshakes without dropping all SYN traffic?
- A) Enable SYN Cookies (`RFC 4987`)
- B) Disable `monlist` in the NTP daemon
- C) Set HTTP maximum body size to 1 kilobyte
- D) Immediately blackhole `198.51.100.25` permanently

**Q24.** Leadership receives an extortion message threatening a sustained multi-vector DDoS wave against public portals unless a cryptocurrency ransom is paid within 24 hours. What is the recommended response?
- A) Pay immediately to guarantee immunity
- B) Ignore the threat and delete all emails
- C) Refuse payment, preserve evidence, alert your ISP/scrubbing provider, and prepare Anycast mitigation
- D) Shut down all internal backups permanently

**Q25.** A severe volumetric surge targeting a single service address (`203.0.113.99`) threatens to collapse shared ISP transit infrastructure affecting unrelated customers. Which last-resort routing action protects collateral systems?
- A) BGP Remotely Triggered Black Hole (RTBH) routing `203.0.113.99` to `Null0`
- B) Enabling HTTP keep-alive timeouts
- C) Deploying DNS Response Rate Limiting on client laptops
- D) Running an internal phishing simulation

---

## Part C — Concept-Differentiation Questions (Q26–Q30)

**Q26.** Which comparison accurately differentiates Smurf from Fraggle?
- A) Smurf abuses TCP SYN; Fraggle abuses TLS renegotiation
- B) Smurf uses ICMP directed broadcast; Fraggle uses UDP (`7` / `19`) directed broadcast
- C) Smurf targets Layer 7; Fraggle targets physical firmware
- D) Smurf uses P2P bots; Fraggle requires DNS recursion

**Q27.** Which mapping correctly distinguishes Ping of Death, Teardrop, and Land?
- A) Ping of Death = oversized reassembled packet (`> 65,535` bytes); Teardrop = overlapping fragment offsets; Land = source IP equals destination IP
- B) Ping of Death = overlapping offsets; Teardrop = UDP `1900`; Land = slow HTTP POST
- C) Ping of Death = spoofed DNS; Teardrop = PDoS firmware flash; Land = IRC botnet
- D) All three rely solely on uncached HTTP GET bursts

**Q28.** How do Slowloris, RUDY, and an HTTP Flood differ at Layer 7?
- A) Slowloris saturates transit pipes; RUDY targets ICMP; HTTP Flood corrupts routers
- B) Slowloris stalls incomplete HTTP headers; RUDY drips slow POST bodies; HTTP Flood blasts high-rate valid requests against costly endpoints
- C) Slowloris requires BGP peering; RUDY requires UDP spoofing; HTTP Flood requires physical access
- D) All three are stopped strictly by SYN Cookies

**Q29.** Which statement correctly separates DoS, DDoS, and DRDoS?
- A) DoS = one source; DDoS = coordinated botnet sources; DRDoS = spoofed queries reflected off innocent third-party amplifiers
- B) DoS = encrypted flood; DDoS = unencrypted flood; DRDoS = internal error only
- C) DoS = Layer 7 only; DDoS = Layer 3 only; DRDoS = Layer 2 only
- D) None involve network availability

**Q30.** How does BGP RTBH differ from Anycast scrubbing and sinkholing?
- A) RTBH filters individual HTTP cookies; Anycast drops all traffic; sinkholing accelerates floods
- B) RTBH drops all traffic to a victim IP (`Null0`) to save shared infrastructure; Anycast distributes and cleans traffic across PoPs; sinkholing redirects malicious traffic for containment/analysis
- C) RTBH encrypts flows; Anycast replaces switches; sinkholing stops physical tampering
- D) All three perform identical packet rewriting on web servers

---

## Complete Answer Key and Detailed Explanations

- **Part A Conceptual Mechanism Summary (Q1–Q20):** Availability attacks divide into volumetric link saturation (`bps`), protocol/state exhaustion (`pps`), and Layer-7 worker starvation (`rps`), amplified via distributed botnets or spoofed UDP reflectors such as Memcached, NTP `monlist`, Chargen, DNS, and SSDP. Core defenses target the failing layer: SYN Cookies remove TCB memory pressure, patching fixes legacy fragmentation/loop bugs, BCP 38/uRPF stops source spoofing, and Anycast scrubbing absorbs massive ingress.
- **Part B Conceptual Mechanism Summary (Q21–Q25):** Operational incidents hinge on matching telemetry clues to the right layer: low-bandwidth stalled headers point to asynchronous reverse-proxy timeouts, reflected UDP `11211` flows point to Memcached amplification and anti-spoofing, full `SYN-RECEIVED` queues call for SYN Cookies, RDoS requires refusal plus ISP readiness, and imminent transit collapse justifies last-resort BGP RTBH.
- **Part C Conceptual Mechanism Summary (Q26–Q30):** Distinguishing classic DoS pairs depends on protocol and state mechanics: ICMP versus UDP broadcast separates Smurf from Fraggle; size, overlap, and self-IP addressing separate Ping of Death, Teardrop, and Land; incomplete headers, slow bodies, and request bursts separate L7 tools; and traffic disposition distinguishes RTBH drops, Anycast scrubbing, and sinkhole redirection.

---

<div align="center">

[Module 10 Guide](./README.md) | [Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) | [Prev: Module 09 Practice Exam](../Module%2009/PRACTICE_EXAM.md) | [Next: Module 11 Practice Exam](../Module%2011/PRACTICE_EXAM.md)

</div>
