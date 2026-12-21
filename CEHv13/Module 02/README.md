<div align="center">

![CEH v13 Module 02 Banner](../images/banners/module_02_banner.jpg)

# 🛡️ CEH v13 — Module 02: Footprinting and Reconnaissance

### Phase 1 (Foundations & Recon) • Blueprint Domain 2 (17% | ~21 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-02%20of%2020-0078D4?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-1%20%7C%20Recon-0ea5e9?style=for-the-badge)](../README.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%202-7c3aed?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-dc2626?style=for-the-badge)](https://www.eccouncil.org/programs/certified-ethical-hacker-ceh/)

<p align="center"><b>Comprehensive CEH v13 Module 02 study guide covering passive and active footprinting, Google Dorking operators, specialized search engines, OSINT, WHOIS and RIR lookups, DNS record architecture, email header forensics, network path tracing, and defensive countermeasures. Mapped to Domain 2 (~17% of the 312-50 exam) with beginner analogies, crisp Mermaid workflows, and AI-assisted OSINT guidance.</b></p>

[🏠 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Reference](./CEHv13%20-%20Module%2002%20-%20Footprinting%20and%20Reconnaissance.pdf) • [🔎 OSINT Masterclass](../../OSINT/Over%20all%20OSINT/README.md) • [🗺️ Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 02 Is Really About**
>
> Before knocking on a building's door, a smart investigator studies public blueprints, street maps, and company filings — **footprinting (reconnaissance)** is doing homework before touching the target.
> - **Passive Recon (Zero Contact):** Checking public search indexes, domain records, job posts, and cached banners sends **no packets** to the target, keeping visibility near zero.
> - **Active Recon (Direct Contact):** Querying the target's authoritative DNS server, tracing network hops, or calling a helpdesk interacts with the target and leaves log trails.
> - **High Exam Weight:** Domain 2 accounts for roughly **1 in 6 questions** on the 312-50 exam — mastering DNS records, WHOIS/RIRs, traceroute TTL, and email headers pays off immediately.
> - **Defense Goal:** You cannot hide everything public, so minimize unintended leaks (metadata, secrets, zone dumps) and protect against spoofing and impersonation.

## Exam Blueprint Snapshot

| Attribute | Detail |
| :--- | :--- |
| **Blueprint Domain** | Domain 2 — Reconnaissance Techniques |
| **Exam Weight** | 17% |
| **Approx MCQs (of 125)** | ~21 Questions |
| **Practical Relevance** | Core first step in CEH Practical for discovering domains, subdomains, DNS records, exposed services, and contact data. |
| **High-Yield Keywords** | Passive vs. Active, Google Dorks, Shodan/Censys, WHOIS/RIR, AXFR (TCP 53), DNS Records, TTL/ICMP Type 11, Received Header, SPF/DKIM/DMARC, Split-Horizon DNS |
| **CEH v13 AI Theme** | AI-driven OSINT correlation, NLP entity extraction, and LLM-assisted recon triage with strict scope and hallucination checks. |

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Footprinting Fundamentals and 7-Step Methodology](#1-footprinting-fundamentals-and-7-step-methodology)
  - [Passive vs Active Footprinting](#passive-vs-active-footprinting)
  - [Target Intelligence Categories and 7-Step Workflow](#target-intelligence-categories-and-7-step-workflow)
- [2. Search Engines, Google Dorking, and Specialized Indexes](#2-search-engines-google-dorking-and-specialized-indexes)
  - [Google Dorking Operators](#google-dorking-operators)
  - [Shodan, Censys, Wayback Machine, and GHDB](#shodan-censys-wayback-machine-and-ghdb)
- [3. Organizational, Social Media, Financial, and Repository OSINT](#3-organizational-social-media-financial-and-repository-osint)
- [4. Website Mirroring, Structural Files, and Document Metadata](#4-website-mirroring-structural-files-and-document-metadata)
- [5. Email Header Analysis, Authentication, and Tracking](#5-email-header-analysis-authentication-and-tracking)
- [6. WHOIS Lookups, Privacy Controls, and Regional Internet Registries](#6-whois-lookups-privacy-controls-and-regional-internet-registries)
- [7. DNS Footprinting, Record Types, and Reconnaissance Tooling](#7-dns-footprinting-record-types-and-reconnaissance-tooling)
  - [Core DNS Record Types](#core-dns-record-types)
  - [Zone Transfers and Standard Recon Tools](#zone-transfers-and-standard-recon-tools)
- [8. Network Footprinting, Traceroute TTL, and BGP/ASN Mapping](#8-network-footprinting-traceroute-ttl-and-bgpasn-mapping)
- [9. Human-Vector Social Engineering Reconnaissance](#9-human-vector-social-engineering-reconnaissance)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

![CEH v13 Module 02 Quick-Revision Card](../images/cards/module_02_card.png)

---

## 1. Footprinting Fundamentals and 7-Step Methodology

**Footprinting** builds a structured **security blueprint** of a target organization — its people, public network space, domains, and exposed technologies — before any active vulnerability testing begins. Mismanaged footprinting exposure fuels phishing, service compromise, metadata leaks, and competitive intelligence loss.

### Passive vs Active Footprinting

```mermaid
flowchart TD
    R["Footprinting and Reconnaissance"] --> P["Passive Recon (Zero Target Packets)"]
    R --> A["Active Recon (Direct Target Contact)"]
    P --> P1["Search Indexes, Archives, GHDB"]
    P --> P2["WHOIS, RIRs, Cert Transparency"]
    P --> P3["Social Media, Jobs, Filings"]
    A --> A1["Authoritative DNS & AXFR Checks"]
    A --> A2["Traceroute & Direct HTTP Requests"]
    A --> A3["Social Engineering & Pretexting"]
```

| Dimension | Passive Footprinting | Active Footprinting |
| :--- | :--- | :--- |
| **Target Interaction** | None — queries third-party caches and public records | Direct — sends packets, queries, or calls to target |
| **Detection Likelihood** | Near zero on target logs | High — visible to firewalls, IDS, WAF, and staff |
| **Typical Sources** | Google cache, Shodan, Censys, EDGAR, CT logs | Authoritative nameservers, gateways, helpdesk |
| **Risk Profile** | Low operational footprint | Higher alert risk; requires explicit scope |

> [!IMPORTANT]
> Querying **Shodan**, **Censys**, **Google cache**, or **Wayback Machine** is **passive** because you read data collected earlier by a third party. Browsing the live target site or querying its authoritative DNS directly is **active**.

### Target Intelligence Categories and 7-Step Workflow

Footprinting collects intelligence across three domains: **Organizational** (personnel, subsidiaries, addresses, policies, financials), **Network** (domains, subdomains, CIDRs, ASNs, DNS, gateways), and **System** (OS families, web stacks, open service banners, frameworks).

```mermaid
flowchart LR
    S1["1. Collect Basic Org Info"] --> S2["2. Map Network & Domains"]
    S2 --> S3["3. Identify Active Systems"]
    S3 --> S4["4. Profile Tech & People"]
    S4 --> S5["5. Correlate DNS & Email"]
    S5 --> S6["6. Trace Routing Paths"]
    S6 --> S7["7. Document Blueprint"]
```

---

## 2. Search Engines, Google Dorking, and Specialized Indexes

### Google Dorking Operators

Search engines index public content with automated crawlers. **Google Dorking** combines search operators to filter public results efficiently during authorized exposure audits (note: always stay strictly inside authorized scope).

| Operator | What It Filters | Safe Illustrative Syntax |
| :--- | :--- | :--- |
| `site:` | Restricts results to a specific domain or TLD | `site:example.com` |
| `inurl:` / `allinurl:` | Matches one or all keywords inside the URL path | `site:example.com inurl:docs` |
| `intitle:` / `allintitle:` | Matches one or all keywords inside the HTML `<title>` | `site:example.com intitle:"status"` |
| `intext:` / `allintext:` | Matches one or all keywords in page body text | `site:example.com intext:"support"` |
| `filetype:` (or `ext:`) | Restricts results to a specific file extension | `site:example.com filetype:pdf` |
| `cache:` | Retrieves the search engine's cached snapshot | `cache:example.com` |
| `link:` | Surfaces pages linking to a URL (legacy / limited support) | `link:example.com` |
| `related:` | Suggests similar public websites | `related:example.com` |
| `-` (Exclude) | Removes unwanted keywords or subdomains (e.g., `-www`) | `site:example.com -inurl:www` |

**Meta search engines** (such as Dogpile, MetaGer, and Startpage) aggregate multiple engines simultaneously while shielding requester identity from individual providers. **Reverse image searches** (Google Images, TinEye, Yandex) help verify public headshots, logos, and corporate affiliation consistency.

### Shodan, Censys, Wayback Machine, and GHDB

- **Shodan:** Indexes internet-facing service banners collected across IPv4/IPv6 space. High-yield filter keywords include `net:`, `hostname:`, `org:`, `port:`, `city:`, `country:`, `os:`, and `product:`.
- **Censys:** Specializes in internet-wide service snapshots and **X.509 TLS certificates**. Subject Alternative Names (SANs) often reveal related subdomains or legacy environments.
- **Wayback Machine (Internet Archive):** Preserves historical snapshots of public pages, helping defenders spot retired paths, old policies, or unintentionally archived documents.
- **Certificate Transparency (`crt.sh`):** Public append-only logs of issued TLS certificates that expose active and historical hostnames passively.
- **GHDB (Google Hacking Database):** Maintained by Exploit-DB (originally curated by Johnny Long), catalogs common public exposure patterns across categories such as login portals, open directory listings, advisories, server banners, and misconfigured files.

---

## 3. Organizational, Social Media, Financial, and Repository OSINT

Public business data reveals technology stacks, reporting structures, and exposure risks without touching any server:

| OSINT Source | Representative Platforms | What Defenders Watch For |
| :--- | :--- | :--- |
| **Social Media (SOCMINT)** | LinkedIn, X, Reddit, Instagram, Facebook | Org charts, executive roles, office badge photos, travel/location hints, IT frustrations |
| **Job Boards** | LinkedIn Jobs, Indeed, Dice | Firewall vendors, SIEM/EDR tools, cloud platforms, OS versions listed in requirements |
| **Financial & Regulatory Filings** | SEC EDGAR (`10-K`, `10-Q`, `8-K`), D&B, Crunchbase | M&A activity, subsidiaries, major cloud/vendor dependencies, material security disclosures |
| **GEOINT / Physical** | Google Earth, Google Maps, Street View | Building layout, access gates, camera angles, exterior gathering areas |
| **People Search & Public Records** | Spokeo, Whitepages, public dockets | Exposed personal contacts that assist social engineering or account-recovery abuse |
| **Public Code Repositories** | GitHub, GitLab (history and issues) | Accidentally committed API keys, internal endpoints, config templates (mitigate with GitLeaks/TruffleHog) |
| **Surface / Deep / Dark Web** | Standard index vs. gated DBs vs. Tor/I2P overlays | Leaked credentials, brand impersonation, exposed corporate data on criminal forums |

> [!NOTE]
> **Surface vs. Deep vs. Dark Web:** Search engines index the **Surface Web**. Login-gated portals, intranets, and paywalled records form the **Deep Web**. Encrypted overlay networks requiring specialized routing (like Tor `.onion` sites) form the **Dark Web**.

---

## 4. Website Mirroring, Structural Files, and Document Metadata

Offline inspection lets assessors examine public web assets quietly without repeatedly crawling live servers.

- **Website Mirroring:** Tools such as **HTTrack**, **GNU Wget**, and **Cyotek WebCopy** save public static content locally to review HTML comments, client-side JavaScript references, form fields, and naming conventions.
- **`robots.txt`:** Advises polite crawlers which paths not to index (e.g., `Disallow:`). It is **not** an access control — listing sensitive routes in `robots.txt` inadvertently advertises them.
- **`sitemap.xml`:** Machine-readable directory of site URLs intended for SEO indexing; useful for confirming public asset inventory.
- **Document Metadata (`ExifTool`, `FOCA`):** Public `.pdf`, `.docx`, `.xlsx`, `.pptx`, and image files often embed author usernames, software versions, OS details, internal file paths, printer names, timestamps, and GPS EXIF tags. **FOCA** automates collecting and profiling metadata across public domain documents; **ExifTool** inspects individual file tags locally.

---

## 5. Email Header Analysis, Authentication, and Tracking

Email headers record every relay hop from sender client (MUA) through intermediate mail servers (MTAs) to the recipient mailbox.

```mermaid
flowchart BT
    H1["Hop 1 (Bottom): Originating Client / Internal Relay"] --> H2["Hop 2 (Middle): Outbound Corporate MTA"]
    H2 --> H3["Hop 3 (Top): Receiving Mail Gateway"]
```

> [!IMPORTANT]
> **Read `Received:` headers from bottom to top.** Each receiving MTA prepends its new header at the **top**, so the **bottom-most** trusted `Received:` entry represents the earliest hop in the delivery chain. Note that lower headers generated outside your trust boundary can be forged.

Key headers include `From`, `Return-Path`, `Reply-To` (mismatches signal spoofing), `Message-ID`, `Authentication-Results`, `X-Originating-IP`, and `X-Mailer`.

| Email Control | RFC | DNS Record | Core Protection & Key Options |
| :--- | :---: | :--- | :--- |
| **SPF** (Sender Policy Framework) | 7208 | `TXT` | Lists authorized sending IPs/services (`~all` soft fail, `-all` hard fail). |
| **DKIM** (DomainKeys Identified Mail) | 6376 | `TXT` (`._domainkey`) | Cryptographically signs headers/body; receivers verify via published public key. |
| **DMARC** | 7489 | `TXT` (`_dmarc`) | Aligns SPF/DKIM with `From:` domain and sets policy: `p=none` (monitor), `p=quarantine`, `p=reject`. |

**Email Tracking & Web Bugs:** Embedded `1×1` transparent tracking pixels (web bugs) trigger an external HTTP request when a mail client auto-loads remote images, exposing recipient IP, open time, frequency, and `User-Agent` metadata. Commercial awareness tools include PoliteMail, Yesware, and eMailTrackerPro.

---

## 6. WHOIS Lookups, Privacy Controls, and Regional Internet Registries

**WHOIS** (RFC 3912, **TCP port 43**) queries domain registrars and IP registries for registrant organization, registrar details, creation/expiry dates, authoritative nameservers, and abuse contacts. **IANA** delegates global IP/ASN space to five **Regional Internet Registries (RIRs)**:

```mermaid
flowchart TD
    IANA["IANA (Global IP and ASN Allocation)"] --> ARIN["ARIN (North America)"]
    IANA --> RIPE["RIPE NCC (Europe, Middle East, Central Asia)"]
    IANA --> APNIC["APNIC (Asia-Pacific)"]
    IANA --> LACNIC["LACNIC (Latin America & Caribbean)"]
    IANA --> AFRINIC["AFRINIC (Africa)"]
```

- **WHOIS Privacy & GDPR:** Proxy privacy services mask personal contact info, and GDPR redaction removes personal registrant fields from public output across affected registries. Assessors also note domain expiration timelines (abandoned domains risk hijacking) and legitimate historical ownership records where permitted.

---

## 7. DNS Footprinting, Record Types, and Reconnaissance Tooling

The **Domain Name System (DNS)** translates hostnames to IP addresses, using **UDP port 53** for standard queries and **TCP port 53** for zone transfers and large responses (such as EDNS0/DNSSEC answers exceeding UDP limits).

### Core DNS Record Types

| Record | Full Name | Purpose / Exam Signal |
| :---: | :--- | :--- |
| **`A`** | Address (IPv4) | Maps hostname to a 32-bit IPv4 address |
| **`AAAA`** | IPv6 Address | Maps hostname to a 128-bit IPv6 address |
| **`CNAME`** | Canonical Name | Alias pointing one hostname to another |
| **`MX`** | Mail Exchange | Identifies inbound SMTP servers and priority values |
| **`NS`** | Name Server | Lists authoritative nameservers for a zone |
| **`PTR`** | Pointer | Reverse lookup mapping IP address back to hostname |
| **`SOA`** | Start of Authority | Primary nameserver, admin contact, serial number, refresh/retry timers |
| **`TXT`** | Text | Arbitrary metadata; carries SPF, DKIM, DMARC, and domain verification tokens |
| **`SRV`** | Service | Specifies host and port for services (e.g., SIP, LDAP, Kerberos) |
| **`CAA`** | Certification Authority Authorization | Restricts which CAs are allowed to issue TLS certificates for the domain |

### Zone Transfers and Standard Recon Tools

A **DNS Zone Transfer (`AXFR`)** synchronizes zone records from a primary authoritative nameserver to a secondary over **TCP port 53**. If left unrestricted instead of limited to approved secondary IPs, any external requester can read the entire zone inventory — exposing internal naming patterns and hidden subdomains.

| Tool | Primary Role | Active / Passive Profile |
| :--- | :--- | :--- |
| **`whois`** | Domain and RIR IP allocation queries | Passive (third-party registries) |
| **`dig` / `nslookup` / `host`** | Manual DNS record interrogation (e.g., `dig example.com MX +short`) | Active when querying authoritative NS |
| **`theHarvester`** | Aggregates emails, hosts, and banners from public sources | Primarily passive (optional active checks) |
| **`Amass` (OWASP)** | Attack-surface mapping combining OSINT, CT logs, and DNS | Hybrid (passive default or active modes) |
| **`subfinder`** | Fast API-driven subdomain enumeration | Passive |
| **`Maltego`** | Visual link-analysis graph using API **Transforms** | Passive/hybrid depending on transform |
| **`Recon-ng`** | Modular Python CLI workspace backed by SQLite | Passive/hybrid via API modules |
| **`SpiderFoot`** | Automated web/CLI OSINT correlation across 100+ sources | Passive/hybrid |
| **`DNSenum` / `DNSRecon` / `Fierce`** | Structured DNS record, reverse-lookup, and wildcard auditing | Active |

---

## 8. Network Footprinting, Traceroute TTL, and BGP/ASN Mapping

Network footprinting identifies a target's external IP boundaries (**CIDR** prefixes such as `/24`, `/20`, `/16`), routing paths, and ISP relationships.

```mermaid
sequenceDiagram
    participant S as "Sender"
    participant R1 as "Router 1"
    participant R2 as "Router 2"
    participant D as "Destination"
    S->>R1: "Probe 1 (TTL = 1)"
    R1-->>S: "ICMP Type 11 (Time Exceeded)"
    S->>R2: "Probe 2 (TTL = 2)"
    R2-->>S: "ICMP Type 11 (Time Exceeded)"
    S->>D: "Probe 3 (TTL = 3)"
    D-->>S: "Reply (Echo Reply or Port Unreachable)"
```

Each router **decrements** the IPv4 **TTL** (IPv6 **Hop Limit**) by 1. When it hits `0`, the router drops the packet and returns **ICMP Type 11 (Time Exceeded)**, revealing that hop's IP.

| OS / Variant | Command | Default Protocol | Destination Signal / Note |
| :--- | :--- | :--- | :--- |
| **Windows** | `tracert` | ICMP Echo Request | `ICMP Echo Reply` (Type 0); `pathping` adds per-hop loss/latency |
| **Linux / Unix** | `traceroute` | UDP (high ports `33434–33534`) | `ICMP Port Unreachable` (Type 3, Code 3) |
| **Firewall-aware** | `tcptraceroute` | TCP SYN (e.g., port 80/443) | Helps trace paths where ICMP/UDP are filtered |

**BGP and ASN Mapping:** Large enterprises, cloud providers, and ISPs operate **Autonomous System Numbers (ASNs)** exchanging reachable CIDR prefixes over **Border Gateway Protocol (BGP)**. Reviewing public BGP routing views helps defenders verify all owned IP ranges, upstream carriers, peering paths, and unintended route advertisements.

---

## 9. Human-Vector Social Engineering Reconnaissance

Technical controls cannot fully block human-targeted information gathering:

- **Eavesdropping:** Overhearing sensitive discussions in public spaces, transit hubs, or cafes near headquarters.
- **Shoulder Surfing:** Observing screens, PIN entries, or badge numbers from behind or with optical magnification.
- **Dumpster Diving:** Recovering discarded org charts, sticky notes, invoices, or un-wiped media from trash/recycling bins.
- **Pretexting:** Inventing a believable persona (IT support, vendor, auditor) to persuade employees to disclose internal facts or contacts.

---

## CEH v13 AI Perspective

- **Offensive AI (Authorized Recon Acceleration):** AI platforms such as *Taranis AI* (NLP threat/entity extraction) and *Cylect.io* (OSINT correlation) aggregate vast unstructured sources rapidly. Command-line LLM helpers (such as *Shell GPT*) assist engineers in structuring queries, summarizing WHOIS/DNS findings, and organizing blueprint reports — though adversaries can similarly automate phishing personalization and public-data correlation.
- **Defensive AI:** Automated exposure monitoring classifies newly registered lookalike domains, flags leaked secrets or sensitive documents in public indexes, and correlates anomalous external probing behavior with known actor patterns.
- **Securing AI:** Validate every AI-synthesized domain, IP, or ownership claim against primary registries (hallucinated assets corrupt scope!). Never paste confidential RoE artifacts or internal zone exports into unapproved public LLM interfaces.

---

## Defense, Hardening & Detection Engineering

Defensive controls reduce both what leaks passively and what active probes reveal, organized into three high-level categories:

| Defensive Category | Engineering Controls | Monitoring / SIEM Signal Focus |
| :--- | :--- | :--- |
| **DNS & Infrastructure Exposure** | Restrict `AXFR` to authorized secondary IPs only; deploy **Split-Horizon (Split-Brain) DNS** so internal RFC 1918 names never resolve publicly; enable **DNSSEC** and **`CAA`** records; maintain WHOIS privacy | Unauthorized zone-transfer attempts, anomalous DNS enumeration spikes, unexpected certificate-issuance logs |
| **Web, Code & Email Hygiene** | Disable directory browsing; strip verbose server banners; stop relying on `robots.txt` for secrecy; strip file metadata before publishing; run CI/CD secret scanning; move **DMARC** to `p=reject`; block remote email image auto-loading | Secret-exposure alerts in repos, abnormal crawler/mirroring rates, SPF/DKIM/DMARC failure trends |
| **Physical & Human Safeguards** | Clean-desk and cross-cut shredding policies; secure disposal/wiping of retired media; badge-photo restrictions; ongoing phishing/vishing awareness drills | Employee-reported pretexting attempts, repeated helpdesk verification anomalies |

---

## High-Yield Exam Traps & Quick Distinctions

| Comparison | Key Exam Distinction | Common Trap |
| :--- | :--- | :--- |
| **Passive vs. Active Recon** | Shodan, Censys, Google cache = **Passive**; live target DNS/HTTP/calls = **Active**. | Labeling Shodan lookups as active scanning. |
| **UDP 53 vs. TCP 53** | Standard DNS queries = **UDP 53**; `AXFR` & large responses = **TCP 53**. | Recommending blocking TCP 53 entirely (breaks valid DNS). |
| **ARIN vs. RIPE vs. APNIC** | North America = **ARIN**; Europe/ME = **RIPE NCC**; Asia-Pacific = **APNIC**. | Mixing up regional registries on IP lookup scenarios. |
| **Windows vs. Linux Traceroute** | Windows `tracert` = **ICMP**; Linux `traceroute` = **UDP**. | Assuming both OS utilities send ICMP by default. |
| **TTL Action at Routers** | Each router **decrements TTL by 1** and returns **ICMP Type 11** at `0`. | Saying routers increment TTL. |
| **`Received:` Header Order** | Read chronologically from **bottom to top**. | Starting at the top (that is the final receiving hop). |
| **`robots.txt` Purpose** | Crawler guidance only — **never** a security boundary. | Treating `Disallow:` as authentication. |
| **Split-Horizon DNS vs. DoT/DoH** | Split-Horizon separates **internal vs. external DNS views**; DoT/DoH **encrypt** DNS queries. | Confusing privacy separation with transport encryption. |
| **`CAA` vs. `TXT` Record** | `CAA` restricts **approved TLS CAs**; `TXT` carries **SPF/DKIM/DMARC** policies. | Mixing up certificate-issuance and email-auth records. |
| **DMARC `p=none` vs. `p=reject`** | `p=none` only **monitors/reports**; `p=reject` **drops** failing messages. | Expecting `p=none` to block spoofing. |

---

## Practice Check (3 Original 312-50-Style Questions)

**Q1.** During a pre-engagement check, an analyst queries Censys certificate logs and `crt.sh` to catalog a client's historical subdomains without sending packets to the client's servers. How is this activity classified?
- A. Active footprinting via direct banner grabbing
- B. Passive reconnaissance using third-party records
- C. Network enumeration over TCP port 53
- D. Close-in wireless reconnaissance

<details>
<summary>Show Answer & Explanation</summary>

Passive reconnaissance gathers data exclusively from public third-party repositories, caches, and logs so zero traffic reaches the target infrastructure. Querying Certificate Transparency logs or pre-indexed certificate databases does not trigger target firewall or DNS logs, separating it cleanly from active probing.
</details>

---

**Q2.** An administrator reviews an external security audit noting that public DNS servers expose internal staging hostnames and RFC 1918 addresses during zone-transfer requests. Which pair of defenses directly resolves both risks?
- A. Block UDP port 53 and add `robots.txt` rules
- B. Restrict `AXFR` to authorized secondary servers and deploy Split-Horizon DNS
- C. Set DMARC to `p=none` and enable ICMP blocking
- D. Publish internal names in `CAA` records and disable `PTR` records

<details>
<summary>Show Answer & Explanation</summary>

Unrestricted zone transfers occur over TCP port 53 when access lists permit arbitrary requesters; restricting `AXFR` strictly to approved secondary nameservers closes that disclosure without breaking normal DNS operation. Pairing that with Split-Horizon DNS keeps private internal records separated from public-facing views.
</details>

---

**Q3.** A SOC analyst receives a suspected spoofed invoice email showing multiple `Received:` headers and wants to trace the earliest relay hop while ensuring future unauthenticated mail from lookalike senders is dropped. Which approach works?
- A. Read `Received:` headers top-to-bottom and set DMARC to `p=none`
- B. Read `Received:` headers bottom-to-top and enforce DMARC `p=reject` aligned with SPF/DKIM
- C. Inspect only the `Reply-To` header and strip `MX` records
- D. Rely on embedded `1×1` tracking pixels to authenticate the sender

<details>
<summary>Show Answer & Explanation</summary>

Mail transfer agents prepend each new `Received:` header at the top of the message, so chronological path analysis always reads upward from the bottom-most trusted entry. Enforcing aligned SPF and DKIM policies with DMARC configured to reject directs receiving mail servers to drop unauthenticated messages instead of merely logging them.
</details>

---

## Related Repository Resources

- [CEH v13 Hub — All 20 Modules](../README.md)
- [CEH Exam Pattern & Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
- [Module 02 Official PDF Reference](./CEHv13%20-%20Module%2002%20-%20Footprinting%20and%20Reconnaissance.pdf)
- [OSINT Masterclass](../../OSINT/Over%20all%20OSINT/README.md)
- [Module 01 — Introduction to Ethical Hacking](../Module%2001/README.md)
- [Module 03 — Scanning Networks](../Module%2003/README.md)
- [Repository Root Index](../../README.md)

---

<div align="center">

[← Previous: Module 01 — Intro to Ethical Hacking](../Module%2001/README.md) • [🏠 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [Next: Module 03 — Scanning Networks →](../Module%2003/README.md)

</div>
