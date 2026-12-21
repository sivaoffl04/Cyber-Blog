# CEH v13 — Module 03 Practice Exam: Scanning Networks

[Module Notes](./README.md) • [Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [CEH Hub](../README.md) • [Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

> Original educational practice questions aligned with the Certified Ethical Hacker (`CEH`) v13 (`312-50`) Blueprint v5.0 — **Domain 2: Reconnaissance Techniques (`21 / 125 questions`, `16.8% / ~17% rounded`, HIGH Priority; shared across Modules 02–04)**. All examples use Request for Comments (`RFC`) 5737 documentation Internet Protocol (`IP`) addresses and non-destructive syntax concepts. No answers appear next to questions; review concepts in the final section.

---

## Part A — Multiple-Choice Questions (Q1–Q20)

**Q1.** Which host discovery probe is generally the fastest and most reliable on a local Ethernet subnet because Layer 3 host firewalls rarely block it?
- A) Internet Control Message Protocol (`ICMP`) Echo Ping (`-PE`)
- B) Address Resolution Protocol (`ARP`) Ping (`-PR`)
- C) User Datagram Protocol (`UDP`) Ping (`-PU`)
- D) ICMP Timestamp Ping (`-PP`)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** On a local broadcast domain, Layer 2 discovery resolves Media Access Control (`MAC`) addresses directly without relying on routable Layer 3 probes. Host firewalls commonly filter ICMP Echo and unsolicited transport probes while permitting local address resolution.

</details>

**Q2.** What does Nmap do when the `-Pn` option is supplied during a scan?
- A) Disables port scanning and performs only a ping sweep
- B) Skips host discovery and treats every target IP address as online
- C) Restricts probes strictly to non-routable local ARP requests
- D) Randomizes the order of scanned ports across subnets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Scanners distinguish host-discovery controls from port-scanning controls so unreachable-looking hosts filtering ping probes can still be evaluated. Skipping discovery forces the engine to assume targets are live rather than aborting after unanswered liveness checks.

</details>

**Q3.** Which Transmission Control Protocol (`TCP`) control flag combination is asserted in an Nmap Xmas scan (`-sX`)?
- A) `FIN`, `PSH`, and `URG` (`0x29`)
- B) `SYN`, `ACK`, `FIN`, `PSH`, `RST`, and `URG` (`0x3F`)
- C) `FIN` and `ACK` (`0x11`)
- D) No flags set (`0x00`)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Inverse TCP scans construct non-standard control-flag combinations that violate normal handshake expectations in byte 13 of the TCP header. Named scan patterns correspond to specific bitmasks rather than asserting every available control bit.

</details>

**Q4.** Which TCP packet is transmitted by the scanner immediately after receiving `SYN+ACK` during a half-open SYN scan (`-sS`)?
- A) `ACK` to complete the 3-way handshake
- B) `FIN` to initiate a 4-way teardown
- C) `RST` to abort the connection before completion
- D) `PSH` to flush buffered application data

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Half-open scanning stops short of completing the TCP 3-way handshake once a server confirms reachability on an open port. Terminating before the final handshake step avoids passing an established session upward to the listening application.

</details>

**Q5.** Why is TCP Connect (`-sT`) the default Nmap scan for unprivileged users?
- A) Raw sockets bypass Operating System (`OS`) logging mechanisms
- B) Standard `connect()` system calls do not require elevated privileges
- C) It avoids sending any packets from the scanner IP address
- D) It is immune to detection by stateful firewalls

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Raw packet crafting bypasses standard kernel socket abstractions and therefore requires elevated OS privileges. Unprivileged execution falls back to the OS networking stack's standard connection system call, which completes full handshakes and leaves application logs.

</details>

**Q6.** Under RFC 793, how does a compliant **open** TCP port respond to an unsolicited `FIN`, `NULL`, or `Xmas` probe?
- A) Replies with `SYN+ACK`
- B) Replies with `RST+ACK`
- C) Silently drops the probe with no response
- D) Replies with `ICMP` Type 3, Code 3

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** RFC 793 defines asymmetric handling for unexpected TCP segments lacking `SYN`, `RST`, or `ACK`. Compliant open ports discard the anomalous segment silently, whereas closed ports signal refusal back to the sender.

</details>

**Q7.** Which Nmap port state appears **exclusively** during an Idle (Zombie) scan (`-sI`)?
- A) `open|filtered`
- B) `unfiltered`
- C) `closed|filtered`
- D) `filtered`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Side-channel scans that infer target behavior indirectly from a third-party counter cannot separate dropped probes from silent refusals. That ambiguity produces a dedicated combined state unique to indirect IP ID observation.

</details>

