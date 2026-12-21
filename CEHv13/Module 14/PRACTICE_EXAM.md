<div align="center">

# 🎯 CEH v13 — Module 14: Hacking Web Applications Practice Examination
### 30 Original Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational questions** align with **CEH Exam Blueprint v5.0 — Domain 5: Web Application Hacking (`18 / 125`, `14.4%`, shared across Modules 13–15)**. Attempt every item before reading the conceptual explanations at the end. All example addresses use reserved **RFC 5737** ranges.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** Which **OWASP Top 10 (2021)** category covers **Insecure Direct Object References (IDOR)**, where changing a record identifier reveals another user's resource?
- A) A01: Broken Access Control
- B) A06: Vulnerable and Outdated Components
- C) A09: Security Logging and Monitoring Failures
- D) A04: Insecure Design

**Q2.** Which **OWASP API Security** risk corresponds directly to IDOR on Application Programming Interface (API) object endpoints?
- A) Broken Object Level Authorization (BOLA)
- B) Weak Wi-Fi cipher selection
- C) DNS cache poisoning
- D) MAC address spoofing

**Q3.** Which type of **Cross-Site Scripting (XSS)** saves untrusted script input on the server so it runs for every future visitor viewing that page?
- A) Reflected XSS
- B) Stored (Persistent) XSS
- C) Self-XSS
- D) Local File Inclusion

**Q4.** What defines **DOM-based XSS**?
- A) Processing happens strictly on a backend database trigger
- B) Client-side JavaScript reads untrusted data and updates the Document Object Model (DOM) unsafely without needing server reflection
- C) A router modifies ARP caches
- D) An attacker opens a physical USB port

**Q5.** What is the **primary root-cause defense** against Cross-Site Scripting (XSS)?
- A) Context-aware output encoding (paired with Content Security Policy)
- B) Disabling HTTPS
- C) Hiding source code comments
- D) Moving web servers to port `8080`

**Q6.** Which mechanism defends reliably against **Cross-Site Request Forgery (CSRF)** on state-changing requests?
- A) Unpredictable anti-CSRF synchronizer tokens plus `SameSite` cookies
- B) Renaming login pages
- C) Base64-encoding form inputs
- D) Turning off browser caching

**Q7.** Which vulnerability tricks a **backend web server** into making unauthorized requests toward internal networks or cloud metadata endpoints (`169.254.169.254`)?
- A) Clickjacking
- B) Server-Side Request Forgery (SSRF)
- C) Tailgating
- D) MAC Flooding

**Q8.** Which AWS Instance Metadata Service enhancement mitigates simple GET-based SSRF credential leakage?
- A) Disabling TLS
- B) Requiring **IMDSv2** session tokens obtained via custom HTTP `PUT` headers and hop limits
- C) Exposing metadata on public DNS
- D) Setting wide wildcard permissions

**Q9.** Which **Burp Suite Intruder** attack mode uses a single payload list and tests **one marker position at a time**?
- A) Sniper
- B) Battering Ram
- C) Pitchfork
- D) Cluster Bomb

**Q10.** Which **Burp Suite Intruder** attack mode generates the full Cartesian product (`N × M`) across multiple independent payload lists?
- A) Sniper
- B) Battering Ram
- C) Pitchfork
- D) Cluster Bomb

**Q11.** Which **Burp Suite Intruder** attack mode places the **same** payload into *every* marked slot simultaneously?
- A) Sniper
- B) Battering Ram
- C) Pitchfork
- D) Cluster Bomb

**Q12.** Which HTTP response header defends against **Clickjacking** (framing a site inside an invisible overlay)?
- A) `X-Frame-Options: DENY` (or CSP `frame-ancestors 'none'`)
- B) `X-Powered-By`
- C) `Server`
- D) `Accept-Language`

**Q13.** Which HTTP header stops browsers from guessing MIME content types and executing mislabeled uploads as scripts?
- A) `X-Content-Type-Options: nosniff`
- B) `Retry-After`
- C) `Host`
- D) `Referer`

**Q14.** What risk is associated with **XML External Entity (XXE)** processing?
- A) Slow Wi-Fi handshakes
- B) Unsafe XML parsers resolving external entity references to disclose local files or trigger internal requests
- C) Overloading Layer 2 switch CAM tables
- D) Weakening AES key sizes

**Q15.** What makes **insecure deserialization** hazardous?
- A) Slightly longer download times
- B) Reconstructing untrusted serialized objects can trigger unintended application logic or code execution
- C) Broken font rendering
- D) Invalid DNS MX preference numbers

