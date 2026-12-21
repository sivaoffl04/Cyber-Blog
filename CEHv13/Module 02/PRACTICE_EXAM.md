<div align="center">

# CEH v13 — Module 02 Practice Exam: Footprinting and Reconnaissance

### Blueprint Domain 2 (17% | ~21 of 125 Questions, shared M02–M04) • 30 Original Practice Questions

[![Module](https://img.shields.io/badge/Module-02%20of%2020-0078D4?style=for-the-badge)](./README.md)
[![Questions](https://img.shields.io/badge/Practice-30%20MCQs-10b981?style=for-the-badge)](#part-a--20-multiple-choice-questions-q1q20)
[![Blueprint](https://img.shields.io/badge/Blueprint-v5.0%20Domain%202-7c3aed?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

[📘 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🎯 Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **100% original educational practice questions aligned to CEH Exam Blueprint v5.0.**
> No leaked, copyrighted, or verbatim exam items are included. All examples are strictly defensive and educational, using documentation-reserved RFC 5737 IPv4 ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`) and reserved example domains.

---

## Exam Instructions

- **Part A (Q1–Q20):** Core multiple-choice knowledge checks.
- **Part B (Q21–Q25):** Practitioner scenario-based questions.
- **Part C (Q26–Q30):** Concept-differentiation questions targeting commonly confused pairs.
- Complete all 30 questions before reviewing the conceptual explanations at the end of this file.

---

## Part A — 20 Multiple-Choice Questions (Q1–Q20)

**Q1.** Which three target intelligence categories form the core security blueprint produced during structured footprinting?
- A) Organizational, Network, and System intelligence
- B) Cryptographic, Physical, and Biometric telemetry
- C) Forensic, Financial, and Payroll archives
- D) Wireless, Satellite, and Firmware images

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Structured footprinting organizes gathered exposure facts across people/business context, external network boundaries, and host/application technologies. Grouping discoveries into these three pillars produces an actionable baseline for scoping later assessment phases.

</details>

**Q2.** Which reconnaissance activity is strictly **passive**, generating zero packets toward target infrastructure?
- A) Querying the target's authoritative Domain Name System (DNS) server directly
- B) Reviewing cached service banners and snapshots in Shodan, Censys, or the Wayback Machine
- C) Sending Hypertext Transfer Protocol (HTTP) requests to discover live directories
- D) Calling the target's IT helpdesk to confirm ticketing portal names

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Passive reconnaissance relies solely on third-party caches, registries, and previously indexed data so zero packets reach target logs. Direct DNS lookups, live web requests, and human calls interact with target assets and cross into active footprinting.

</details>

**Q3.** During an authorized exposure audit of `example.com`, an analyst wants public PDF documents indexed under the domain while excluding archived URLs. Which safe search-operator query expresses that filter?
- A) `related:example.com cache:pdf`
- B) `site:example.com filetype:pdf -inurl:archive`
- C) `intext:example.com link:archive`
- D) `allintitle:pdf example.com`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Search operators combine domain scoping, file-type filtering, and exclusion rules to narrow public exposure audits safely. Separating URL-path filters from legacy link or similarity operators ensures precise query intent.

</details>

**Q4.** How do meta search engines assist Open-Source Intelligence (OSINT) analysts differently from standard single-provider search engines?
- A) They perform authenticated zone transfers over port 53
- B) They aggregate results across multiple upstream engines simultaneously while reducing direct requester exposure to each provider
- C) They automatically patch misconfigured web portals
- D) They bypass login authentication on private corporate intranets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Meta search engines query multiple upstream indexes together while limiting direct correlation between the requester and each individual provider. They remain passive discovery aids rather than active network or authentication tools.

</details>

**Q5.** Why are Censys X.509 Transport Layer Security (TLS) certificate records and Certificate Transparency (CT) logs such as `crt.sh` high-value passive sources during external asset discovery?
- A) They expose plaintext administrator passwords stored inside web sessions
- B) Subject Alternative Names (SANs) and append-only issuance logs reveal active and historical hostnames without contacting target servers
- C) They reveal private signing keys held on hardware security modules
- D) They disable firewall logging across cloud load balancers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Certificate Transparency logs and internet-wide certificate indexes expose hostnames embedded in SAN fields without touching live target servers. Defenders monitor those same public logs to spot shadow subdomains or unexpected certificate issuance early.

</details>

**Q6.** Which Shodan filter restricts pre-indexed service banner results to a specific documentation Classless Inter-Domain Routing (CIDR) prefix such as `198.51.100.0/24`?
- A) `net:198.51.100.0/24`
- B) `site:198.51.100.0/24`
- C) `ext:198.51.100.0/24`
- D) `cache:198.51.100.0/24`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Banner-indexing engines provide dedicated filters for CIDR ranges, organizations, ports, and products to scope passive exposure lookups accurately. General web-search operators do not filter pre-collected IP banner datasets.

</details>

**Q7.** Which pair of public business OSINT sources most reliably reveals subsidiary structures, firewall/cloud vendor stacks, and vendor dependencies without sending probes to the company?
- A) Local printer logs and encrypted internal chat backups
- B) Public job-board postings and Securities and Exchange Commission (SEC) EDGAR regulatory filings (`10-K`, `10-Q`, `8-K`)
- C) Direct port probes and badge-cloning logs
- D) Private intranet dashboards and router console captures

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Public hiring descriptions and mandatory financial filings routinely disclose technologies, vendors, mergers, and security tooling indirectly. Reviewing public organizational disclosures requires no interaction with technical systems.

</details>

**Q8.** A corporate intranet requiring employee single sign-on credentials and a paywalled academic journal belong to which region of the web?
- A) Surface Web
- B) Deep Web
- C) Dark Web overlay network
- D) Certificate Transparency log

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Web taxonomy distinguishes publicly indexed pages, login- or paywall-gated content, and encrypted overlay networks. Most gated corporate and academic resources reside in the deep web rather than dark-web overlays.

</details>

**Q9.** Why do defenders run offline website mirroring tools such as HTTrack or GNU Wget against public staging mirrors during an approved audit?
- A) To encrypt outgoing server responses automatically
- B) To inspect HTML comments, client-side script references, and naming patterns locally without repeatedly hammering live servers
- C) To perform unauthenticated DNS zone transfers
- D) To overwrite remote web server configurations

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Offline mirroring archives public web assets once so structural review happens locally with minimal repeated traffic to production systems. It assists static exposure review rather than server encryption or configuration changes.

</details>

**Q10.** Which tool pair is commonly used to inspect Exchangeable Image File Format (EXIF) metadata, author usernames, internal paths, and software versions embedded inside published documents and images?
- A) `ExifTool` and `FOCA`
- B) `tracert` and `pathping`
- C) `whois` and `nslookup`
- D) `STIX` and `TAXII`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Document metadata reveals authoring identities, toolchains, internal directories, and geolocation tags left inside public files. Dedicated metadata parsers inspect embedded tags locally or across published document sets.

</details>

**Q11.** Because each Mail Transfer Agent (MTA) prepends its own header at the top of an email message, in what order must an analyst read `Received:` headers to trace the delivery path chronologically?
- A) Top to bottom, trusting only the first header
- B) Bottom to top, keeping in mind that headers added outside the organization's trust boundary can be forged
- C) Alphabetically by hostname
- D) From the `Subject:` field downward only

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Each relay prepends routing context above prior entries, making bottom-to-top inspection mandatory for delivery-path reconstruction. Trust boundaries matter because entries generated below an internal trusted relay may be spoofed.

</details>

**Q12.** Which Sender Policy Framework (SPF, RFC 7208) qualifier in a domain's `TXT` record instructs receivers to enforce a **hard fail** for unauthorized sending servers?
- A) `~all`
- B) `-all`
- C) `+all`
- D) `?all`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Email authorization frameworks define policy qualifiers ranging from permissive monitoring to strict rejection of unapproved sending infrastructure. Hard-fail declarations signal receivers to treat non-listed sources as unauthorized.

</details>

**Q13.** How does DomainKeys Identified Mail (DKIM, RFC 6376) enable receiving mail servers to verify message integrity and sender-domain authenticity?
- A) By forcing recipients to load a `1×1` remote tracking pixel
- B) By cryptographically signing selected headers and body content and publishing the verification public key under `._domainkey` DNS `TXT` records
- C) By listing allowed IPv4 ranges inside `PTR` records
- D) By routing outbound mail through WHOIS proxy servers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Cryptographic mail signing protects header and body integrity in transit and ties messages to a domain-published public key. Separating signing from IP-allowlisting enables verification even across forwarded paths.

</details>

**Q14.** Which Domain-based Message Authentication, Reporting, and Conformance (DMARC, RFC 7489) policy setting only **monitors and reports** failures without blocking or quarantining spoofed mail?
- A) `p=reject`
- B) `p=quarantine`
- C) `p=none`
- D) `p=strict`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Alignment frameworks allow gradual rollout from observation-only reporting to quarantine and outright rejection of failing messages. Monitoring policies supply visibility but do not block spoofed mail on their own.

</details>

**Q15.** What metadata can an embedded `1×1` transparent email tracking pixel (web bug) expose when a recipient's mail client automatically loads remote images?
- A) Disk encryption recovery keys and local browser bookmarks
- B) Recipient IP address, message open time, frequency, and `User-Agent` details
- C) Private X.509 signing certificates for outbound TLS
- D) Internal database table schemas

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Remote image resources generate outbound HTTP fetches whenever clients render them automatically, disclosing network and client timing metadata. Blocking automatic external image loading mitigates passive read-receipt tracking.

</details>

**Q16.** Over which protocol and port does standard WHOIS (RFC 3912) query registrars and registries, and what commonly limits visible registrant contact fields today?
- A) User Datagram Protocol (UDP) port 53; DNS Security Extensions (DNSSEC)
- B) Transmission Control Protocol (TCP) port 43; WHOIS privacy proxies and General Data Protection Regulation (GDPR) redaction
- C) TCP port 25; Sender Policy Framework alignment
- D) UDP port 123; Network Time Protocol synchronization

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Registry lookups operate over dedicated text-query protocols and face privacy redactions enforced by registrars and privacy regulations. Assessors account for masked fields while noting expiry status and authoritative nameserver ownership.

</details>

**Q17.** Which Regional Internet Registry (RIR) delegates IP address and Autonomous System Number (ASN) allocations across **Europe, the Middle East, and parts of Central Asia**?
- A) American Registry for Internet Numbers (ARIN)
- B) Asia-Pacific Network Information Centre (APNIC)
- C) Réseaux IP Européens Network Coordination Centre (RIPE NCC)
- D) Latin America and Caribbean Network Information Centre (LACNIC)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Global address allocation flows from IANA down to five geographically assigned Regional Internet Registries. Matching regions correctly ensures accurate attribution of external IP blocks and Autonomous System ownership.

</details>

**Q18.** Which DNS record maps an IP address back to a hostname during a reverse DNS lookup?
- A) Mail Exchange (`MX`)
- B) Pointer (`PTR`)
- C) Canonical Name (`CNAME`)
- D) Service (`SRV`)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** DNS separates forward hostname resolution, reverse IP-to-name mapping, mail routing, service location, and alias records. Distinguishing each record type prevents misinterpreting lookup results during network mapping.

</details>

**Q19.** Which transport port and request type execute a DNS Zone Transfer to synchronize an entire zone between primary and secondary authoritative nameservers?
- A) UDP port 53 with an `SOA` query
- B) TCP port 53 with an `AXFR` request
- C) TCP port 43 with a `PTR` request
- D) UDP port 161 with an `MX` query

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Standard short DNS queries favor connectionless UDP, whereas zone synchronization and oversized responses rely on TCP. Unrestricted zone transfers expose full internal zone inventories to external observers.

</details>

**Q20.** What happens at an intermediate IPv4 router during a traceroute when a packet's Time to Live (TTL) decrements to `0`?
- A) The router doubles the TTL and forwards the packet silently
- B) The router drops the packet and sends Internet Control Message Protocol (ICMP) Type 11 (Time Exceeded) back to the sender
- C) The router establishes an encrypted TLS tunnel to the source host
- D) The router returns an ICMP Echo Reply representing the final destination

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Hop-by-hop path discovery relies on routers decrementing packet lifetime counters and emitting expiry notifications when counters hit zero. That predictable error response reveals intermediate routing hops along the delivery path.

</details>

---

## Part B — 5 Scenario-Based Questions (Q21–Q25)

**Q21.** Under strict pre-engagement rules for `example.org`, an analyst may gather public asset intelligence **without sending a single packet** to `example.org` infrastructure. Which workflow complies completely?
- A) Send direct queries to the client's authoritative nameserver and crawl the live site with a mirroring tool
- B) Inspect `crt.sh` Certificate Transparency logs, Wayback Machine snapshots, and public regulatory filings
- C) Call the reception desk to verify internal mail gateway hostnames
- D) Run active dictionary-based subdomain checks against `203.0.113.5`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Zero-contact scoping allows only third-party repositories, archived snapshots, and public filings that generate no traffic to client hosts. Authoritative lookups, live crawling, or human contact violate strictly passive rules.

</details>

**Q22.** An external audit flags that a company's public authoritative DNS server at `203.0.113.10` responds to arbitrary zone-transfer requests and reveals internal RFC 1918 staging names. Which pair of engineering defenses resolves both exposures?
- A) Block UDP port 53 globally and list internal hostnames inside `robots.txt`
- B) Restrict `AXFR` strictly to authorized secondary nameserver IPs and deploy Split-Horizon (Split-Brain) DNS
- C) Set DMARC to `p=none` and disable all `MX` records
- D) Replace `TXT` records with `PTR` records across the public zone

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Effective DNS hygiene restricts zone transfers strictly to approved secondary servers while isolating private internal records from public views. Blocking normal UDP DNS or using crawler hint files fails to close zone-exposure risks.

</details>

**Q23.** A SOC analyst examines a suspected spoofed invoice showing mismatched `From:`, `Return-Path:`, and `Reply-To:` headers along with four `Received:` entries. How should the analyst verify the earliest relay hop and harden the domain against future spoofing?
- A) Read `Received:` headers top-to-bottom and publish `+all` in SPF
- B) Read `Received:` headers bottom-to-top to find the earliest trusted relay, and enforce aligned SPF/DKIM with DMARC `p=reject`
- C) Ignore `Authentication-Results` and rely solely on embedded web bugs
- D) Delete public DKIM keys so mail servers skip signature verification

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Accurate email forensics reconstructs hops chronologically upward from the earliest trusted relay while pairing SPF/DKIM alignment with enforcing DMARC policies. Observation-only policies or weak allowlists leave lookalike spoofing active.

</details>

**Q24.** A perimeter firewall blocks inbound ICMP and high-port UDP probes toward `192.0.2.0/24`, causing default `tracert` and `traceroute` runs to stall mid-path. Which utility maps hops past that filter, and which public routing system confirms all CIDR prefixes owned by the organization's ASN?
- A) `tcptraceroute` using TCP SYN probes (e.g., port 80/443), paired with public Border Gateway Protocol (BGP) routing views
- B) `whois` over UDP port 53, paired with `robots.txt`
- C) `ExifTool`, paired with reverse image search
- D) `pathping` on port 43, paired with SMTP relays

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** When firewalls discard ICMP or high-port UDP path probes, TCP-based tracing mimics permitted web traffic to map reachable hops. Autonomous System routing records confirm aggregate CIDR boundaries and upstream carrier relationships.

</details>

**Q25.** An analyst uses an AI-assisted OSINT aggregator to correlate public records, code-repository commits, and corporate mentions before drafting a footprinting report. Which safeguard prevents scope corruption and accidental exposure?
- A) Trust every AI-suggested domain and IP without checking primary registries or ownership
- B) Paste confidential client scope sheets into unapproved external AI tools for summarization
- C) Cross-verify every AI-synthesized asset against authoritative DNS/RIR/CT records and keep confidential RoE data out of unapproved external models
- D) Treat public GitHub secret leaks as acceptable because repository traffic is encrypted

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Automated OSINT correlation accelerates synthesis yet risks hallucinated infrastructure and accidental leakage of engagement details. Primary-registry verification and strict data boundaries keep scoping accurate and confidential.

</details>

---

## Part C — 5 Concept-Differentiation Questions (Q26–Q30)

**Q26.** Which distinction accurately separates `robots.txt` from real web access control?
- A) `robots.txt` enforces cryptographic login verification, whereas `sitemap.xml` blocks search crawlers
- B) `robots.txt` only gives polite indexing guidance to crawlers and never enforces authentication—listing sensitive routes there can actually expose them
- C) `robots.txt` blocks all HTTP requests from unapproved IP ranges automatically
- D) `sitemap.xml` encrypts static HTML pages before browsers render them

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Crawler-directive files express indexing preferences purely on an honor basis and enforce zero authentication controls. Sensitive routes require real server-side authorization rather than obscurity inside public hint files.

</details>

**Q27.** How does **Split-Horizon (Split-Brain) DNS** differ from **DNS over TLS (DoT) / DNS over HTTPS (DoH)** and **DNSSEC**?
- A) Split-Horizon separates internal and external DNS views; DoT/DoH encrypt DNS queries in transit; DNSSEC cryptographically signs records to validate integrity and origin
- B) DoT/DoH separate internal from external zones, whereas Split-Horizon replaces TLS certificates
- C) DNSSEC hides public IPv4 addresses inside WHOIS proxies, whereas DoT restricts `AXFR` transfers
- D) All three controls serve purely as search-engine indexing files

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** DNS protection layers solve distinct problems: view separation controls visibility, encrypted transports protect query privacy, and cryptographic signing verifies authenticity. Treating those controls as interchangeable creates architectural gaps.

</details>

**Q28.** Which pairing correctly differentiates `CAA`, `TXT`, and `CNAME` DNS records?
- A) `CAA` maps IP addresses to hostnames; `TXT` handles zone transfers; `CNAME` assigns mail priority
- B) `CAA` restricts which Certificate Authorities may issue TLS certificates for a domain; `TXT` carries policies like SPF/DKIM/DMARC and verification tokens; `CNAME` aliases one hostname to another
- C) `TXT` blocks unauthorized CAs; `CNAME` verifies digital signatures; `CAA` defines reverse lookups
- D) All three records exist exclusively for internal RFC 1918 networks

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Domain records enforce distinct governance roles across certificate issuance authorization, policy/verification strings, and hostname aliasing. Deploying the right record prevents unauthorized certificates and spoofed mail cleanly.

</details>

**Q29.** How do default **Windows `tracert`** and **Linux `traceroute`** differ in probe protocol and final-destination reply signal?
- A) Both transmit TCP port 443 probes and expect ICMP Redirect replies
- B) Windows `tracert` sends ICMP Echo Requests expecting ICMP Echo Reply (Type 0), whereas Linux `traceroute` sends UDP probes to high ports (`33434–33534`) expecting ICMP Port Unreachable (Type 3, Code 3)
- C) Linux `traceroute` sends ICMP Echo Requests expecting Type 0, whereas Windows `tracert` sends WHOIS queries over port 43
- D) Windows `tracert` increments TTL at every hop, whereas Linux `traceroute` skips intermediate routers entirely

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Operating-system traceroute implementations differ in default transport protocol and expected destination error or reply codes. Recognizing those defaults clarifies why firewalls treat Windows and Linux path probes differently.

</details>

**Q30.** Which description accurately differentiates `subfinder` / `theHarvester` from `Maltego` and `DNSenum` / `DNSRecon`?
- A) `subfinder` and `theHarvester` are passive-first public-source aggregators; `Maltego` visualizes relationships through API Transforms; `DNSenum` and `DNSRecon` actively audit DNS records and reverse lookups
- B) `Maltego` performs only offline metadata stripping, whereas `subfinder` executes authenticated email decryption
- C) `DNSRecon` relies strictly on third-party image caches with zero target DNS queries
- D) `theHarvester` replaces BGP routers across Autonomous Systems

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Reconnaissance tool suites divide into passive-first source aggregators, relationship-graphing platforms driven by modular transforms, and active DNS auditing utilities. Choosing the matching tool class ensures compliance with agreed passive or active engagement scope.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

[← Previous: Module 01 Practice Exam](../Module%2001/PRACTICE_EXAM.md) • [📘 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [Next: Module 03 Practice Exam →](../Module%2003/PRACTICE_EXAM.md)

</div>
