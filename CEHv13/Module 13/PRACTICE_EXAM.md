<div align="center">

# 🎯 CEH v13 — Module 13: Hacking Web Servers Practice Examination
### 30 Original Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational questions** align with **CEH Exam Blueprint v5.0 — Domain 5: Web Application Hacking (`18 / 125`, `14.4%`, shared across Modules 13–15)**. Attempt every item before reading the conceptual explanations at the end. All example addresses use reserved **RFC 5737** ranges.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** Which HTTP status code indicates that a client **is authenticated** yet **lacks permission** to access the requested resource?
- A) `200 OK`
- B) `302 Found`
- C) `401 Unauthorized`
- D) `403 Forbidden`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Authorization failures after valid authentication return `403 Forbidden`, signaling that permissions—not missing credentials—blocked access.

</details>

**Q2.** What does **HTTP `401 Unauthorized`** specifically signify?
- A) Valid authentication credentials are missing or invalid
- B) The web server crashed internally
- C) Too many redirects occurred
- D) File was permanently moved

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** `401 Unauthorized` denotes missing or invalid authentication proof, prompting the client to supply credentials.

</details>

**Q3.** Why should administrators strip or minimize `Server` and `X-Powered-By` HTTP response headers?
- A) To disable TLS encryption
- B) To reduce casual version disclosure and automated banner fingerprinting
- C) To prevent DNS queries
- D) To stop cookies from expiring

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Reducing verbose server headers limits passive version profiling, though timely patching remains the real underlying control.

</details>

**Q4.** What is the risk of leaving **directory listing (`autoindex`)** enabled on Apache or Nginx?
- A) Prevents HTML pages from loading
- B) Exposes backup files, internal scripts, and folder structures publicly
- C) Breaks TLS certificates immediately
- D) Blocks POST requests

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Auto-generated folder indexes expose unintended files, scripts, and internal structure to any external visitor.

</details>

**Q5.** Why is **WebDAV** (`Web Distributed Authoring and Versioning`) disabled unless explicitly required?
- A) It slows down Wi-Fi connections
- B) Misconfigured HTTP write methods (`PUT`/`DELETE`) risk unauthorized file uploads or tampering
- C) It disables IPv4 routing
- D) It blocks search engine indexing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** HTTP write extensions broaden the file-modification surface; disabling unused WebDAV methods limits tampering risk.

</details>

**Q6.** What architectural disagreement causes **HTTP Request Smuggling (`CL.TE` / `TE.CL`)**?
- A) Client browsers ignoring CSS styles
- B) Front-end proxy and back-end server interpreting `Content-Length` vs. `Transfer-Encoding: chunked` boundaries differently
- C) DNS resolvers using UDP port `53`
- D) Routers dropping ICMP echo replies

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Request smuggling arises when intermediary proxies and origins disagree on message-length framing across `Content-Length` and `Transfer-Encoding`.

</details>

**Q7.** Which protocol transition greatly reduces classic HTTP/1.1 request-smuggling ambiguity when deployed end to end?
- A) HTTP/0.9
- B) Telnet
- C) HTTP/2 end-to-end framing (without unsafe HTTP/1.1 downgrades)
- D) Cleartext FTP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Uniform end-to-end HTTP/2 framing avoids ambiguous text-based length boundaries between proxies and origin servers.

</details>

**Q8.** What is the main hazard of accidentally leaving a `.git/` repository folder inside a public web root?
- A) Slightly larger CSS files
- B) Exposure of source code history, internal structure, and potentially embedded secrets
- C) Slower TLS handshakes
- D) Invalid DNS MX records

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Exposed version-control metadata inside a web root allows reconstruction of source files, commits, and sensitive history.

</details>

**Q9.** Running a web server worker process under a **non-privileged dedicated account** implements which core principle?
- A) Security through obscurity
- B) Principle of least privilege
- C) Full administrator convenience
- D) Availability elimination

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Least-privilege worker accounts contain potential compromise strictly to the minimum permissions required for serving web content.

</details>

**Q10.** Which HTTP method should normally be disabled on hardened production web servers to prevent diagnostic reflection abuse?
- A) `GET`
- B) `HEAD`
- C) `TRACE`
- D) `POST`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Disabling unused diagnostic methods such as `TRACE` shrinks unnecessary HTTP attack surface.

</details>