**Q16.** Which security testing methodology inspects **application source code** before runtime (white-box)?
- A) DAST (Dynamic Application Security Testing)
- B) SAST (Static Application Security Testing)
- C) Penetration testing via phone
- D) Wireless wardriving

**Q17.** Which control **blocks suspicious runtime behavior from inside the running application itself**?
- A) RASP (Runtime Application Self-Protection)
- B) Static README file
- C) Public WHOIS lookup
- D) Manual log printing

**Q18.** Why should file-upload features store user uploads **outside the executable web root**?
- A) To reduce font sizes
- B) To prevent uploaded files from being interpreted and executed as server-side code
- C) To disable TLS encryption
- D) To expose internal directory listings

**Q19.** What is a **Software Bill of Materials (SBOM)** used for under OWASP A06?
- A) Tracking employee shift schedules
- B) Maintaining a complete inventory of third-party libraries and dependencies to spot outdated components
- C) Recording ARP cache entries
- D) Creating Wi-Fi guest passphrases

**Q20.** Which authorization model evaluates dynamic attributes such as role, time of day, device posture, and resource ownership?
- A) Attribute-Based Access Control (ABAC)
- B) Open unauthenticated access
- C) Client-side hidden buttons
- D) Security through obscurity

---

## Part B — 5 Scenario-Based Questions

**Q21.** An authenticated shopper at `192.0.2.15` edits an API invoice identifier from `1042` to `1043` and views another customer's receipt. Which control addresses the root cause?
- A) Hide the URL bar using CSS
- B) Enforce server-side object-level ownership and authorization checks on every request
- C) Change invoice numbers to Base64 strings only
- D) Disable HTTPS on checkout pages

**Q22.** A web profile editor allows users to supply an avatar URL fetched by a cloud backend (`198.51.100.40`). Security reviewers warn it could reach link-local cloud metadata. Which defense closes both network and platform exposure?
- A) Allowlist trusted outbound domains/IPs, block private/link-local ranges, disable redirects to internal hosts, and enforce IMDSv2
- B) Add a client-side regex warning popup only
- C) Turn off logging for outbound requests
- D) Set `SameSite=None` on cookies

**Q23.** A community forum renders raw user comments verbatim inside HTML pages, letting script tags run in visitors' browsers. What layered fix prevents execution and limits cookie theft?
- A) Context-aware output encoding, strict CSP, and `HttpOnly` session cookies
- B) Switching from PostgreSQL to MySQL
- C) Changing the domain registrar
- D) Extending cookie lifetime to one year

**Q24.** An engineering team wants automated checks during CI/CD builds *and* live staging verification against running endpoints. Which pairing covers both stages?
- A) SAST in CI/CD plus DAST against the live staging app (plus dependency SBOM scanning)
- B) Turning off compiler warnings
- C) Running only physical badge audits
- D) Checking WHOIS records nightly

**Q25.** A legacy PHP document viewer loads filenames passed directly through a query string parameter without validation (`203.0.113.55`). What defense safely resolves file inclusion risk?
- A) Use a strict server-side allowlist mapping opaque IDs to approved files, canonicalize paths, and disable remote URL inclusion
- B) Simply hide the link from the navigation bar
- C) Grant the web service account administrator privileges
- D) Enable directory listing

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How does **Stored XSS** differ from **Reflected XSS**?
- A) Stored XSS persists on the server and hits subsequent visitors automatically; Reflected XSS bounces off a single crafted request/response
- B) Reflected XSS alters BIOS firmware
- C) Stored XSS only exists on Wi-Fi routers
- D) Both require identical database persistence

**Q27.** How does **CSRF** differ from **SSRF**?
- A) CSRF tricks a **victim's browser** into sending authenticated requests; SSRF tricks the **backend server** into issuing unintended network requests
- B) SSRF attacks only employee phones
- C) CSRF attacks only DNS root servers
- D) Both execute strictly on client hardware without networks

**Q28.** How does **Local File Inclusion (LFI)** differ from **Remote File Inclusion (RFI)**?
- A) LFI includes files already present on the server; RFI pulls external resources from remote URLs
- B) RFI only reads local disk folders
- C) LFI runs strictly inside browsers
- D) Both require ICMP echo replies

**Q29.** How does **Pitchfork** differ from **Cluster Bomb** in Burp Suite Intruder?
- A) Pitchfork pairs lists row-by-row in lockstep; Cluster Bomb tests every possible cross-product combination
- B) Cluster Bomb uses only one payload marker
- C) Pitchfork cannot accept wordlists
- D) Both run identical iteration counts

**Q30.** How does **SAST** differ from **DAST**?
- A) SAST analyzes source code/binaries statically without running the app; DAST tests a live running application externally
- B) DAST reads source code offline only
- C) SAST requires production outage windows
- D) Both are hardware switch features

