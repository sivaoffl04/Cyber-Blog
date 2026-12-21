<div align="center">

![CEH v13 Module 13 Banner](../images/banners/module_13_banner.jpg)

# 🛡️ CEH v13 — Module 13: Hacking Web Servers
### Phase 3 (Web, Wireless & Modern Tech) • Blueprint Domain 5 (14% | ~18 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-13%20of%2020-10b981?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-3%20%7C%20Web%20%26%20Modern-06b6d4?style=for-the-badge)](../README.md)
[![Domain](https://img.shields.io/badge/Blueprint-Domain%205-6366f1?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>Plain-English, exam-focused guide to web server architecture, HTTP protocol mechanics, common server-layer weaknesses, and defense-in-depth hardening for Apache, Nginx, Microsoft IIS, reverse proxies, and CDNs. Learn how misconfigurations and parser mismatches create exposure—and how defenders close those gaps before deployment.</b>
</p>

[📖 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Reference](./CEHv13%20-%20Module%2013%20-%20Hacking%20Web%20Servers.pdf) • [🏠 Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 13 Is Really About**
> If a website is a restaurant, **Module 13 (Web Servers)** is the **building, doors, locks, and plumbing** (Apache, Nginx, IIS, proxies, CDNs), while **Module 14 (Web Applications)** is the **kitchen workflow and software inside**. Most real-world server compromises do not need exotic zero-days—they come from open back doors like directory listing, forgotten backup files, default admin logins, unnecessary HTTP methods, or a proxy and back-end server disagreeing on where one HTTP message ends and the next begins.

## Exam Blueprint Snapshot

| Field | CEH v13 Detail |
| :--- | :--- |
| **Blueprint Domain** | **Domain 5: Web Application Hacking** |
| **Exam Weight** | **`14% | ~18 Qs`** (shared across Modules 13, 14, and 15) |
| **Primary Exam Targets** | `312-50` Knowledge Exam & CEH Practical |
| **Core Focus Areas** | Web server architectures, HTTP status codes & methods, misconfigurations, WebDAV, request smuggling, methodology, auditing tools, hardening & DMZ isolation |

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Web Server Architecture & Edge Components](#1-web-server-architecture--edge-components)
- [2. HTTP Request & Response Anatomy & Status Codes](#2-http-request--response-anatomy--status-codes)
- [3. Web Server Attack Vectors & Core Risks](#3-web-server-attack-vectors--core-risks)
- [4. Web Server Assessment Methodology](#4-web-server-assessment-methodology)
- [5. Auditing & Hardening Tools Overview](#5-auditing--hardening-tools-overview)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

![CEH v13 Module 13 Quick-Revision Card](../images/cards/module_13_card.png)

---

## 1. Web Server Architecture & Edge Components

Modern web delivery separates edge traffic handling, static/dynamic serving, application logic, and data storage so a compromise at one layer does not expose everything behind it.

```mermaid
flowchart LR
    Client["Client Browser / API"] --> CDN["CDN & Edge Cache"]
    CDN --> Proxy["Reverse Proxy / WAF / TLS Edge"]
    Proxy --> Server["Web Server (Apache / Nginx / IIS)"]
    Server --> App["App Runtime (PHP-FPM / Node / .NET / Tomcat)"]
    App --> DB["Database Tier (Private Subnet)"]
```

### Core Server & Edge Comparison

| Component | Platform / Role | Concurrency / Architecture | Key Security & Exam Notes |
| :--- | :--- | :--- | :--- |
| **Apache HTTPD** | Cross-platform (Open Source) | Multi-process / multi-thread MPMs | Uses `.htaccess` per-directory rules; hide versions with `ServerTokens Prod` and `ServerSignature Off`. |
| **Nginx** | Cross-platform (Open Source) | Asynchronous event-driven | Excels at high-concurrency serving and reverse proxying; hide versions with `server_tokens off;`. |
| **Microsoft IIS** | Windows Server (Proprietary) | Worker processes (`w3wp.exe`, `IIS_IUSRS`) | Tight ASP.NET and AD integration; audit WebDAV, Request Filtering, legacy short names, and headers. |
| **Reverse Proxy** | Edge / DMZ intermediary | Terminates client TLS, forwards internally | Centralizes routing, compression, and header normalization; watch for parser mismatch with back-ends. |
| **CDN** | Globally distributed edge | Caches static/dynamic responses near users | Absorbs volumetric traffic and hides origin IP; requires strict cache-key rules to stop cache poisoning. |

### Why Web Servers Get Compromised

1. **Software flaws:** Unpatched server daemons or modules exposing known vulnerabilities (for example, historical Apache path-handling flaws such as CVE-2021-41773).
2. **Misconfigurations:** Directory listing left enabled, exposed admin dashboards, forgotten backups, or default credentials on management consoles.
3. **Excessive privileges:** Running the web process with elevated OS rights or allowing write access across the document root and system directories.

---

## 2. HTTP Request & Response Anatomy & Status Codes

HTTP is a plain-text (or TLS-wrapped) request/response protocol. Web server assessments focus heavily on start lines, headers, methods, and status codes.

### Message Structure

```mermaid
flowchart TB
    subgraph Req["HTTP Request"]
        RL["Request Line: Method + Path + Version"]
        RH["Headers: Host, Content-Length, Transfer-Encoding, Cookie"]
        RB["Optional Body: Form / JSON Payload"]
        RL --> RH --> RB
    end
    subgraph Resp["HTTP Response"]
        SL["Status Line: Version + Status Code + Reason"]
        SH["Headers: Server, Set-Cookie, Location, Cache-Control, CSP"]
        SB["Body: HTML, JSON, Asset, or Error Page"]
        SL --> SH --> SB
    end
    Req --> Resp
```

### Key HTTP Methods for Module 13

| Method | Purpose | Exam / Security Significance |
| :--- | :--- | :--- |
| **`GET` / `HEAD`** | Retrieve resource / headers only | `HEAD` is useful for fast banner and header auditing without downloading bodies. |
| **`POST`** | Submit data to a handler | Standard for forms and APIs; validate size, type, and authentication server-side. |
| **`OPTIONS`** | List supported HTTP verbs | First indicator of whether risky authoring methods are left enabled on a path. |
| **`PUT` / `DELETE`** | Create, replace, or remove resources | High risk if exposed without strict authentication (commonly tied to WebDAV). |
| **`MOVE` / `COPY`** | Relocate or rename stored items | WebDAV extensions; risky if unauthenticated file upload + rename is allowed. |
| **`TRACE`** | Echo received request back | Should be disabled to reduce diagnostic disclosure and legacy header-exposure risks. |

### High-Yield HTTP Status Codes (1xx–5xx)

| Class | Code(s) | Meaning | Assessment / Hardening Clue |
| :---: | :--- | :--- | :--- |
| **1xx** | `100`, `101` | Informational (`Continue`, `Switching Protocols`) | `101` appears during WebSocket or protocol upgrades. |
| **2xx** | `200`, `201`, `204` | Success (`OK`, `Created`, `No Content`) | `201` after `PUT` indicates unintended write capability. |
| **3xx** | `301`, `302`, `304`, `307` | Redirection (`Moved`, `Found`, `Not Modified`) | Inspect redirect targets and cache behavior; verify HTTP→HTTPS redirects. |
| **4xx** | `400`, `401`, `403`, `404`, `405` | Client Errors (`Bad Request`, `Unauthorized`, `Forbidden`, `Not Found`, `Method Not Allowed`) | `403` confirms a path exists but is restricted; `405` confirms a verb is blocked. |
| **5xx** | `500`, `502`, `503`, `504` | Server Errors (`Internal`, `Bad Gateway`, `Unavailable`, `Gateway Timeout`) | Verbose `500` pages leak stack traces; `502`/`504` expose proxy-to-origin issues. |

---

## 3. Web Server Attack Vectors & Core Risks

### Misconfigurations, Exposure & Protocol Attacks

| Vector | How It Works (Conceptual) | Primary Impact | Core Mitigation |
| :--- | :--- | :--- | :--- |
| **Default Files & Credentials** | Sample apps, installer pages, or unchanged admin logins (e.g., app-server manager consoles) left online | Unauthorized administration | Remove sample files; rotate defaults; restrict admin UIs to internal VPN/allowlists. |
| **Exposed `.git` / `.bak` / Admin Panels** | Version-control metadata, backup archives, or internal status endpoints left inside web root | Source code, config, and secret disclosure | Exclude metadata/backups from web root; block dotfiles; authenticate diagnostic routes. |
| **Directory Listing** | Auto-indexing enabled when no default index file exists | Reveals filenames, logs, and archive locations | Disable indexing (`Options -Indexes`, `autoindex off;`, IIS Directory Browsing off). |
| **Directory Traversal** | Untrusted file paths use relative parent-directory segments to escape the document root | Unauthorized reading of OS or app files | Canonicalize paths, reject parent segments, confine reads to an allowlisted root. |
| **WebDAV Abuse** | Collaborative HTTP extensions (`PUT`, `DELETE`, `MOVE`, `COPY`) left writable | Arbitrary file placement, modification, or deletion | Disable WebDAV if unused; otherwise enforce auth, TLS, and non-executable storage. |
| **HTTP Response Splitting** | Unsanitized line-break characters (CR/LF) inserted into response headers | Header injection, forced redirects, cache pollution | Reject CR/LF in header values; use framework APIs that encode headers safely. |
| **HTTP Request Smuggling (`CL.TE` / `TE.CL`)** | Front-end proxy and back-end server disagree on `Content-Length` vs `Transfer-Encoding` | Request hijacking, auth bypass, cache pollution | Normalize framing, disable ambiguous dual headers, prefer HTTP/2 end-to-end. |
| **Web Cache Poisoning** | Unkeyed HTTP headers alter a cached response served to later visitors | Persistent delivery of corrupted/malicious content | Audit cache keys; strip untrusted forwarding headers at the edge; vary carefully. |
| **Server-Side Includes (SSI)** | Legacy HTML comment directives processed dynamically by the server | Unintended file inclusion or command execution | Disable SSI unless strictly required; never permit SSI on user-writable content. |
| **Denial of Service (DoS)** | Connection exhaustion (slow headers/bodies) or heavy-endpoint flooding | Service unavailability for legitimate users | Rate limiting, strict header/body timeouts, CDN absorption, connection caps. |
| **Unpatched CVEs** | Outdated web server binaries or third-party modules missing vendor fixes | Remote code execution or info disclosure | Automated patch cadence, inventory tracking, staging validation, WAF virtual patches. |

### HTTP Request Smuggling: `CL.TE` vs `TE.CL`

Request smuggling happens when a proxy and an origin server use **different rules** to measure the length of the same HTTP body over a reused connection.

```mermaid
flowchart LR
    Msg["Ambiguous Request (Both CL & TE Present)"] --> FE["Front-End Proxy"]
    FE -->|"CL.TE: Proxy uses Content-Length"| BE1["Back-End uses Transfer-Encoding"]
    FE -->|"TE.CL: Proxy uses Transfer-Encoding"| BE2["Back-End uses Content-Length"]
    BE1 --> Desync["Parser Desynchronization: Leftover bytes prefix the next user's request"]
    BE2 --> Desync
```

- **`CL.TE`:** The front-end reads `Content-Length`, while the back-end prioritizes `Transfer-Encoding: chunked`.
- **`TE.CL`:** The front-end reads `Transfer-Encoding: chunked`, while the back-end prioritizes `Content-Length`.
- **Clean fix:** Reject requests containing both headers with `400 Bad Request`, avoid legacy HTTP/1.1 back-end reuse for untrusted traffic, or enforce strict HTTP/2 end-to-end normalization.

---

## 4. Web Server Assessment Methodology

Authorized server assessments follow a repeatable sequence from passive discovery through verification and remediation.

```mermaid
flowchart LR
    P1["1. Info Gathering & Fingerprinting"] --> P2["2. Mirroring & Content Discovery"]
    P2 --> P3["3. Banner & Method Grabbing"]
    P3 --> P4["4. Vulnerability Scanning"]
    P4 --> P5["5. Hardening Audit & Reporting"]
```

1. **Information Gathering:** Map public hostnames, DNS records, CDN/proxy presence, TLS certificates, and exposed ports within scope.
2. **Site Mirroring & Discovery:** Review reachable site structure, `robots.txt`, sitemaps, and accidentally exposed static assets or backup directories.
3. **Banner & Method Grabbing:** Check HTTP response headers (`Server`, `X-Powered-By`), error pages, and permitted verbs (`OPTIONS`) to confirm software exposure.
4. **Vulnerability Scanning:** Run authorized, rate-controlled web server checks for outdated software, default files, weak TLS ciphers, and missing headers.
5. **Hardening Audit & Reporting:** Benchmark configurations against CIS Benchmarks, prioritize findings by business exposure, verify fixes, and document regression checks.

---

## 5. Auditing & Hardening Tools Overview

| Tool / Standard | Primary Category | Authorized Assessment / Audit Use | CEH Exam Distinction |
| :--- | :--- | :--- | :--- |
| **Nikto** | Web server vuln scanner | Checks default files, risky configs, outdated versions, and dangerous headers | Dedicated **web server** misconfig scanner (not a full port scanner or app logic fuzzer). |
| **Gobuster / Feroxbuster** | Content & path discovery | Finds hidden directories, backup files, and admin panels via wordlists | High-speed wordlist enumeration (Feroxbuster supports recursion by default). |
| **Nmap (NSE)** | Port & script scanner | Identifies open web ports, service versions, HTTP headers, and safe TLS checks | Broad network scanner enhanced with targeted HTTP/TLS NSE scripts. |
| **OpenSSL** | TLS inspection toolkit | Inspects certificate chains, expiry, protocol versions (TLS 1.2/1.3), and ciphers | Go-to CLI utility for validating transport encryption and HSTS behavior. |
| **Burp Suite** | Intercepting HTTP proxy | Inspects raw requests/responses, header anomalies, redirects, and cache behavior | Essential manual tool for HTTP framing review and response verification. |
| **CIS Benchmarks** | Hardening standard | Prescriptive checklists for Apache, Nginx, and IIS secure configuration | Authoritative baseline for compliance, least privilege, and repeatable audits. |

---

## CEH v13 AI Perspective

- **Defensive AI advantages:** Machine-learning log analysis groups unusual HTTP status-code spikes, slow-connection anomalies, and repeated path-probing patterns far faster than static thresholds. AI assistants also help audit large Apache/Nginx/IIS configuration bundles for drift against CIS Benchmarks and summarize scan output into prioritized patch tickets.
- **Emerging risks:** Attackers can use automation to correlate exposed banners, `.git` leaks, and newly published CVEs across large estates in minutes. Relying on banner hiding alone is never enough—patch automation and strict configuration enforcement remain mandatory.

---

## Defense, Hardening & Detection Engineering

### Web Server Hardening Blueprint

1. **Least-privilege service account:** Run Apache/Nginx/IIS under dedicated non-privileged accounts with zero shell login and read-only access to web assets.
2. **Isolation (`chroot` / containers):** Confine the web daemon inside hardened containers or isolated root filesystems inside a **DMZ (screened subnet)** separated from internal LANs and databases.
3. **Disable directory indexing & WebDAV:** Turn off auto-indexing globally and disable WebDAV plus unnecessary verbs (`PUT`, `DELETE`, `MOVE`, `TRACE`).
4. **Strip revealing headers:** Suppress version details from `Server` and `X-Powered-By` headers and replace default error pages with generic messages.
5. **Enforce TLS 1.3 + HSTS:** Disable SSL/TLS 1.0/1.1 and weak ciphers; redirect HTTP to HTTPS and advertise `Strict-Transport-Security`.
6. **Deploy & tune a WAF:** Place a Web Application Firewall in front of origin servers to filter anomalous requests, enforce protocol compliance, and provide temporary virtual patches.
7. **Centralized access/error log monitoring:** Forward logs off-host to a SIEM with immutable retention and alerts on error spikes, unusual verbs, or unauthorized file access.

### Safe Hardening Snippets (Banner & Method Controls)

**Apache HTTPD (suppress banners, disable indexing, restrict methods):**

```apache
ServerTokens Prod
ServerSignature Off
Options -Indexes

<Location "/">
    <LimitExcept GET POST HEAD>
        Require all denied
    </LimitExcept>
</Location>
```

**Nginx (suppress version banner, disable auto-indexing):**

```nginx
server_tokens off;
autoindex off;
```

**Microsoft IIS:** Disable Directory Browsing, remove unnecessary handler mappings/WebDAV features, and use Request Filtering to strip `Server` and `X-Powered-By` response headers.

### High-Level Detection Alignment

Monitor three core adversary themes in centralized web server telemetry (mapped conceptually to parent MITRE ATT&CK tactics: **Reconnaissance**, **Initial Access**, and **Impact**):

- **Reconnaissance:** Spikes in `404`/`403` ratios across non-existent paths, repeated `OPTIONS` probes, or requests targeting backup and metadata filenames.
- **Initial Access:** Unexpected `200`/`201` responses on management routes, write methods on static folders, or ambiguous `Content-Length` / `Transfer-Encoding` headers flagged by the proxy/WAF.
- **Impact:** Sudden `502`/`503`/`504` surges, abnormal connection-duration distributions, or modified files detected by file-integrity monitoring inside the web root.

---

## High-Yield Exam Traps & Quick Distinctions

| Concept / Question | Correct CEH Answer / Key Insight | Common Exam Distractor (Trap) |
| :--- | :--- | :--- |
| **HTTP verb that checks allowed methods** | **`OPTIONS`** | `HEAD` (returns headers only, not allowed verb list). |
| **HTTP verb commonly abused with WebDAV uploads** | **`PUT`** (paired with `MOVE` / `DELETE` risks) | `POST` (standard form submission). |
| **Apache directives to minimize server banner info** | **`ServerTokens Prod`** and **`ServerSignature Off`** | Fictional directives like `HideBanner On`. |
| **Primary web server misconfig scanner** | **Nikto** | Nmap alone (general network/port scanner first). |
| **Proxy vs back-end `CL` / `TE` mismatch** | **HTTP Request Smuggling** (`CL.TE` / `TE.CL`) | Cross-Site Request Forgery (CSRF). |
| **Header injection via unsanitized CR/LF** | **HTTP Response Splitting** | Directory Traversal. |
| **Network zone for Internet-facing web servers** | **DMZ (Screened Subnet)** | Internal corporate LAN / database VLAN. |

---

## Practice Check (3 Original 312-50-Style Questions)

**1. A reverse proxy forwards requests using `Content-Length`, while the origin server prioritizes `Transfer-Encoding: chunked` on the same persistent connection. Which vulnerability class results from this disagreement?**
- A. Cross-Site Request Forgery (CSRF)
- B. HTTP Request Smuggling (`CL.TE`)
- C. Web Cache Deception
- D. Directory Listing

<details>
<summary>Show Answer & Rationale</summary>

**Answer: B — HTTP Request Smuggling (`CL.TE`).**
Because the front-end uses `Content-Length` (CL) and the back-end uses `Transfer-Encoding` (TE), request boundaries desynchronize and trailing bytes can prefix the next user's request. Fix it by rejecting dual-header ambiguity and normalizing traffic (ideally HTTP/2 end-to-end).

</details>

**2. Which Apache HTTPD configuration pair minimizes version leakage in both HTTP response headers and default server-generated error footers?**
- A. `ServerTokens Prod` and `ServerSignature Off`
- B. `Options -Indexes` and `TraceEnable On`
- C. `ServerVersion Minimal` and `HeaderError Off`
- D. `AutoIndex Off` and `AllowOverride All`

<details>
<summary>Show Answer & Rationale</summary>

**Answer: A — `ServerTokens Prod` and `ServerSignature Off`.**
`ServerTokens Prod` limits the `Server` HTTP header to `Apache` without OS or version strings, and `ServerSignature Off` removes version footers from generated error and status pages.

</details>

**3. An organization runs a static documentation site on IIS and wants to reduce server-layer risk with least privilege and minimal attack surface. Which combination is MOST effective?**
- A. Enable WebDAV, keep Directory Browsing on, and run under `SYSTEM`
- B. Hide the `Server` header only while leaving default admin consoles public
- C. Disable WebDAV and Directory Browsing, run an unprivileged worker identity inside a DMZ, enforce TLS 1.3 + HSTS, and centralize logs
- D. Allow `PUT` and `DELETE` globally so auditors can inspect site changes

<details>
<summary>Show Answer & Rationale</summary>

**Answer: C.**
Combining attack-surface reduction (disabling WebDAV/indexing), least-privilege execution, network isolation (DMZ), strict transport security (TLS 1.3 + HSTS), and centralized monitoring provides true defense-in-depth—unlike security-by-obscurity header stripping alone.

</details>

---

## Related Repository Resources

- [📘 Module 12 — Evading IDS, Firewalls, and Honeypots](../Module%2012/README.md)
- [📗 Module 14 — Hacking Web Applications](../Module%2014/README.md)
- [🔒 GitHub Security & DevSecOps](../../GitHub_Security/README.md)
- [🎯 CEH v13 Exam Pattern & Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
- [📋 Module 13 Official PDF Reference](./CEHv13%20-%20Module%2013%20-%20Hacking%20Web%20Servers.pdf)
- [📖 CEH v13 Module Hub](../README.md)

---

<div align="center">

[⬅️ Previous: Module 12](../Module%2012/README.md) | [📖 CEH Hub](../README.md) | [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) | [Next: Module 14 ➡️](../Module%2014/README.md)

</div>
