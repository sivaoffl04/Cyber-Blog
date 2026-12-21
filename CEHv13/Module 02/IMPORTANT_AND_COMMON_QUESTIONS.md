<div align="center">

# CEH v13 — Module 02: Important & Commonly Tested Questions

### Footprinting and Reconnaissance • Blueprint v5.0 Domain 2 High-Yield Review

[![Module](https://img.shields.io/badge/Module-02%20of%2020-0078D4?style=for-the-badge)](./README.md)
[![Practice Exam](https://img.shields.io/badge/Practice-30--Q%20Exam-10b981?style=for-the-badge)](./PRACTICE_EXAM.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-v5.0%20Domain%202-7c3aed?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

[📘 Module Notes](./README.md) • [📝 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🎯 Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Curriculum Alignment Notice:** Items below represent **commonly tested curriculum concepts & high-yield important questions aligned to CEH Exam Blueprint v5.0**. They are original educational study notes—not verbatim exam items or leaked dumps.

> [!IMPORTANT]
> **Blueprint v5.0 Weight Box — Module 02 (`Footprinting and Reconnaissance`)**
> - **Domain 2:** `21 / 125 questions (16.8% / ~17% rounded)` | **HIGH Priority** (shared across M02–M04)
> - Roughly 1 in 6 exam items comes from reconnaissance—prioritize passive vs. active boundaries, DNS records, WHOIS/RIRs, traceroute TTL, and email headers.

---

## 1. High-Yield Facts & Definitions Table

| Concept / Term | Crisp Definition | Key Exam Signal |
| :--- | :--- | :--- |
| **Passive vs. Active Footprinting** | Third-party caches (zero packets) vs. direct target interaction | Shodan, Censys, Wayback, `crt.sh` = Passive |
| **3 Intelligence Categories** | Organizational, Network, System | Blueprint covers people, CIDRs/ASNs, OS/banners |
| **Google Dorking Operators** | `site:`, `inurl:`, `intitle:`, `intext:`, `filetype:`, `cache:`, `-` | Precision public-exposure filtering |
| **Shodan & Censys** | Pre-indexed banner & X.509 certificate search engines | Shodan filters: `net:`, `org:`, `port:`, `product:` |
| **Certificate Transparency (`crt.sh`)** | Public append-only TLS certificate issuance logs | Exposes SAN subdomains passively |
| **Surface / Deep / Dark Web** | Indexed public / gated DBs & intranets / Tor or I2P overlays | Login portals = Deep Web, not Dark Web |
| **`robots.txt` vs. `sitemap.xml`** | Crawler hint file vs. SEO URL directory | Neither enforces access control |
| **Metadata Tools** | `ExifTool` (single file) and `FOCA` (public doc profiling) | Reveals usernames, paths, OS, GPS EXIF |
| **Email `Received:` Headers** | Each MTA prepends a new entry at the top | Read chronologically **bottom to top** |
| **SPF / DKIM / DMARC** | IP allowlist / crypto signature / alignment policy (`TXT` records) | DMARC `p=none` monitors; `p=reject` blocks |
| **WHOIS & RIRs** | RFC 3912 (`TCP 43`) registrant/IP queries via 5 RIRs | ARIN (NA), RIPE NCC (EU/ME), APNIC (APAC) |
| **DNS Ports & `AXFR`** | Standard queries `UDP 53`; `AXFR` & large replies `TCP 53` | Restrict `AXFR` to authorized secondaries only |
| **Split-Horizon DNS** | Serves distinct internal vs. external DNS views | Prevents public leakage of RFC 1918 names |
| **Traceroute & TTL** | Routers decrement TTL by 1; return **ICMP Type 11** at `0` | Windows `tracert` (ICMP) vs. Linux `traceroute` (UDP) |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

**1. How do you distinguish Passive from Active footprinting on scenario questions?**
Ask whether packets or calls touch the target's own systems. Querying Shodan, Censys, Google cache, Wayback Machine, or `crt.sh` is **passive**; querying the target's authoritative DNS, crawling live pages, or calling a helpdesk is **active**.

**2. Which Google Dorking operators appear most often in exposure-review scenarios?**
`site:` scopes domains, `filetype:`/`ext:` filters extensions, `inurl:`/`intitle:`/`intext:` target URL/title/body text, `cache:` views archived copies, and `-` removes noise (e.g., `site:example.com filetype:pdf -inurl:archive`). Always apply queries strictly within authorized scope.

**3. What do core DNS record types resolve during footprinting?**
`A`/`AAAA` map names to IPv4/IPv6, `PTR` performs reverse IP lookups, `MX` names mail gateways, `NS` lists authoritative servers, `SOA` stores zone metadata, `CNAME` aliases names, `SRV` locates services, `TXT` carries SPF/DKIM/DMARC/tokens, and `CAA` restricts approved TLS Certificate Authorities.

**4. Why must `AXFR` be restricted without blocking all of TCP port 53?**
Zone transfers run over `TCP 53` and expose entire zone inventories if left open, so restrict `AXFR` strictly to approved secondary servers and deploy Split-Horizon DNS. Blocking `TCP 53` entirely breaks legitimate oversized DNSSEC/EDNS0 responses.

**5. What does WHOIS reveal, and why are fields often missing today?**
WHOIS (`TCP 43`, RFC 3912) reports registrar, creation/expiry dates, nameservers, and abuse contacts, while IANA delegates IP/ASN ranges to five RIRs (ARIN, RIPE NCC, APNIC, LACNIC, AFRINIC). Privacy proxies and GDPR redact personal contact fields.

**6. How should an analyst read email `Received:` headers during phishing triage?**
Read **bottom to top** because every receiving MTA prepends its header at the top of the message. Always verify trust boundaries—headers below your first trusted relay can be fabricated.

**7. How do SPF, DKIM, and DMARC work together to stop spoofing?**
SPF (`TXT`, RFC 7208) lists approved sending IPs (`~all` soft fail, `-all` hard fail), DKIM (`._domainkey`, RFC 6376) cryptographically signs headers/body, and DMARC (`_dmarc`, RFC 7489) aligns them to `From:` and sets policy (`p=none`, `p=quarantine`, `p=reject`).

**8. How does traceroute discover intermediate routers across OS families?**
Each router decrements IPv4 TTL by 1 and returns **ICMP Type 11 (Time Exceeded)** when it hits `0`. Windows `tracert` sends ICMP Echo Requests (Type 0 at target), Linux `traceroute` sends UDP to `33434–33534` (Type 3 Code 3 at target), and `tcptraceroute` uses TCP SYN when ICMP/UDP are filtered.

**9. What risk do `ExifTool` and `FOCA` expose in public documents?**
Published PDFs, Office files, and images frequently embed author usernames, software versions, OS details, internal paths, and GPS EXIF coordinates. Stripping metadata before publication closes that silent leak.

**10. What makes Shodan, Censys, and `crt.sh` complementary?**
Shodan catalogs service banners (using filters like `net:`, `org:`, `port:`, `product:`), Censys emphasizes TLS X.509 certificates and SANs, and `crt.sh` tracks Certificate Transparency logs—all passively from third-party datasets.

**11. Why is `robots.txt` considered an exposure risk instead of a security control?**
`robots.txt` only asks polite crawlers not to index specific paths (`Disallow:`); it enforces zero authentication. Placing sensitive administrative routes inside `robots.txt` advertises their existence.

**12. How does CEH v13 apply AI to OSINT while managing risk?**
AI tools rapidly cluster public entities, filings, and newly registered lookalike domains, assisting both recon triage and defensive exposure monitoring. Practitioners must verify AI-reported assets against primary registries and keep RoE data out of unapproved external models.

---

## 3. Top 5 Common Exam Traps

| Mistake | Correct Fact |
| :--- | :--- |
| Labeling Shodan, Censys, or `crt.sh` queries as active scanning | All three read third-party datasets—**passive reconnaissance** |
| Reading email `Received:` headers from top to bottom | Read **bottom to top** (top entry is the final receiving hop) |
| Assuming Windows and Linux traceroute both use ICMP by default | Windows = **ICMP**; Linux = **UDP (`33434–33534`)** |
| Treating `robots.txt` `Disallow:` rules as access control | `robots.txt` is advisory only—never authentication |
| Expecting DMARC `p=none` to stop spoofed messages | `p=none` only monitors/reports; **`p=reject`** drops failures |

---

## 4. Must-Memorize Quick Checklist

- **Key Ports & Protocols:** WHOIS `TCP 43` (RFC 3912) | DNS standard `UDP 53` | DNS `AXFR` / large replies `TCP 53` | Linux traceroute `UDP 33434–33534`
- **ICMP Signals:** Type 11 = Time Exceeded (`TTL=0`) | Type 0 = Echo Reply | Type 3, Code 3 = Port Unreachable
- **RIR Regions:** ARIN (North America) | RIPE NCC (Europe/ME) | APNIC (Asia-Pacific) | LACNIC (Latin America) | AFRINIC (Africa)
- **Email Auth RFCs:** SPF `7208` (`-all`) | DKIM `6376` (`._domainkey`) | DMARC `7489` (`_dmarc`, `p=reject`)
- **Operators & Tools:** `site:`, `filetype:`, `inurl:`, `intitle:`, `intext:`, `cache:`, `-` | `net:`, `org:`, `port:`, `product:` | `theHarvester`, `subfinder`, `Amass`, `Maltego`, `Recon-ng`, `SpiderFoot`, `ExifTool`, `FOCA`, `HTTrack`
- **Key Acronyms:** OSINT, GHDB, SAN, CT, CIDR, ASN, BGP, MTA, MUA, EXIF, DoT, DoH, DNSSEC

---

<div align="center">

[📘 Module Notes](./README.md) • [📝 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)

</div>
