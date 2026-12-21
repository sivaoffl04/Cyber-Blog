# CEH v13 — Module 08: Sniffing — Important & Common Questions

[Module 08 Guide](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH v13 Hub](../README.md) • [Exam Pattern & Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

> **Blueprint v5.0 Honest Framing:** Certified Ethical Hacker (CEH) v13 (312-50) places **Module 08 (`Sniffing`)** inside **Domain 4 — Network & Perimeter Hacking: `30 / 125 questions (24.0% / 24%)` | HIGH #1 Priority** — the **largest domain on the entire exam!** That 30-question pool is **shared across Modules 08–12** (Sniffing, Social Engineering, Denial-of-Service, Session Hijacking, and Evading IDS/Firewalls). Mastering Layer-2 mechanics and the switch-hardening dependency chain pays off across multiple modules.

---

## High-Yield Facts Table

| Topic / Control | Core Behavior | Primary Defense / Replacement |
| :--- | :--- | :--- |
| **Hub (Layer 1) vs. Switch (Layer 2)** | Hub repeats to all ports (1 collision domain); switch isolates unicast (1 collision domain/port, 1 broadcast domain/VLAN) | Use managed switches + VLAN segmentation |
| **Promiscuous vs. Monitor Mode** | Wired NIC reads all arriving frames vs. wireless 802.11 reads raw radio frames unassociated | Switch hardening, WPA3, rogue-sensor monitoring |
| **Passive vs. Active Sniffing** | Listen only (hub/SPAN/TAP) vs. inject frames to redirect switched flows | Layer-2 trust controls + Network Detection & Response (NDR) |
| **Cleartext Ports** | HTTP (80), FTP (20/21), Telnet (23), SMTP (25), POP3 (110), IMAP (143), SNMPv1/v2c (161/162), LDAP (389) | HTTPS/TLS 1.3 (443), SFTP/SSHv2 (22), SMTPS (465/587), POP3S (995), IMAPS (993), SNMPv3 (`authPriv`), LDAPS (636) |
| **MAC Flooding (CAM Overflow)** | Fills switch CAM table; switch commonly **fails open** like a hub | **Port Security** (max MAC limit + violation action) |
| **DHCP Starvation / Rogue DHCP** | Exhausts lease pool (DoS) / issues fake gateway or DNS (MitM) | **DHCP Snooping** (trusted uplink vs. untrusted user ports + rate limit) |
| **ARP Poisoning (Spoofing)** | Exploits stateless/unauthenticated IP-to-MAC resolution | **Dynamic ARP Inspection (DAI)** *(requires DHCP Snooping DB!)* |
| **DNS Spoofing / Cache Poisoning** | On-path racing reply / corrupting recursive resolver cache | **DNSSEC** + source-port randomization + DoT/DoH |
| **SPAN vs. Passive Optical TAP** | Switch mirror (uses CPU, may drop/omit errors) vs. inline optical splitter (zero load, full-duplex, preserves errors) | Match TAP for critical core links; SPAN for flexible triage |
| **Capture vs. Display Filters** | BPF limits what gets *saved* (`tcpdump`) vs. hides/shows already-captured packets (Wireshark) | Combine `tcpdump`, `tshark`, and Zeek structured logs |

---

## 12 Important & Commonly Tested Questions

### 1. Why does passive sniffing work out of the box on a hub but fail for unicast on a switch?
A **hub** shares one collision domain and repeats every frame out all ports. A **switch** forwards unicast traffic strictly toward the learned destination MAC port, so observers see only their own traffic, broadcasts, and multicasts unless mirrored or actively redirected.

### 2. What is the difference between promiscuous mode and monitor mode?
**Promiscuous mode** disables destination-MAC filtering on a wired Ethernet NIC so all arriving frames pass to the OS stack. **Monitor mode** captures raw wireless 802.11 frames across radio channels without associating to an access point.

### 3. Which cleartext protocols should be prioritized for replacement on enterprise LANs?
Retire **Telnet (23)**, **FTP (20/21)**, **HTTP (80)**, **POP3 (110)**, **IMAP (143)**, **SMTP unencrypted (25)**, **LDAP (389)**, and **SNMPv1/v2c (161/162)** in favor of **SSHv2/SFTP**, **HTTPS (TLS 1.3)**, **POP3S/IMAPS/SMTPS**, **LDAPS**, and **SNMPv3 (`authPriv`)**.

### 4. What happens when a switch CAM table overflows during MAC flooding?
Instead of powering off, classic switches often **fail open** and broadcast unicast traffic across all ports on the VLAN, turning the switch into a hub-like broadcast domain for unicast leakage. **Port Security** caps learned MAC addresses per port to block this.

### 5. How do DHCP starvation and a rogue DHCP server differ?
**DHCP starvation** exhausts the IP lease pool (a DoS impact), whereas a **rogue DHCP server** replies first with crafted gateway or DNS parameters to position itself as a **Man-in-the-Middle (MitM)**. Remember the 4-step **DORA** exchange: **D**iscover → **O**ffer → **R**equest → **A**cknowledge.

### 6. Why must DHCP Snooping be enabled before Dynamic ARP Inspection (DAI)?
**DAI** inspects ARP packets on untrusted access ports and verifies IP-to-MAC mappings against the **DHCP Snooping Binding Database** (or static ARP ACLs). Without Snooping building that trusted table, DAI cannot distinguish legitimate leases from forged ARP announcements.

### 7. What role does IP Source Guard (IPSG) add alongside Port Security and DAI?
**IPSG** uses the same DHCP Snooping Binding Database to ensure untrusted access ports transmit only their leased source IP addresses. Together, Port Security, DHCP Snooping, DAI, and IPSG form the core Layer-2 hardening suite.

### 8. How do on-path DNS spoofing and DNS cache poisoning differ, and what protects integrity?
On-path spoofing races forged replies from an existing MitM position, while cache poisoning corrupts a recursive resolver's stored entries remotely. **DNSSEC** cryptographically signs DNS records so validating resolvers reject tampered responses; **DoT/DoH** additionally encrypt DNS transport.

### 9. When should defenders choose a Network TAP instead of SPAN / port mirroring?
Use a **passive optical Network TAP** when high-speed full-duplex links require zero switch CPU overhead, guaranteed capture of malformed Layer-1/2 frames, and physical one-way isolation (no return transmit path). SPAN is cheaper and convenient for temporary troubleshooting on lower-load links.

### 10. How do capture filters and display filters work across Wireshark, `tcpdump`, and `tshark`?
A **BPF capture filter** (such as `port 53` in `tcpdump`) decides what is written to disk up front. A **display filter** (such as `ip.addr == 192.0.2.25` or `arp.opcode == 2` in Wireshark/`tshark`) filters only what is shown from an already-captured dataset, while **Zeek** outputs structured logs (`conn.log`, `dns.log`, `ssl.log`).

### 11. How does the ping method detect a host running in promiscuous mode?
Defenders send an ICMP Echo Request to the suspect's **real IP** paired with a **fake destination MAC**. Normal NICs discard it in hardware, while a promiscuous NIC passes it upward, prompting an ICMP Echo Reply from the OS stack.

### 12. With 85%+ of enterprise traffic encrypted under TLS 1.3, how do modern SOCs detect anomalies?
**AI-assisted NDR** relies on behavioral metadata instead of decrypting every payload: east-west flow baselines, encrypted handshake fingerprints (**JA3/JA4**), and DNS query anomalies. Deterministic Layer-2 switch controls still stop spoofing at the port first.

---

## Top 5 Common Exam Traps

1. **Believing CAM overflow crashes or shuts down a switch:** Classic switches **fail open** and flood frames like a hub—enabling Port Security prevents saturation.
2. **Picking Port Security to fix ARP poisoning:** Port Security limits MAC *count*; **DAI** (backed by **DHCP Snooping**) validates MAC-to-IP ARP mappings.
3. **Forgetting DAI's prerequisite:** Always confirm **DHCP Snooping** is enabled first (with trusted uplinks facing authorized DHCP servers) before turning on **DAI** or **IPSG**.
4. **Confusing capture filters with display filters:** Capture filters (BPF) drop unmatched packets *before saving*; display filters merely hide packets *already saved*.
5. **Assuming HTTPS alone defeats DNS spoofing:** TLS protects HTTP confidentiality after resolution, whereas **DNSSEC** verifies the authenticity of DNS answers before connections start.

---

## Must-Memorize Quick Checklist

- [ ] Contrast **Hub** (L1, shared collision domain) vs. **Switch** (L2, per-port collision, per-VLAN broadcast) vs. **Router** (L3, separates broadcast domains).
- [ ] Separate **Promiscuous mode** (wired) from **Monitor mode** (802.11 wireless), and **Passive** from **Active** sniffing.
- [ ] Memorize **cleartext ports → encrypted replacements** (21, 23, 25, 80, 110, 143, 161/162, 389 → SFTP, SSHv2, SMTPS, HTTPS, POP3S, IMAPS, SNMPv3, LDAPS).
- [ ] Map the **Layer-2 defense chain**: **Port Security** (MAC flooding) → **DHCP Snooping** (starvation/rogue DHCP, trusted vs. untrusted) → **DAI** (ARP poisoning) + **IPSG** (IP spoofing).
- [ ] Recall **DORA** (`Discover → Offer → Request → Acknowledge`) and distinguish starvation (DoS) vs. rogue DHCP (MitM).
- [ ] Know **DNSSEC** for DNS record integrity and disabling **LLMNR/NBT-NS** via GPO on local subnets.
- [ ] Compare **SPAN** (switch resource, possible drops) vs. **Passive Optical TAP** (line rate, error frames, data diode).
- [ ] Use **BPF capture filters** (`tcpdump`), **display filters** (Wireshark/`tshark`, RFC 5737 test ranges), and **Zeek** structured logs.
- [ ] Describe the **ping sniffer-detection test** (real IP + invalid MAC).
- [ ] Explain **TLS 1.3 + AI-assisted NDR** metadata inspection (flow baselines, JA3/JA4, DNS anomalies).

---

<div align="center">

[⬅️ Previous: Module 07 — Malware Threats](../Module%2007/PRACTICE_EXAM.md) • [📖 Module 08 Guide](./README.md) • [📝 Practice Exam](./PRACTICE_EXAM.md) • [Next: Module 09 — Social Engineering ➡️](../Module%2009/PRACTICE_EXAM.md)

</div>