**Q8.** During a UDP scan (`-sU`), which response unambiguously classifies a target port as `closed`?
- A) `RST+ACK`
- B) `ICMP` Type 3, Code 3 (Port Unreachable)
- C) `ICMP` Type 3, Code 13 (Administratively Prohibited)
- D) Silent timeout

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** UDP is connectionless and lacks TCP's `RST` signaling, so reachability inference relies on network-layer error reporting. A transport-layer refusal appears as an ICMP unreachable message specifying the port, while administrative drops return different codes.

</details>

**Q9.** What is the primary purpose of a TCP `ACK` scan (`-sA`)?
- A) Identify open application ports without completing handshakes
- B) Determine whether a firewall is stateful or stateless (`filtered` vs. `unfiltered`)
- C) Extract service banners from encrypted endpoints
- D) Measure the exact hop count to a remote subnet

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Unsolicited acknowledgment segments probe how intermediary devices enforce session state rather than whether an application is listening. Stateful filters drop packets lacking tracked session context, whereas stateless paths allow them through to trigger stack resets.

</details>

**Q10.** Which pair of requirements must an intermediary host satisfy to function as a Zombie in an Idle scan (`-sI`)?
- A) Public Domain Name System (`DNS`) authority and randomized TCP Initial Sequence Numbers (`ISN`)
- B) Minimal background traffic and a predictable, globally incrementing IPv4 Identification (`IP ID`) field
- C) Open `ICMP` Type 8 replies and disabled Address Resolution Protocol caching
- D) Support for Stream Control Transmission Protocol (`SCTP`) and dynamic port forwarding

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Indirect scanning depends on observing single-packet counter increments between baseline and follow-up probes. Randomized identifiers (as recommended in RFC 7739) or concurrent background traffic obscure the correlation needed to infer remote port state.

</details>

**Q11.** In an Idle scan (`-sI`), a Zombie `IP ID` delta of `+2` after probing the target indicates which target port state?
- A) `closed`
- B) `filtered`
- C) `open`
- D) `unfiltered`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Each outbound packet emitted by a globally incrementing host advances its IPv4 identifier by one. Observing two increments reflects an extra unsolicited response provoked by the target alongside the scanner's own verification probe.

</details>

**Q12.** Which RFC 1812 behavior makes a full 65,535-port UDP scan substantially slower on many systems?
- A) Mandatory 3-way handshake retries on every datagram
- B) Rate limiting of outbound `ICMP` error messages (such as Port Unreachable)
- C) Automatic fragment reassembly at the transport layer
- D) Dynamic Time to Live (`TTL`) decrementing at Layer 2

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** RFC 1812 limits how frequently routers and operating systems emit ICMP error notifications to avoid bandwidth and CPU exhaustion. When scanners wait on throttled negative responses, full UDP sweeps slow drastically compared to TCP sweeps.

</details>

**Q13.** Which Nmap timing template represents the default balanced behavior when no `-T` option is specified?
- A) `-T1` (Sneaky)
- B) `-T2` (Polite)
- C) `-T3` (Normal)
- D) `-T4` (Aggressive)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Timing templates adjust inter-probe delay, parallelism, and timeout ceilings across a spectrum from slow evasion to rapid link saturation. The middle preset dynamically adapts pace to observed round-trip latency as the default baseline.

</details>

**Q14.** What does receiving a reply to an Nmap probe sent with `--badsum` (corrupt TCP checksum) most likely suggest?
- A) The target OS kernel intentionally disabled checksum verification
- B) An inline Intrusion Detection System (`IDS`), Intrusion Prevention System (`IPS`), firewall, or Web Application Firewall (`WAF`) answered without validating Layer 4 checksums
- C) The link layer encrypted the transport header automatically
- D) The scanner is operating over a local proxy chain

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Transport checksums verify header, payload, and pseudo-header integrity across endpoints, causing real OS kernels to discard corrupted segments silently. Any returned reply indicates an inline device interacting with packets before validating integrity checks.

</details>

**Q15.** What constraint governs custom IP fragment sizing when using Nmap's `--mtu` option?
- A) The value must be a power of 10
- B) The value must be a multiple of 8 bytes
- C) The value must exceed 1,500 bytes
- D) The value must match the target TCP Window Size

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** The IPv4 header encodes fragment offset in units of 8-byte blocks rather than individual bytes. Fragment-splitting parameters therefore require alignment to 8-byte boundaries to construct valid fragmented datagrams.

</details>

**Q16.** Which Nmap scan type sends an `INIT` chunk to enumerate telecom or Voice over IP (`VoIP`) services running over SCTP?
- A) `-sY`
- B) `-sZ`
- C) `-sW`
- D) `-sM`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** SCTP replaces TCP's 3-way handshake with a 4-way cookie-protected initiation sequence (`INIT`, `INIT-ACK`, `COOKIE-ECHO`, `COOKIE-ACK`). Scanning flags mirror TCP equivalents by probing either the initial setup message or the later cookie phase.