**Q11.** What is **web cache poisoning** conceptually?
- A) Overwriting local ARP caches on switches
- B) Tricking a shared HTTP cache into storing a manipulated response that gets served to other visitors
- C) Deleting browser bookmarks remotely
- D) Flooding UDP port `123`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Cache poisoning abuses unkeyed HTTP inputs so a shared cache stores and redistributes altered responses to subsequent visitors.

</details>

**Q12.** Which tool category checks web servers against known default files, outdated software signatures, and insecure headers during authorized audits?
- A) Web server vulnerability scanner (e.g., Nikto)
- B) Switch CAM table cleaner
- C) Hardware soldering iron
- D) BGP route reflector

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Web server auditors check common misconfigurations, outdated banners, risky methods, and exposed default files efficiently.

</details>

**Q13.** What does **HTTP status code `429`** communicate to a client?
- A) File deleted permanently
- B) Too Many Requests (rate limiting triggered)
- C) TLS certificate expired
- D) Internal database timeout

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Status `429` signals rate-limit enforcement, helping throttle abusive request bursts before exhausting server capacity.

</details>

**Q14.** Which benchmark suite provides widely adopted, vendor-neutral hardening checklists for Apache, Nginx, and Microsoft IIS?
- A) CIS (Center for Internet Security) Benchmarks
- B) WEP Key Guidelines
- C) Legacy Telnet RFC
- D) Unencrypted FTP Defaults

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** CIS Benchmarks codify repeatable, tested baseline configurations across Apache, Nginx, IIS, and operating systems.

</details>

**Q15.** Why do organizations isolate web servers inside a **DMZ** and separate container/chroot environments?
- A) To disable firewall rules entirely
- B) To contain compromise and restrict lateral movement toward internal networks and host OS files
- C) To increase banner disclosure
- D) To remove TLS requirements

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Network segmentation and container/filesystem isolation restrict lateral movement and host exposure if a service fails.

</details>

**Q16.** What risk arises from storing `.bak`, `.old`, or `.swp` configuration backups inside a live document root?
- A) Faster page caching
- B) Servers may serve unprocessed source code or credentials as downloadable plain text
- C) Automatic DNSSEC signing
- D) Improved error handling

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Non-executable backup extensions bypass server interpreters and may be downloaded directly as readable configuration text.

</details>

**Q17.** What defensive role does a **reverse proxy / CDN** provide in front of origin web servers?
- A) Exposes internal database ports publicly
- B) Terminates TLS, absorbs floods, normalizes HTTP framing, and hides origin server IPs
- C) Removes authentication checks
- D) Replaces software patching permanently

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Reverse proxies shield origin addresses, enforce TLS centrally, normalize requests, and absorb volumetric traffic bursts.

</details>

**Q18.** Why should web servers **disable Server-Side Includes (SSI)** when unnecessary?
- A) SSI disables fonts in Chrome
- B) Misconfigured SSI directives can expose unintended server data or execute unintended handlers
- C) SSI blocks HTTPS redirects
- D) SSI stops `GET` requests

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Legacy server-side templating extensions widen risk if untrusted input reaches directive parsers; disable them unless needed.

</details>

**Q19.** Which HTTP status class (`5xx`) indicates the problem occurred on the **server side** (such as `500`, `502`, or `503`)?
- A) `2xx`
- B) `3xx`
- C) `4xx`
- D) `5xx`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** HTTP `5xx` responses reflect backend or gateway processing failures rather than malformed client syntax (`4xx`).

</details>

**Q20.** Why is **centralized web access and error log forwarding** vital even after hardening a server?
- A) To preserve evidence and detect scanning, authorization anomalies, and runtime failures promptly
- B) To encrypt static images
- C) To reduce server CPU to zero
- D) To disable TLS verification

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Off-host log centralization preserves forensic integrity and highlights scanning, abuse, and outage trends early.

</details>

---

## Part B — 5 Scenario-Based Questions

**Q21.** During an authorized audit of `192.0.2.20`, a browser visiting `/backups/` renders a clickable list showing database dumps and `.old` config files. What two fixes resolve this immediately?
- A) Disable directory indexing and remove backup artifacts from the public web root
- B) Rename `/backups/` to `/old/` only
- C) Switch HTTP to TCP port `23`
- D) Increase log retention only without removing the files

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Removing sensitive backups from web-accessible directories and disabling directory indexing eliminates both discovery and exposure.

</details>