---

## Complete Answer Key and Detailed Explanations

- **Q1 — Conceptual Review:** IDOR represents missing server-side access enforcement on direct identifiers, placing it squarely under Broken Access Control.
- **Q2 — Conceptual Review:** API ecosystems categorize missing per-object authorization checks as BOLA, the API counterpart of classic IDOR.
- **Q3 — Conceptual Review:** Persistence distinguishes Stored XSS—untrusted content saved server-side affects every browser rendering that view later.
- **Q4 — Conceptual Review:** DOM-based XSS originates entirely in client-side script sinks consuming untrusted sources without requiring server-side reflection.
- **Q5 — Conceptual Review:** Encoding untrusted data for its exact output context neutralizes script interpretation, while CSP adds defense-in-depth containment.
- **Q6 — Conceptual Review:** Unpredictable per-session/request synchronizer tokens combined with `SameSite` cookies block silent cross-site form forgery.
- **Q7 — Conceptual Review:** SSRF pivots off server-side HTTP fetch logic to reach internal or link-local endpoints invisible from the public Internet.
- **Q8 — Conceptual Review:** IMDSv2 enforces session-oriented token acquisition via custom headers and hop limits, neutralizing simple forwarded GET requests.
- **Q9 — Conceptual Review:** Sniper iterates one payload set sequentially across individual positions, keeping all other markers untouched.
- **Q10 — Conceptual Review:** Cluster Bomb expands every combination across separate payload lists, producing multiplicative test coverage.
- **Q11 — Conceptual Review:** Battering Ram duplicates one single payload across all marked positions simultaneously within each request.
- **Q12 — Conceptual Review:** Frame-ancestors and `X-Frame-Options` prevent hostile third-party pages from embedding sensitive interfaces transparently.
- **Q13 — Conceptual Review:** Disabling MIME sniffing forces browsers to honor declared `Content-Type` headers rather than re-interpreting files as executable scripts.
- **Q14 — Conceptual Review:** Disabling external entity resolution and DTD processing removes XXE file-read and internal request risks at the parser level.
- **Q15 — Conceptual Review:** Deserializing untrusted structures lets attackers invoke unexpected object behaviors; avoid unsafe native serializers and validate strict schemas.
- **Q16 — Conceptual Review:** Static analysis inspects code paths before deployment, catching flaws early without executing the running application.
- **Q17 — Conceptual Review:** RASP operates inside the runtime environment to observe context and block malicious calls directly.
- **Q18 — Conceptual Review:** Isolating uploads outside executable paths, renaming files randomly, and enforcing type allowlists prevent execution of user-supplied files.
- **Q19 — Conceptual Review:** SBOM visibility maps third-party dependencies so teams quickly detect newly disclosed vulnerabilities across builds.
- **Q20 — Conceptual Review:** ABAC layers contextual attributes onto authorization decisions, enforcing finer least-privilege boundaries than static roles alone.
- **Q21 — Conceptual Review:** Authorization checks belong strictly on the server for every object lookup; obfuscated IDs never replace ownership verification.
- **Q22 — Conceptual Review:** Combining network allowlists, redirect restrictions, link-local blocks, and IMDSv2 eliminates both direct and pivot SSRF paths.
- **Q23 — Conceptual Review:** Defense in depth pairs output encoding to prevent script execution, CSP to limit sources, and `HttpOnly` to protect cookies.
- **Q24 — Conceptual Review:** Complementary SAST, DAST, and SBOM scans cover source code, live behavior, and supply-chain libraries across the SDLC.
- **Q25 — Conceptual Review:** Mapping opaque identifiers through a strict allowlist plus canonical path verification closes both local and remote inclusion bugs.
- **Q26 — Conceptual Review:** Server-side persistence separates Stored XSS (multi-victim) from Reflected XSS (per-request echo).
- **Q27 — Conceptual Review:** CSRF abuses the user's browser trust boundary; SSRF abuses the backend server's internal network trust boundary.
- **Q28 — Conceptual Review:** Inclusion target location separates local filesystem exposure (LFI) from external remote resource fetching (RFI).
- **Q29 — Conceptual Review:** Lockstep pairing defines Pitchfork; exhaustive Cartesian product testing defines Cluster Bomb.
- **Q30 — Conceptual Review:** Code-level offline inspection characterizes SAST, whereas black-box runtime interaction characterizes DAST.

---

<div align="center">

**[⬅️ Module 13 Exam](../Module%2013/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [➡️ Module 15 Exam](../Module%2015/PRACTICE_EXAM.md)**

</div>