</details>

**Q17.** Which default initial IPv4 TTL value is classically associated with a standard Windows host (before router hop decrements)?
- A) `32`
- B) `64`
- C) `128`
- D) `255`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Each Layer 3 router hop decrements the IPv4 TTL field by one to prevent routing loops. Comparing observed TTL values against standard OS starting defaults helps estimate both OS family and approximate hop distance.

</details>

**Q18.** Which characteristic defines **passive** OS fingerprinting (such as with `p0f`)?
- A) Sends malformed TCP options to induce error responses
- B) Observes live existing network traffic without transmitting probes to the target
- C) Completes full Hypertext Transfer Protocol (`HTTP`) handshakes to read headers
- D) Requires raw socket spoofing through an idle Zombie host

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Fingerprinting distinguishes active probing from passive observation of ambient network metadata. Analyzing captured handshake characteristics avoids injecting probe traffic and reduces immediate visibility to target alerting.

</details>

**Q19.** Which egress-filtering standard mitigates IP source-address spoofing used in decoy and Idle scans?
- A) Best Current Practice (`BCP`) 38 / RFC 2827
- B) RFC 793 (TCP Specification)
- C) RFC 3168 (Explicit Congestion Notification)
- D) RFC 1918 (Private Address Allocation)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Egress filtering validates that outbound packets carry source IP addresses legitimately assigned to the originating network segment. Blocking spoofed source addresses prevents both decoy obfuscation and blind third-party bouncing.

</details>

**Q20.** Which proxy-chain constraint affects Nmap when routing authorized scans through standard Socket Secure (`SOCKS`) or HTTP proxies?
- A) Only raw socket UDP scans can traverse SOCKS proxies
- B) Typically only full TCP Connect (`-sT`) scans function cleanly across standard proxies
- C) OS fingerprinting (`-O`) becomes more accurate over multi-hop relays
- D) ARP pings (`-PR`) are automatically tunneled to remote subnets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Application-level HTTP and SOCKS proxies forward stream sockets rather than arbitrary raw Layer 2, Layer 3, or Layer 4 packets. Consequently, scans requiring raw packet injection or link-layer broadcasts fail to traverse standard proxy hops.

</details>

---

## Part B — Scenario-Based Questions (Q21–Q25)

**Q21.** During an authorized assessment of `192.0.2.50`, an analyst already confirmed open web services via a browser. Running an inverse Xmas scan (`-sX`) reports every scanned port as `closed`. What is the most accurate conclusion?
- A) A stateful firewall silently dropped all inbound probes
- B) The host likely runs a non-RFC-793-compliant stack (such as Windows or Cisco IOS) that returns `RST` for invalid probes even on open ports
- C) Every service stopped listening immediately before the scan
- D) The scanner lacks administrative privileges for raw sockets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Certain operating systems deviate from RFC 793 by resetting anomalous TCP segments regardless of port state. Consistent closed readings on known-active services indicate stack non-compliance rather than absence of listeners.

</details>

**Q22.** An analyst records a Zombie printer's `IP ID` at `41200`, directs a spoofed probe toward `198.51.100.20` on TCP port `8443`, and observes the Zombie's `IP ID` at `41201`. How should the port state be classified?
- A) `open`
- B) `unfiltered`
- C) `closed|filtered`
- D) `open|filtered`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** A single increment on a sequential identifier shows the intermediary answered only the analyst's own check probe. Because silent firewall drops and target resets both suppress extra intermediary packets, the resulting state remains ambiguous.

</details>

**Q23.** A defender reviewing packet captures from `203.0.113.15` observes `SYN` replies carrying `TTL=119`. Assuming no Network Address Translation (`NAT`) or middlebox rewrites TTL, what is the best OS and hop-count estimate?
- A) Linux host approximately 9 hops away
- B) Windows host approximately 9 hops away
- C) Cisco IOS appliance approximately 9 hops away
- D) Windows host approximately 55 hops away

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Estimating hop distance involves subtracting the observed TTL from the next higher canonical OS default (`64`, `128`, or `255`). Middleboxes, NAT devices, or custom kernel parameters can alter starting values, so supplementary indicators improve confidence.

</details>

**Q24.** An analyst runs an ACK scan (`-sA`) against TCP ports `22`, `80`, and `443` on `192.0.2.30`. Ports `22` and `443` return no response, while port `80` returns `RST`. What does this indicate?
- A) Port `80` is definitely open and serving HTTP
- B) Ports `22` and `443` are confirmed closed
- C) Port `80` is `unfiltered` (reachable without stateful blocking), while `22` and `443` are `filtered`
- D) All three ports are open behind a load balancer

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Acknowledgment probes reveal filtering boundaries without distinguishing listening applications from inactive ports. Dropped probes point to stateful or policy blocking, whereas returning resets only confirm uninterrupted reachability to the host stack.

