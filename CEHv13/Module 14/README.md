<div align="center">

![CEH v13 Module 14 Banner](../images/banners/module_14_banner.jpg)

# 🛡️ CEH v13 — Module 14: Hacking Web Applications
### Phase 3 (Web, Wireless & Modern Tech) • Blueprint Domain 5 (14% | ~18 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-14%20of%2020-10b981?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-3%20%7C%20Web%20%26%20Modern-06b6d4?style=for-the-badge)](../README.md)
[![Domain](https://img.shields.io/badge/Blueprint-Domain%205-6366f1?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>Beginner-friendly, exam-ready guide to modern multi-tier web application and API security. Covers the OWASP Top 10 (2021), OWASP API Security highlights, XSS, CSRF, SSRF, broken access control, file handling risks, Burp Suite Intruder attack modes, security headers, and SAST/DAST/IAST/RASP testing strategies.</b>
</p>

[📖 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Part 1](./CEHv13%20-%20Module%2014%20-%20Hacking%20Web%20Applications%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2014%20-%20Hacking%20Web%20Applications%20Part%202.pdf) • [Part 3](./CEHv13%20-%20Module%2014%20-%20Hacking%20Web%20Applications%20Part%203.pdf) • [🏠 Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 14 Is Really About**
> While Module 13 checks the **building** (web server software), **Module 14 tests the custom rules and code inside the app**. Almost every flaw comes down to **trusting user input or forgetting to double-check permissions**: trusting text rendered in a browser (**XSS**), trusting an automatic cookie without a secret token (**CSRF**), trusting a URL the server fetches (**SSRF**), or trusting a record ID without confirming ownership (**IDOR / BOLA**).

## Exam Blueprint Snapshot

| Field | CEH v13 Detail |
| :--- | :--- |
| **Blueprint Domain** | **Domain 5: Web Application Hacking** |
| **Exam Weight** | **`14% | ~18 Qs`** (shared across Modules 13, 14, and 15) |
| **Primary Exam Targets** | `312-50` Knowledge Exam & CEH Practical |
| **Core Focus Areas** | OWASP Top 10 (2021), API security, XSS, CSRF, SSRF, IDOR/access control, LFI/RFI & upload safety, deserialization/XXE/command injection, Burp Suite Intruder, security headers, SAST/DAST/IAST/RASP |

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Multi-Tier Web App Model & Stateless HTTP Sessions](#1-multi-tier-web-app-model--stateless-http-sessions)
- [2. OWASP Top 10 (2021) & API Security Highlights](#2-owasp-top-10-2021--api-security-highlights)
- [3. Cross-Site Scripting (XSS) Deep-Dive](#3-cross-site-scripting-xss-deep-dive)
- [4. Cross-Site Request Forgery (CSRF)](#4-cross-site-request-forgery-csrf)
- [5. Server-Side Request Forgery (SSRF) & Cloud Metadata](#5-server-side-request-forgery-ssrf--cloud-metadata)
- [6. Broken Access Control & Authorization Models](#6-broken-access-control--authorization-models)
- [7. File Inclusion, Uploads & High-Risk Injection Classes](#7-file-inclusion-uploads--high-risk-injection-classes)
- [8. Burp Suite Overview & The 4 Intruder Attack Types](#8-burp-suite-overview--the-4-intruder-attack-types)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

![CEH v13 Module 14 Quick-Revision Card](../images/cards/module_14_card.png)

---

## 1. Multi-Tier Web App Model & Stateless HTTP Sessions

Modern web applications split responsibilities across decoupled tiers. Every boundary between tiers needs explicit validation and authorization.

```mermaid
flowchart LR
    Client["Client Tier (Browser / Mobile / SPA)"] --> Edge["Proxy / WAF Tier (TLS & Filtering)"]
    Edge --> App["Application Tier (API / Business Logic)"]
    App --> Data["Data Tier (SQL / NoSQL / Cache / Object Store)"]
```

| Tier | Typical Stack | Common Vulnerability Themes |
| :--- | :--- | :--- |
| **Client (Presentation)** | Browsers, SPAs, mobile clients | DOM-based XSS, reliance on client-side checks, insecure browser token storage |
| **Proxy / Edge** | Nginx, CDN, API Gateway, WAF | Request smuggling, misconfigured CORS, missing security headers |
| **Application Logic** | Node.js, Python, Java, .NET, PHP | Broken access control, SSRF, CSRF, deserialization, insecure file handling |
| **Data Storage** | PostgreSQL, MySQL, MongoDB, Redis | Injection flaws, excessive data exposure, unencrypted or public storage |

### Stateless HTTP & Session Mechanics

HTTP treats every request independently (**stateless**). Applications maintain identity across requests using session cookies or bearer tokens (such as JWTs). Protect session cookies with three core flags:

- **`HttpOnly`:** Blocks client-side JavaScript from reading the cookie (limits XSS cookie exposure).
- **`Secure`:** Ensures the browser only transmits the cookie over HTTPS.
- **`SameSite`:** Controls whether browsers attach the cookie on cross-site requests (key CSRF mitigation).

---

## 2. OWASP Top 10 (2021) & API Security Highlights

### OWASP Top 10 (2021) Complete Mapping

| ID | Category | Core Risk Summary | Primary Engineering Control |
| :--- | :--- | :--- | :--- |
| **A01** | **Broken Access Control** | Users act outside intended permissions (IDOR, privilege escalation) | Server-side deny-by-default authorization checks on every object/route. |
| **A02** | **Cryptographic Failures** | Weak encryption, missing TLS, or plaintext secrets | TLS 1.3 in transit, strong modern encryption/hashing at rest, secret vaults. |
| **A03** | **Injection** | Untrusted input alters SQL, NoSQL, LDAP, or OS commands | Parameterized queries, strict allowlists, avoid shell interpolation. |
| **A04** | **Insecure Design** | Missing security controls in architecture and workflows | Threat modeling, abuse-case review, secure-by-default design patterns. |
| **A05** | **Security Misconfiguration** | Default accounts, verbose errors, open cloud/app settings | Automated hardening baselines, minimal permissions, disabled debug views. |
| **A06** | **Vulnerable & Outdated Components** | Known flaws in libraries, SDKs, or frameworks | SBOM inventory, dependency scanning, timely patching. |
| **A07** | **Identification & Authentication Failures** | Weak auth, credential stuffing, broken session rotation | MFA, rate limiting, strong password hashing, session regeneration. |
| **A08** | **Software & Data Integrity Failures** | Untrusted updates, insecure CI/CD, unsafe deserialization | Signed artifacts, integrity checks, avoid deserializing untrusted blobs. |
| **A09** | **Security Logging & Monitoring Failures** | Attacks occur without audit trails or timely alerts | Centralized SIEM ingestion, structured security events, alert verification. |
| **A10** | **Server-Side Request Forgery (SSRF)** | Server fetches attacker-chosen internal or cloud URLs | Outbound allowlists, block link-local/private IPs, disable blind redirects. |

### OWASP API Security Top 10 Highlights

| API Risk | What Goes Wrong | Core Fix |
| :--- | :--- | :--- |
| **BOLA (Broken Object Level Authorization)** | API accepts an object identifier and skips ownership verification (API equivalent of IDOR) | Enforce per-object owner/tenant authorization on every endpoint. |
| **Broken Authentication** | Weak tokens, missing expiration, or unthrottled login/reset endpoints | Short-lived signed tokens, strict verification, rate limits, MFA. |
| **Excessive Data Exposure (Property-Level Auth)** | API returns full database objects and trusts the UI to hide sensitive fields | Use explicit response DTOs/schemas; return only authorized fields. |

---

## 3. Cross-Site Scripting (XSS) Deep-Dive

XSS occurs when untrusted data is rendered into a web page in a way the browser interprets as **active script** instead of **passive text**.

```mermaid
flowchart TB
    Input["Untrusted User Input"] --> Stored["Stored XSS: Saved in DB, runs for every viewer"]
    Input --> Reflected["Reflected XSS: Echoed from request parameter to response"]
    Input --> DOM["DOM-Based XSS: Client JS reads source into unsafe sink"]
    Stored --> Fix["Defense: Context-Aware Output Encoding + Strict CSP"]
    Reflected --> Fix
    DOM --> Fix
```

| XSS Type | Where Input Travels | Delivery Pattern | Risk Level |
| :--- | :--- | :--- | :--- |
| **Stored (Persistent)** | Saved inside database / backend store | Executes automatically when users view the page | Highest (affects many users passively) |
| **Reflected (Non-Persistent)** | Sent in URL/form and bounced immediately back | Usually requires user interaction with a crafted link | Medium–High |
| **DOM-Based** | Stays client-side (URL/storage **source** → DOM **sink**) | Browser script writes untrusted text directly as HTML/code | Medium–High (invisible to server logs) |

### Conceptual Safe Defense Example (Context-Aware Encoding)

Never drop raw user text into HTML, attributes, or inline scripts. Encode characters according to the output context so browsers treat them strictly as plain text:

| Output Context | Unsafe Handling Concept | Safe Handling Concept |
| :--- | :--- | :--- |
| **HTML Body** | Inserting untrusted comment text as raw HTML | Render via text node (`textContent`) or encode `<`, `>`, `&`, `"`, `'` to entities (`&lt;`, `&gt;`, `&amp;`, `&quot;`, `&#39;`). |
| **HTML Attribute** | Placing input unquoted inside attributes | Always quote attributes and apply attribute-specific encoding. |
| **JavaScript / JSON** | Concatenating input into script strings | Pass structured JSON safely; never evaluate dynamic strings with `eval()`. |
| **Defense-in-Depth** | Relying on blocklist word filtering alone | Pair context-aware encoding with a strict **Content-Security-Policy (CSP)** and `HttpOnly` cookies. |

---

## 4. Cross-Site Request Forgery (CSRF)

CSRF abuses the browser's habit of **automatically attaching session cookies** to requests sent toward a domain where the user is already signed in.

```mermaid
sequenceDiagram
    autonumber
    actor User as Authenticated User
    participant ThirdParty as Untrusted Third-Party Site
    participant App as Target Web App

    User->>App: Signs in (browser stores session cookie)
    User->>ThirdParty: Opens an external page while session is active
    ThirdParty-->>User: Triggers a hidden cross-site state-changing request
    User->>App: Sends request (browser attaches cookie automatically)
    App-->>User: Accepts action if no anti-CSRF token or SameSite check exists
```

### CSRF Defenses

1. **Anti-CSRF Synchronizer Token:** Issue a cryptographically random, unpredictable token tied to the user's session, include it in state-changing forms/headers, and verify it server-side before committing changes.
2. **Double-Submit / Custom Header Pattern:** For SPA/API flows, enforce custom headers or token-matching combined with strict CORS policies.
3. **`SameSite` Cookie Attribute:**

| Attribute Value | Cross-Site Cookie Behavior | Recommended Use |
| :--- | :--- | :--- |
| **`SameSite=Strict`** | Never sent on cross-site requests (even link clicks) | High-security admin portals and banking workflows. |
| **`SameSite=Lax`** | Sent on safe top-level `GET` navigations; withheld on cross-site `POST` | Balanced default for most consumer web apps. |
| **`SameSite=None`** | Sent on all cross-site requests (must pair with `Secure`) | Only for deliberate federated/embedded cross-site flows. |

---

## 5. Server-Side Request Forgery (SSRF) & Cloud Metadata

In an SSRF flaw, an app feature that fetches remote resources (URL previews, webhooks, PDF importers) accepts an unvalidated address and makes requests **from inside the server's trusted network**.

```mermaid
flowchart LR
    Client["External Requester"] -->|"Supplies untrusted URL"| App["Vulnerable Web App"]
    App -->|"Server-originated request"| Internal["Internal Admin API / Private Subnet"]
    App -->|"Link-local request"| Meta["Cloud Metadata (169.254.169.254)"]
```

### Cloud Metadata Service Exposure (`169.254.169.254`)

| Cloud Environment | Metadata Risk Note | Hardening Requirement |
| :--- | :--- | :--- |
| **AWS EC2 (IMDSv1 vs IMDSv2)** | Legacy IMDSv1 allows simple single-request metadata reads | Mandate **IMDSv2** (requires a session token via `PUT` with TTL header) and set hop limit to `1` for containers. |
| **Google Cloud (GCP)** | Internal metadata hostname exposes instance/service-account data | Require the `Metadata-Flavor: Google` header and enforce least-privilege IAM roles. |
| **Microsoft Azure** | Link-local endpoint exposes instance identity metadata | Require the `Metadata: true` header and scope managed identities narrowly. |

**SSRF Defense Checklist:** Enforce strict domain/scheme allowlists (`https` only), resolve DNS and block RFC 1918 private/loopback/link-local ranges (`169.254.169.254`, `127.0.0.0/8`), disable automatic HTTP redirects, and apply egress firewalling.

---

## 6. Broken Access Control & Authorization Models

### IDOR & Escalation Types

- **IDOR (Insecure Direct Object Reference):** Modifying a visible identifier (such as an invoice or profile ID) lets a user access someone else's record because the backend skipped an ownership check.
- **Horizontal Privilege Escalation:** Accessing resources belonging to a **peer** user at the same role level (User A viewing User B's order).
- **Vertical Privilege Escalation:** Gaining capabilities reserved for a **higher** privilege level (standard user invoking an admin endpoint).

### RBAC vs ABAC

| Model | Decision Basis | Strength | Best Fit |
| :--- | :--- | :--- | :--- |
| **RBAC (Role-Based Access Control)** | Assigned role (Viewer, Editor, Admin) | Simple to audit and administer | Standard apps with clear, stable job roles. |
| **ABAC (Attribute-Based Access Control)** | Context attributes (owner ID, tenant, department, time, IP) | Fine-grained per-resource control | Multi-tenant SaaS, cloud IAM, zero-trust APIs. |

Always enforce authorization **on the server**, default to **deny**, and use unpredictable identifiers (UUIDs) only as defense-in-depth—never as a substitute for ownership verification.

---

## 7. File Inclusion, Uploads & High-Risk Injection Classes

### File Inclusion, Path Traversal & Uploads

| Weakness | Core Risk Concept | Key Safe Design Pattern |
| :--- | :--- | :--- |
| **Path Traversal** | User-controlled filenames escape intended storage directories via relative segments | Strip directory components, canonicalize paths, enforce a fixed root directory. |
| **LFI (Local File Inclusion)** | Server dynamically loads a local file chosen by untrusted input (exposing configs/source) | Map user selections through a static server-side allowlist ID (never pass paths to include APIs). |
| **RFI (Remote File Inclusion)** | Server fetches and executes a file from an external URL (e.g., unsafe remote-include settings) | Disable remote file inclusion (`allow_url_include = Off`), disallow dynamic code loading. |
| **Unsafe File Uploads** | Unrestricted uploads allow oversized files, overwritten paths, or executable content | Validate MIME + magic bytes + extension allowlist, rename randomly, store outside web root with non-exec permissions. |

### Other High-Yield App Flaws (Conceptual)

| Vulnerability | Conceptual Mechanism | Primary Remediation |
| :--- | :--- | :--- |
| **Insecure Deserialization** | App reconstructs live objects from untrusted serialized data streams | Never deserialize untrusted binary blobs; use strict data formats (JSON) with schema validation and integrity signatures. |
| **XXE (XML External Entity)** | Misconfigured XML parser resolves external entity references (local files or internal URLs) | Disable DTDs and external entity resolution in the XML parser; prefer JSON where practical. |
| **Command Injection** | Untrusted input is concatenated into an OS command interpreter call | Avoid shell execution completely; use native language APIs or strictly validated argument arrays. |

---

## 8. Burp Suite Overview & The 4 Intruder Attack Types

**Burp Suite** is the standard intercepting proxy and web testing workbench referenced throughout CEH v13.

| Core Component | Primary Function |
| :--- | :--- |
| **Proxy** | Intercepts, inspects, and modifies HTTP/S requests and responses between browser and app. |
| **Repeater** | Replays modified requests manually to verify authorization checks or header behavior. |
| **Intruder** | Automates parameterized request testing across defined insertion positions (see 4 modes below). |
| **Scanner / Decoder / Comparer / Sequencer** | Automated checks (Pro), encoding conversions, response diffing, and session-token randomness analysis. |

### High-Yield Exam Topic: Burp Intruder's 4 Attack Types

```mermaid
flowchart TB
    Intruder["Burp Intruder Attack Modes"]
    Intruder --> S["Sniper: 1 payload set, 1 position at a time"]
    Intruder --> B["Battering Ram: 1 payload set, same value in ALL positions"]
    Intruder --> P["Pitchfork: Multiple sets, zipped in lockstep (1+1, 2+2)"]
    Intruder --> C["Cluster Bomb: Multiple sets, ALL combinations (Cartesian product)"]
```

| Attack Mode | Payload Sets | How Positions Are Populated | Request Volume Example (2 positions, 10 items each) | Best Exam Use Case |
| :--- | :---: | :--- | :---: | :--- |
| **Sniper** | **1** | Inserts payload into **one** position at a time while others stay baseline | `10 + 10 = 20` | Fuzzing parameters individually |
| **Battering Ram** | **1** | Places the **exact same** payload in **every** position simultaneously | `10` | Testing identical values across paired fields |
| **Pitchfork** | **Multiple** (1 per slot) | Steps through lists **in parallel** (row 1 with row 1); stops at shortest list | `10` | Paired values / known mappings |
| **Cluster Bomb** | **Multiple** (1 per slot) | Tests **every permutation** (Cartesian product) across all sets | `10 × 10 = 100` | Exhaustive multi-field combinations |

---

## CEH v13 AI Perspective

- **AI-assisted code review:** Large language models help surface risky data flows (unencoded DOM sinks, missing object-level authorization, unsafe XML parsers) during pull-request reviews when paired with deterministic SAST rules and human verification.
- **Adaptive WAF & bot tuning:** ML-based traffic baselining distinguishes legitimate API bursts from automated fuzzing or scraping, reducing noisy false positives compared with rigid static signatures alone.
- **Modern caution:** Treat any AI-generated output returned to users as untrusted input—apply the same output encoding, authorization checks, and schema validation before rendering or invoking downstream tools.

---

## Defense, Hardening & Detection Engineering

### Essential Security HTTP Response Headers

| Header | Example Baseline | Threat Mitigated |
| :--- | :--- | :--- |
| **`Content-Security-Policy` (CSP)** | `default-src 'self'; object-src 'none'; frame-ancestors 'none';` | Limits script/resource origins to reduce XSS and framing impact. |
| **`Strict-Transport-Security` (HSTS)** | `max-age=31536000; includeSubDomains; preload` | Prevents protocol downgrade and TLS-stripping attacks. |
| **`X-Frame-Options`** | `DENY` or `SAMEORIGIN` | Defends against **Clickjacking** (legacy counterpart to CSP `frame-ancestors`). |
| **`X-Content-Type-Options`** | `nosniff` | Stops MIME-type confusion by forcing declared content types. |
| **`Referrer-Policy`** | `strict-origin-when-cross-origin` | Prevents sensitive URL query parameters leaking cross-origin. |
| **`Permissions-Policy`** | `camera=(), microphone=(), geolocation=()` | Disables unneeded browser APIs to shrink client-side surface. |

### Application Security Testing Matrix (SAST / DAST / IAST / RASP)

| Approach | Analysis Type | Source Code Needed? | SDLC Stage | Strength / Trade-off |
| :--- | :--- | :---: | :--- | :--- |
| **SAST** (Static) | White-box source/bytecode scan | Yes | Coding / CI | Finds root-cause flaws early; can produce false positives without runtime context. |
| **DAST** (Dynamic) | Black-box running-app testing | No | Staging / QA | Mirrors external attacker behavior; cannot point directly to exact source lines. |
| **IAST** (Interactive) | Gray-box instrumented runtime | Partial (agent) | QA / Integration | High accuracy combining runtime flow + code location; language-agent dependent. |
| **RASP** (Self-Protection) | In-app runtime defense & telemetry | Runtime agent | Production | Detects/blocks suspicious calls inside the app; slight runtime overhead. |

### WAF Tuning & High-Level Detection

- **WAF strategy:** Deploy Web Application Firewalls in *monitor/log* mode first to baseline legitimate API traffic, tune false positives per route, then switch high-confidence rules to *block*. A WAF supplements—never replaces—secure code.
- **High-level telemetry (parent tactics: Initial Access, Execution, Credential Access):** Centralize WAF alerts, authorization-failure spikes (`401`/`403` across sequential IDs), unexpected outbound server requests, and suspicious file-upload metadata in the SIEM.

---

## High-Yield Exam Traps & Quick Distinctions

| Concept | Correct CEH Distinction | Common Exam Trap |
| :--- | :--- | :--- |
| **Burp Intruder: Pitchfork vs Cluster Bomb** | **Pitchfork** pairs row-by-row (`N` requests). **Cluster Bomb** tries all combinations (`N × M` requests). | Mixing up parallel iteration with Cartesian product. |
| **XSS vs CSRF** | **XSS** runs untrusted script in the victim's browser. **CSRF** forces an authenticated browser to send an unwanted request. | Thinking `HttpOnly` alone stops CSRF (it helps XSS cookie theft, not CSRF). |
| **DOM-based XSS** | Untrusted **source** flows to a dangerous client-side **sink** entirely inside the browser. | Looking for DOM XSS inside server-side logs only. |
| **SSRF Metadata IP** | **`169.254.169.254`**; mitigate with **IMDSv2** + egress allowlists. | Confusing SSRF (server makes request) with CSRF (victim browser makes request). |
| **LFI vs RFI** | **LFI** targets local server files; **RFI** fetches external URLs (e.g., `allow_url_include` enabled). | Assuming disabling outbound DNS alone prevents LFI. |
| **Clickjacking Header** | **`X-Frame-Options: DENY`/`SAMEORIGIN`** or CSP `frame-ancestors`. | Confusing with `X-Content-Type-Options: nosniff`. |
| **SAST vs DAST** | **SAST** reads source code (white-box); **DAST** tests running apps externally (black-box). | Assuming DAST fixes source code automatically. |

---

## Practice Check (3 Original 312-50-Style Questions)

**1. An authorized tester has two lists of equal length (25 identifiers and 25 matching tokens) and wants Burp Intruder to submit row 1 with row 1, row 2 with row 2, and so on (25 total requests). Which attack mode should be selected?**
- A. Sniper
- B. Battering Ram
- C. Pitchfork
- D. Cluster Bomb

<details>
<summary>Show Answer & Rationale</summary>

**Answer: C — Pitchfork.**
Pitchfork accepts multiple payload sets and iterates through them in lockstep (one item from each list per request). Cluster Bomb would send `25 × 25 = 625` combinations instead.

</details>

**2. A web application hosted on AWS EC2 fetches user-provided webhook URLs. Which combination provides the strongest defense against SSRF targeting instance credentials?**
- A. Rely on `X-Frame-Options: DENY` and `HttpOnly` cookies
- B. Enforce IMDSv2 (session-token requirement), apply strict outbound domain allowlists, block private/link-local IPs, and disable redirects
- C. Base64-encode the webhook URL before requesting it
- D. Add `SameSite=Strict` to the application session cookie

<details>
<summary>Show Answer & Rationale</summary>

**Answer: B.**
IMDSv2 prevents simple single-request metadata retrieval, while strict allowlisting, IP blocking (`169.254.169.254` and private ranges), and disabling redirects prevent the server from pivoting internally.

</details>

**3. Client-side JavaScript reads a URL fragment and writes it straight into the DOM using an HTML-parsing sink, with nothing passing through the server. Which vulnerability is this, and what prevents CSRF separately?**
- A. Stored XSS; prevent CSRF with `X-Content-Type-Options: nosniff`
- B. Reflected XSS; prevent CSRF with `server_tokens off`
- C. DOM-based XSS; prevent CSRF with anti-CSRF synchronizer tokens and `SameSite` cookies
- D. XXE; prevent CSRF with IMDSv2

<details>
<summary>Show Answer & Rationale</summary>

**Answer: C.**
Data moving purely inside browser JavaScript from a source to an unsafe sink is **DOM-based XSS**. **CSRF** is a distinct flaw mitigated by unpredictable anti-CSRF tokens and `SameSite=Lax`/`Strict` cookies.

</details>

---

## Related Repository Resources

- [📘 Module 13 — Hacking Web Servers](../Module%2013/README.md)
- [📕 Module 15 — SQL Injection](../Module%2015/README.md)
- [🔒 GitHub Security & DevSecOps](../../GitHub_Security/README.md)
- [🎯 CEH v13 Exam Pattern & Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
- [📋 PDF Part 1](./CEHv13%20-%20Module%2014%20-%20Hacking%20Web%20Applications%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2014%20-%20Hacking%20Web%20Applications%20Part%202.pdf) • [Part 3](./CEHv13%20-%20Module%2014%20-%20Hacking%20Web%20Applications%20Part%203.pdf)
- [📖 CEH v13 Module Hub](../README.md)

---

<div align="center">

[⬅️ Previous: Module 13](../Module%2013/README.md) | [📖 CEH Hub](../README.md) | [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) | [Next: Module 15 ➡️](../Module%2015/README.md)

</div>
