<div align="center">

# ⭐ CEH v13 — Module 14: Important & Commonly Tested Questions
### Hacking Web Applications • High-Yield Blueprint Concepts • Exam Traps • Quick Checklist

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 5 — Web Application Hacking (`18 / 125 questions` • `14.4%` • HIGH Priority)**, shared across Modules 13–15. Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **OWASP A01 / API BOLA** | Broken Access Control (IDOR) — missing server-side ownership checks |
| **OWASP A10 (SSRF)** | Server tricked into calling internal LAN or cloud metadata (`169.254.169.254`) |
| **XSS (3 Types)** | **Stored** (saved in DB) • **Reflected** (URL echo) • **DOM** (client-side JS sink) |
| **XSS Primary Fix** | **Context-aware output encoding** + **CSP** + `HttpOnly` |
| **CSRF Primary Fix** | Unpredictable **anti-CSRF token** + **`SameSite=Lax/Strict`** cookies |
| **SSRF Primary Fix** | **Outbound allowlist** + block private/link-local CIDRs + **AWS IMDSv2** |
| **LFI vs. RFI** | Local server files vs. remote external URLs |
| **Clickjacking Header** | `X-Frame-Options: DENY` / CSP `frame-ancestors 'none'` |
| **Burp Intruder (4 Modes)** | **Sniper** (1 slot/time) • **Battering Ram** (same in all) • **Pitchfork** (paired) • **Cluster Bomb** (all `N×M`) |
| **SAST / DAST / IAST / RASP** | Source static / Running black-box / Instrumented QA / Runtime self-defense |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **What distinguishes XSS, CSRF, and SSRF at a glance?**  
   **XSS** runs attacker JS in the *victim's browser*; **CSRF** makes the *victim's browser* submit an unwanted authenticated request; **SSRF** makes the *backend server* fetch an internal URL.
2. **Which Burp Intruder attack mode tests every username against every password?**  
   **Cluster Bomb** (Cartesian product `N × M`). Use **Pitchfork** for paired row-by-row credential lists.
3. **Why does AWS IMDSv2 stop most simple SSRF credential leaks?**  
   IMDSv2 requires a custom `PUT` session token header and hop limit that simple GET-based SSRF requests cannot forge.
4. **Why isn't changing `?id=101` to a random UUID enough for IDOR?**  
   Obfuscation helps slightly, yet **server-side ownership verification** on every request is the only complete authorization fix.
5. **What is the difference between Stored, Reflected, and DOM-based XSS?**  
   Stored saves malicious data server-side (hits all visitors); Reflected echoes per request; DOM executes solely inside client-side JS.
6. **Which header prevents browsers from executing a disguised image upload as JS?**  
   `X-Content-Type-Options: nosniff`.
7. **Where should user-uploaded files always be stored?**  
   Outside the executable web root (or on isolated object storage), renamed randomly, with strict extension/MIME allowlists.
8. **How do SAST and DAST complement each other?**  
   SAST finds coding flaws early inside source code; DAST verifies live behavior, routing, headers, and configs on running apps.
9. **What prevents XML External Entity (XXE) vulnerabilities?**  
   Disabling DTDs and external entity resolution in the XML parser configuration.
10. **Why is insecure deserialization dangerous?**  
    Deserializing untrusted objects can invoke unexpected code paths; use strict schema formats (JSON) instead of unsafe native serializers.
11. **What is BOLA in the OWASP API Security Top 10?**  
    Broken Object Level Authorization — the API equivalent of IDOR.
12. **Which OWASP A06 tool helps track vulnerable third-party libraries?**  
    An automated **SBOM** (Software Bill of Materials) and dependency scanner.

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Confusing CSRF with XSS | CSRF abuses automatic cookies; XSS runs JS in browser |
| Using `Pitchfork` when all combinations are needed | **Cluster Bomb** = all combinations; Pitchfork = paired |
| Relying on client-side JS validation | Validation & authorization **must occur server-side** |
| Thinking Base64 IDs fix IDOR | Enforce **server-side ownership checks** |
| Forgetting IMDSv2 for cloud SSRF | Always pair outbound allowlist + **IMDSv2** |

---

## 4. Must-Memorize Quick Checklist

- [ ] **OWASP Top 10 (A01–A10)** & **API BOLA**
- [ ] **6 headers:** `CSP` • `HSTS` • `X-Frame-Options` • `X-Content-Type-Options: nosniff` • `Referrer-Policy` • `Permissions-Policy`
- [ ] **Burp Intruder:** Sniper • Battering Ram • Pitchfork • **Cluster Bomb**
- [ ] **Testing trio:** SAST (code) • DAST (live) • IAST (instrumented) • RASP (runtime shield)

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