</details>

**Q25.** A security engineer wants to test whether an enterprise Access Control List (`ACL`) mistakenly trusts inbound traffic originating from a DNS server source port (`53`) without statefully tracking sessions. Which defensive validation concept applies?
- A) Verifying stateful inspection rather than allowing traffic solely on source port `53`
- B) Disabling TCP checksum verification on perimeter routers
- C) Switching all DNS traffic from UDP to SCTP
- D) Replacing firewall ACLs with looser IP source routing rules

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Stateless ACL rules that trust fixed source ports can be bypassed by any sender setting the matching source port field. Stateful inspection ties return traffic to verified outbound session records rather than isolated header fields.

</details>

---

## Part C — Concept-Differentiation Questions (Q26–Q30)

**Q26.** How does a Maimon scan (`-sM`) differ in probe construction from a FIN scan (`-sF`)?
- A) `-sM` sets `FIN+ACK` (`0x11`), whereas `-sF` sets only `FIN` (`0x01`)
- B) `-sM` sets all six classic TCP flags, whereas `-sF` sets none
- C) `-sM` uses UDP datagrams, whereas `-sF` uses raw TCP segments
- D) `-sM` relies on `INIT` chunks, whereas `-sF` relies on `ABORT` chunks

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Inverse TCP scan variants share the goal of eliciting asymmetric responses from RFC 793-compliant stacks while differing in the exact control bits asserted. Checking the specific bitmask differentiates single-flag probes from combined teardown-style probes.

</details>

**Q27.** What distinguishes **active** banner grabbing from **passive** banner grabbing?
- A) Active banner grabbing inspects archived third-party indexes; passive banner grabbing connects directly to target sockets
- B) Active banner grabbing directly initiates connections to read service responses; passive banner grabbing consults third-party repositories or sniffed traffic without touching the target
- C) Active banner grabbing works only at Layer 2; passive banner grabbing requires elevated raw sockets
- D) There is no operational difference; both always generate authentication logs

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Service fingerprinting balances fidelity against observability by either querying endpoints directly or consulting pre-collected repositories and passive captures. Direct interaction yields current version data while generating connection telemetry.

</details>

**Q28.** How does an Nmap Window scan (`-sW`) differ from an ACK scan (`-sA`)?
- A) `-sW` sends `SYN` instead of `ACK`
- B) Both transmit `ACK` probes, but `-sW` inspects the returned `RST` TCP Window Size field to infer state on certain legacy stacks
- C) `-sW` operates exclusively on IPv6 networks
- D) `-sA` reports `closed|filtered`, while `-sW` reports only `unfiltered`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Although two scan types may share identical outbound probe flags, they differ in which header field of the reply is parsed for classification. Historical OS buffer-handling quirks once exposed additional state clues inside reset headers.

</details>

**Q29.** How does **Loose Source Routing (`LSR`)** differ from **Strict Source Routing (`SSR`)** in IPv4 options?
- A) `LSR` requires an exact, unbroken list of every hop; `SSR` permits unlisted intermediate routers
- B) `LSR` specifies mandatory waypoints while permitting intermediate routers; `SSR` mandates an exact hop sequence and drops if any hop is unreachable
- C) `LSR` encrypts packet payloads; `SSR` authenticates packet checksums
- D) `LSR` applies only to UDP; `SSR` applies only to ICMP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** IPv4 source routing options govern whether intermediate forwarding devices may choose alternate paths between designated waypoints. Modern routers disable source routing by default to prevent path manipulation and filtering bypasses.

</details>

**Q30.** How does `ICMP` Type 3, Code 3 differ from `ICMP` Type 3, Code 13 in Nmap port-state classification?
- A) Code 3 indicates `filtered`; Code 13 indicates `open`
- B) Code 3 (Port Unreachable) indicates `closed`; Code 13 (Administratively Prohibited) indicates `filtered`
- C) Code 3 applies only to TCP; Code 13 applies only to ARP
- D) Both codes always indicate `unfiltered`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** ICMP Type 3 divides unreachable conditions into specific numeric codes reflecting either missing endpoints or administrative policy enforcement. Scanners map missing-port errors differently from policy denials to separate host refusal from packet filtering.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

[Module Notes](./README.md) | [Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) | [Prev: Module 02 Practice Exam](../Module%2002/PRACTICE_EXAM.md) | [Next: Module 04 Practice Exam](../Module%2004/PRACTICE_EXAM.md)

</div>
