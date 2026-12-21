<div align="center">

# ⭐ CEH v13 — Module 13: Important & Commonly Tested Questions
### Hacking Web Servers • High-Yield Blueprint Concepts • Exam Traps • Quick Checklist

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 5 — Web Application Hacking (`18 / 125 questions` • `14.4%` • HIGH Priority)**, shared across Modules 13–15. Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **Web Server vs. Web App** | Daemon/OS config (Apache/Nginx/IIS) vs. custom app code logic (XSS/IDOR/SQLi) |
| **HTTP `401` vs. `403`** | **`401`** = unauthenticated (login missing/bad) • **`403`** = authenticated, **denied** |
| **HTTP `429`** | Too Many Requests (rate limit active) |
| **Directory Listing** | Exposes folder indexes and `.bak`/`.old` files when `autoindex` stays on |
| **Exposed `.git/`** | Reveals source history, repo structure, and potentially secrets |
| **WebDAV** | HTTP extension adding `PUT`/`DELETE` file methods—disable if unused |
| **Request Smuggling** | Front-end proxy & origin disagree on **`Content-Length` (CL)** vs. **`Transfer-Encoding` (TE)** |
| **Cache Poisoning** | Corrupting shared proxy caches via unkeyed HTTP inputs |
| **Least-Privilege Worker** | Non-root service account + read-only mounts + minimal container caps |
| **CIS Benchmarks** | Standard hardening baselines for Apache, Nginx, and IIS |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **What separates a web server flaw from a web app flaw?**  
   Server flaws live in hosting software/configuration (defaults, open WebDAV, outdated Apache/IIS); app flaws live in custom developer code.
2. **What causes HTTP Request Smuggling (`CL.TE` / `TE.CL`)?**  
   Mismatched request-boundary parsing when one HTTP tier trusts `Content-Length` and another trusts `Transfer-Encoding: chunked`.
3. **What is the best fix for Request Smuggling?**  
   Standardize end-to-end **HTTP/2** framing and reject ambiguous duplicate length headers.
4. **Why are `.bak` or `.old` files dangerous inside a web root?**  
   Unprocessed backup extensions can be downloaded as plain text containing credentials or source code.
5. **What is the exact difference between HTTP `401` and `403`?**  
   `401` means credentials are missing or invalid; `403` means identity is verified but permission is denied.
6. **Why strip `Server` and `X-Powered-By` headers?**  
   They reveal software versions cheaply for automated fingerprinting—though patching remains mandatory.
7. **Why disable `TRACE` and unnecessary WebDAV methods?**  
   Unused HTTP methods expand tampering and diagnostic reflection exposure.
8. **How does a reverse proxy harden origin web servers?**  
   Terminates TLS centrally, hides origin IPs, enforces rate limits, normalizes framing, and absorbs floods.
9. **What is the difference between a forward proxy and a reverse proxy?**  
   Forward proxies represent *clients* outbound; reverse proxies sit in front of *backend servers*.
10. **Why place web servers inside a DMZ and run them non-root?**  
    Dual isolation limits blast radius and blocks direct pivoting toward internal databases/LANs.
11. **Why suppress verbose `500` error stack traces externally?**  
    Stack traces reveal filesystem layouts and versions; send full details privately to the SIEM instead.
12. **What role do CIS Benchmarks play in web server security?**  
    They provide repeatable, auditable hardening baselines across Apache, Nginx, and IIS deployments.

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Thinking hiding `Server:` replaces patching | Header stripping reduces noise; **patching fixes flaws** |
| Swapping HTTP `401` and `403` | `401` = not logged in; `403` = forbidden despite login |
| Treating `robots.txt` as access control | `robots.txt` only hints crawlers (and leaks hidden paths!) |
| Confusing forward vs. reverse proxies | Forward protects clients; **reverse protects servers** |
| Ignoring `.git/` or `.bak` files in web root | Keep backups & repo metadata **outside** the document root |

---

## 4. Must-Memorize Quick Checklist

- [ ] **Status codes:** `200`, `301/302`, `400`, **`401`**, **`403`**, `404`, **`429`**, `500/502/503`
- [ ] **Hardening trio:** Disable autoindex & WebDAV • Least-privilege worker • TLS 1.3 + reverse proxy + CIS baseline
- [ ] **Framing:** `CL.TE` vs. `TE.CL` → End-to-end **HTTP/2**

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