**Q22.** A front-end proxy and back-end app server (`198.51.100.30`) parse chunked headers inconsistently during security review. What is the best structural fix?
- A) Disable HTTPS entirely
- B) Upgrade to consistent end-to-end HTTP/2 framing and reject ambiguous duplicate framing headers
- C) Add random banners to responses
- D) Turn off reverse proxy buffering

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Consistent framing validation and end-to-end HTTP/2 remove parsing mismatches between proxy tiers.

</details>

**Q23.** An external audit shows an organization's Microsoft IIS server allows unauthenticated `PUT` uploads inside a content folder. Which action belongs first in hardening?
- A) Disable unnecessary WebDAV/HTTP write methods and enforce strict directory permissions
- B) Publish a warning inside `robots.txt`
- C) Increase server RAM only
- D) Disable Windows Firewall

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Removing unnecessary HTTP write methods closes unauthorized upload risk immediately while permissions enforce defense in depth.

</details>

**Q24.** A production Nginx container (`203.0.113.12`) runs as `root` with write access to the entire application directory. If a server flaw occurs, what changes limit blast radius?
- A) Add more public admin panels
- B) Run as a dedicated low-privilege user, mount code read-only, and enforce minimal container capabilities
- C) Turn off access logs
- D) Enable directory listing for easy debugging

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Non-root execution, read-only mounts, and dropped capabilities sharply reduce impact if an attacker exploits a worker flaw.

</details>

**Q25.** Automated scanners flag verbose `Apache/2.4.x` stack traces revealing internal file paths on `500` error pages. What remediation aligns with defense in depth?
- A) Suppress verbose headers/error details externally while logging full diagnostics privately on the SIEM
- B) Print full database credentials on error pages
- C) Ignore all `500` errors permanently
- D) Disable patching schedules

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Generic external error pages reduce reconnaissance leakage while full private logs retain debugging and SOC visibility.

</details>

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How does a **web server vulnerability** differ from a **web application vulnerability**?
- A) Web server flaws target hosting software/OS configuration (Apache/Nginx/IIS defaults); web app flaws target custom application logic (XSS/IDOR/SQLi)
- B) Web server flaws only exist on Android phones
- C) Web app flaws only involve DNS zone transfers
- D) There is no difference between the two

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Server security focuses on daemon/OS hardening, whereas application security focuses on custom business code and input handling.

</details>

**Q27.** How does HTTP **`401 Unauthorized`** differ from HTTP **`403 Forbidden`**?
- A) `401` means credentials are missing/invalid (unauthenticated); `403` means identity is known yet access is denied (unauthorized)
- B) `403` means the server is offline; `401` means page moved
- C) `401` applies only to images
- D) Both mean identical success states

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** `401` asks *who are you?*; `403` says *I know who you are, and access is denied*.

</details>

**Q28.** How does **CL.TE** differ from **TE.CL** in HTTP Request Smuggling?
- A) In CL.TE, the front-end uses `Content-Length` and back-end uses `Transfer-Encoding`; in TE.CL, those roles are reversed
- B) CL.TE affects UDP; TE.CL affects ARP
- C) CL.TE fixes TLS; TE.CL breaks DNS
- D) Both describe identical browser cookies

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Both variants reflect framing-parser mismatches, differing only in which tier trusts `Content-Length` versus `Transfer-Encoding`.

</details>

**Q29.** How does **web cache poisoning** differ from **directory listing**?
- A) Cache poisoning injects altered content into shared cache responses served to others; directory listing simply exposes raw file indexes on an unhardened folder
- B) Directory listing encrypts traffic; cache poisoning signs certificates
- C) Both only occur over SSH
- D) Cache poisoning requires physical USB drives

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Directory listing exposes existing folder contents; cache poisoning corrupts cached responses served across users.

</details>

**Q30.** How does a **reverse proxy** differ from a **forward proxy**?
- A) A reverse proxy sits in front of *servers* (shielding/load-balancing origins); a forward proxy sits in front of *clients* (mediating outbound access)
- B) A forward proxy encrypts databases; a reverse proxy assigns DHCP leases
- C) Both sit exclusively inside a browser tab
- D) Reverse proxies work only on wireless networks

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Forward proxies broker client egress; reverse proxies protect and distribute traffic toward backend servers.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[⬅️ Module 12 Exam](../Module%2012/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [➡️ Module 14 Exam](../Module%2014/PRACTICE_EXAM.md)**

</div>
