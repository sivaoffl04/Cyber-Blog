<div align="center">

# ⭐ CEH v13 — Module 11: Important & Commonly Tested Questions
### Session Hijacking • High-Yield Blueprint Concepts • Exam Traps • Quick Checklist

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 4 — Network and Perimeter Hacking (`30 / 125 questions` • `24.0%` • HIGH #1 Priority)**, shared across Modules 08–12. Items below summarize **commonly tested curriculum concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **Session Hijacking** | Taking over an **already authenticated active session** without knowing the password or MFA code |
| **3-Phase Flow** | **Tracking** (observe token/sequence) → **Desynchronization** (quiet peer) → **Injection/Replay** |
| **Session Fixation** | Attacker supplies a pre-login session ID; fixed by **regenerating the ID on login** |
| **Session Sidejacking** | Capturing session cookies sent in plaintext *after* an HTTPS login page |
| **MitB** (Man-in-the-Browser) | Trojan/extension tampering inside the browser *after* TLS decryption |
| **`HttpOnly`** | Blocks JavaScript `document.cookie` access (mitigates XSS cookie theft) |
| **`Secure`** | Restricts cookie transmission strictly to HTTPS |
| **`SameSite=Strict/Lax`** | Curbs automatic cross-site cookie attachment (mitigates CSRF) |
| **`__Host-` Prefix** | Requires `Secure`, `Path=/`, and no `Domain` attribute |
| **HSTS** | Header preventing SSL stripping HTTP downgrades |
| **JWT** (JSON Web Token) | Payload is Base64URL-**encoded** (readable), *not* encrypted; always reject `alg: none` |
| **DPoP (RFC 9449) & CAE** | Cryptographic token binding + near-real-time session revocation |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **What is the core difference between spoofing and session hijacking?**  
   Spoofing pretends to be someone from the beginning; session hijacking steals control of an **already authenticated** session.
2. **Which 3 cookie flags form the baseline web session defense?**  
   `HttpOnly` (blocks JS access), `Secure` (HTTPS only), and `SameSite=Lax/Strict` (blocks cross-site abuse).
3. **How do developers prevent Session Fixation reliably?**  
   Invalidate any pre-login session ID and generate a **fresh CSPRNG token** immediately upon login and privilege changes.
4. **Why doesn't HTTPS on the login page alone stop Session Sidejacking?**  
   If subsequent pages revert to HTTP, session cookies travel in cleartext and can be replayed; enforce full-site HTTPS plus **HSTS**.
5. **What is an ACK Storm in TCP hijacking?**  
   Endless acknowledgment packets exchanged when two sides disagree on the current TCP sequence number after active injection.
6. **Why does Man-in-the-Browser defeat standard TLS?**  
   Malware executes *inside* the browser after TLS already decrypted the page, so network encryption alone cannot see tampering.
7. **Why should session IDs never appear in URLs?**  
   URLs leak into browser history, proxy/server logs, screenshots, and outgoing `Referer` headers.
8. **Is a JWT payload secret because it looks scrambled?**  
   No—standard JWT payloads are Base64URL-encoded for readability. Never place passwords or secrets inside them.
9. **What is the difference between CSRF and Session Hijacking?**  
   CSRF tricks the victim's browser into sending an authorized request automatically (attacker never reads the cookie); hijacking captures or drives the session token itself.
10. **What stops stolen infostealer bearer cookies from working on another PC?**  
    Sender-constrained tokens such as **DPoP (RFC 9449)**, device binding, and **Continuous Access Evaluation (CAE)**.
11. **What immediate incident-response action stops stolen SaaS session replay?**  
    Revoking active **server-side sessions and refresh tokens** immediately—password changes alone may leave existing tokens alive.
12. **Why require step-up re-authentication for sensitive actions?**  
    It forces fresh identity proof even if an attacker obtained a valid low-assurance session cookie.

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Thinking `Secure` blocks JavaScript XSS access | **`HttpOnly`** blocks JS; **`Secure`** enforces HTTPS-only transit |
| Treating Base64/JWT payloads as encrypted | Encoding provides **zero confidentiality** |
| Fixing Session Fixation by adding HTTPS only | Primary fix is **regenerating a fresh Session ID upon login** |
| Assuming clearing browser cache stops stolen cookie replay | Must **revoke tokens server-side** |
| Confusing MitM with MitB | MitM = network path; MitB = inside endpoint browser |

---

## 4. Must-Memorize Quick Checklist

- [ ] **Cookie trio:** `HttpOnly` • `Secure` • `SameSite=Lax/Strict` (`__Host-` prefix)
- [ ] **Fixes:** Fixation → **Rotate ID on login** • Stripping → **HSTS + TLS 1.3** • Replay → **DPoP + CAE + Server Revocation**
- [ ] **TCP Hijacking:** `32-bit SEQ/ACK` • Blind = no reply visibility • `RST` = abrupt reset • ACK Storm = desync loop
- [ ] **JWT hygiene:** Reject `alg: none` • Strong signing secret • Validate `exp` • No secrets in payload

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
