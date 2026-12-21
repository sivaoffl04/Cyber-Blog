<div align="center">

![CEH v13 Module 11 Banner](../images/banners/module_11_banner.jpg)

# 🛡️ CEH v13 — Module 11: Session Hijacking
### Phase 2 (Network & Host Hacking) • Blueprint Domain 4 (24% | ~30 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-11%20of%2020-10b981?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-2%20%7C%20Network%20%26%20Host-f59e0b?style=for-the-badge)](../README.md#four-operational-phases-deep-dive)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%204-06b6d4?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md#2-official-exam-blueprint-v50-domain-weightage)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

<p align="center">
  <b>Session hijacking is about taking over an already authenticated conversation instead of cracking a password from scratch. This guide explains application-layer token theft, network-layer TCP/UDP hijacking, TLS downgrade concepts, cookie and JWT security, and the engineering controls that stop account takeover cold.</b>
</p>

[CEH Hub](../README.md) • [Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [Official PDF](./CEHv13%20-%20Module%2011%20-%20Session%20Hijacking.pdf) • [Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 11 Is Really About**
> Picture a concert venue with a VIP lounge:
> - **Spoofing** happens **before** you get inside — wearing a fake ID to trick the bouncer at the door.
> - **Session Hijacking** happens **after** someone else proves who they are — waiting until Alice gets her stamped VIP wristband (her session cookie, bearer token, or active TCP connection), then stealing or copying that wristband so the staff treats *you* like Alice with no password needed.
> - **How you stop it:** Lock cookies with `HttpOnly`, `Secure`, and `SameSite`, rotate the session ID immediately on login, encrypt everything with TLS 1.3 + HSTS, keep tokens short-lived, and detect sudden shifts in device or network context.

---

## Exam Blueprint Snapshot

| Attribute | CEH v13 Specification |
| :--- | :--- |
| **Blueprint Domain** | **Domain 4 — Network & Perimeter Hacking** |
| **Domain Weight & Volume** | **24% \| ~30 Qs** (out of 125 scored MCQs on `312-50`) |
| **Track Position** | Phase 2 (Network & Host Hacking) — Module 11 of 20 |
| **Core Exam Skills** | Distinguishing spoofing vs. hijacking, classifying active vs. passive hijacking, mapping the 3-phase flow, diagnosing web attacks (fixation, XSS, MitB, CSRF, sidejacking, infostealer token theft), explaining TCP sequence prediction and ACK storms, auditing cookie flags and JWT headers, and choosing the primary countermeasure |
| **CEH Practical Overlap** | Inspecting HTTP headers (`Set-Cookie`, `Authorization`), decoding JWT claims, analyzing packet captures for TCP RST/ACK anomalies, and spotting unencrypted session cookies in lab traffic |

---

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Session Hijacking Fundamentals](#1-session-hijacking-fundamentals)
  - [Hijacking vs. Spoofing](#hijacking-vs-spoofing)
  - [Active vs. Passive Hijacking](#active-vs-passive-hijacking)
  - [The 3-Phase Hijacking Flow](#the-3-phase-hijacking-flow)
- [2. Application-Level Session Hijacking](#2-application-level-session-hijacking)
  - [Classic Web Session Vectors](#classic-web-session-vectors)
  - [Session Fixation Flow](#session-fixation-flow)
  - [CSRF Comparison](#csrf-comparison)
  - [Modern Token Theft: Infostealers, Bearer Tokens, DPoP, and CAE](#modern-token-theft-infostealers-bearer-tokens-dpop-and-cae)
- [3. Network-Level Session Hijacking](#3-network-level-session-hijacking)
  - [TCP Sequence Mechanics and the ACK Storm](#tcp-sequence-mechanics-and-the-ack-storm)
  - [Core Network-Level Hijacking Techniques](#core-network-level-hijacking-techniques)
- [4. TLS Attacks Overview](#4-tls-attacks-overview)
- [5. Cookie and JWT Security Essentials](#5-cookie-and-jwt-security-essentials)
  - [HTTP Cookie Security Flags](#http-cookie-security-flags)
  - [JWT Security Basics](#jwt-security-basics)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

---

![CEH v13 Module 11 Quick-Revision Card](../images/cards/module_11_card.png)

---

## 1. Session Hijacking Fundamentals

HTTP and IP are naturally forgetful (stateless) or trust-light. To avoid asking users for a password on every click, servers track an active conversation with either a **web session token** (cookie, bearer token, JWT) at Layer 7 or **TCP sequence/acknowledgment state** at Layer 4. Session hijacking exploits that live state to impersonate a legitimate, authenticated peer.

### Hijacking vs. Spoofing

Exam questions frequently swap these two terms. Remember **when** the attack happens relative to authentication:

| Dimension | Spoofing | Session Hijacking |
| :--- | :--- | :--- |
| **Timing** | **Before** authentication or session setup | **After** a legitimate user authenticates |
| **What Is Abused** | A forged identity (IP, MAC, email, DNS record) | An already established, valid session or connection |
| **Victim Involvement** | Victim does not need to be logged in | Victim is actively logged in and trusted by the server |
| **Goal** | Pretend to be someone else to start a session or send unauthenticated traffic | Take over the victim's existing authorized session |
| **Classic Example** | Sending packets with a forged source IP address | Reusing a stolen session cookie or injecting into an open TCP stream |

### Active vs. Passive Hijacking

| Type | Attacker Role | Impact on Victim Session | Typical Visibility |
| :--- | :--- | :--- | :--- |
| **Passive Hijacking** | Observes and monitors traffic without injecting packets | Victim's session continues uninterrupted | Very hard to notice on the wire; captures credentials, cookies, or session data |
| **Active Hijacking** | Steps into the stream, desynchronizes or drops the victim, and sends new commands | Victim often sees freezes, disconnects, or unexpected actions | Noisier; can trigger TCP resets, ACK storms, or duplicate-session alerts |

> [!NOTE]
> Even **passive** interception becomes an **active** takeover later if the attacker copies a captured cookie or bearer token and replays it from another browser.

### The 3-Phase Hijacking Flow

At the conceptual level — especially for network-level hijacking, and mirrored in web sessions — CEH breaks session hijacking into three phases:

```mermaid
flowchart LR
    P1["Phase 1: Tracking (Monitor active session and predict tokens or SEQ/ACK)"] --> P2["Phase 2: Desynchronization (Drop, stall, or break victim-to-server state)"]
    P2 --> P3["Phase 3: Injection (Replay stolen token or send forged stream commands)"]

    style P1 fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style P2 fill:#1e1b4b,stroke:#f59e0b,stroke-width:2px,color:#fff
    style P3 fill:#7f1d1d,stroke:#ef4444,stroke-width:2px,color:#fff
```

1. **Tracking:** The attacker discovers an active session and collects the value that proves identity — a cookie, bearer token, URL session parameter, or TCP Initial Sequence Number (ISN).
2. **Desynchronization:** In network-level hijacking, the attacker disrupts the victim's side of the connection (for example, via a reset packet, DoS, or sequence drift) so the server listens to the attacker instead of colliding with the victim.
3. **Injection:** The attacker sends unauthorized requests or stream data bearing the valid session identity.

---

## 2. Application-Level Session Hijacking

Application-level hijacking targets Layer-7 session state (`PHPSESSID`, `JSESSIONID`, `connect.sid`, OAuth bearer tokens, or JWTs). Because modern web apps rely on HTTPS, attackers increasingly shift from passive wire sniffing to **browser-side** and **endpoint-side** theft.

### Classic Web Session Vectors

| Technique | How It Works (Conceptual) | What Enables It | Primary Defense |
| :--- | :--- | :--- | :--- |
| **Session Sniffing** | Capturing session tokens in transit across cleartext HTTP or insecure Wi-Fi | Missing TLS encryption or missing `Secure` flag | TLS 1.3 everywhere, HSTS, `Secure` cookie flag |
| **Predictable Token Analysis** | Collecting several issued session IDs to spot timestamps, counters, or low-entropy patterns and guess another user's token | Weak PRNG, sequential IDs, or short token length | CSPRNG with at least 128 bits of entropy |
| **Session Token Theft via XSS** | Injecting unauthorized client-side script into a vulnerable page so it reads accessible browser storage (non-`HttpOnly` cookies or `localStorage` tokens) | Unsanitized input / missing output encoding | Output encoding, CSP, `HttpOnly` cookie flag |
| **Man-in-the-Browser (MitB)** | Malware, a malicious browser extension, or a hooked browser process alters requests *inside* the browser after TLS decryption and before display | Compromised endpoint or untrusted extension | EDR, browser extension allowlisting, out-of-band transaction signing |
| **Session Fixation** | Attacker supplies a pre-chosen session ID before login; after the victim authenticates, the server keeps using that same ID | Server fails to regenerate session ID at authentication | Regenerate session ID on every login and privilege change |
| **Session Replay** | Re-submitting an intercepted, still-valid token or signed request later | No expiration, no nonce/timestamp, or missing revocation | Short TTLs, TLS, logout/revocation invalidation, replay checks |
| **Session Sidejacking** | Capturing cleartext cookies on a shared local network (commonly open Wi-Fi) and importing them into the attacker's browser | Mixed HTTP/HTTPS pages or unencrypted subresources | Full-site HTTPS, HSTS with `includeSubDomains` and preload |
| **Referer / URL Token Leakage** | Session IDs placed in URL query strings leak via browser history, server access logs, bookmarks, proxy logs, and outbound `Referer` headers | Passing tokens in URLs instead of cookies/headers | Never put tokens in URLs; set `Referrer-Policy: strict-origin-when-cross-origin` |

```mermaid
flowchart TD
    Start["Victim Uses Authenticated Web App"] --> Path{"Where Is the Weakness?"}
    Path -->|"Cleartext or mixed HTTP"| Sniff["Session Sniffing / Sidejacking"]
    Path -->|"Weak token generator"| Predict["Predictable Token Analysis"]
    Path -->|"Unsafe DOM / reflected input"| XSS["XSS Token Theft (reads cookie or storage)"]
    Path -->|"Trojan or rogue extension"| MitB["Man-in-the-Browser (edits transaction post-TLS)"]
    Path -->|"Static pre-login session ID"| Fix["Session Fixation (same ID kept post-login)"]
    Path -->|"Token placed in URL query"| Leak["Referer / Proxy / Log Leakage"]
    Path -->|"Endpoint infostealer malware"| Steal["Infostealer Cookie / Token Theft"]

    Sniff --> Takeover["Unauthorized Account Access"]
    Predict --> Takeover
    XSS --> Takeover
    MitB --> Takeover
    Fix --> Takeover
    Leak --> Takeover
    Steal --> Takeover

    style Start fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style Path fill:#1e293b,stroke:#06b6d4,color:#fff
    style Takeover fill:#7f1d1d,stroke:#ef4444,stroke-width:2px,color:#fff
```

### Session Fixation Flow

Notice the key difference from cookie theft: in **Session Fixation**, the attacker does not steal a token *after* login — the attacker **plants** an unauthenticated token *before* login, then waits for the victim to authenticate it.

```mermaid
sequenceDiagram
    participant A as Attacker
    participant S as Web Server
    participant V as Victim Browser

    A->>S: 1. Visits login page, receives unauthenticated ID "SID-A"
    A->>V: 2. Sends link or trap carrying "SID-A"
    V->>S: 3. Submits valid username and password with "SID-A"
    Note over S: Vulnerability: server does NOT rotate session ID!
    S-->>V: 4. Promotes "SID-A" to authenticated Victim session
    A->>S: 5. Sends request using "SID-A"
    S-->>A: 6. Grants full access as Victim
```

**Why password strength cannot stop it:** The victim logs in cleanly with their real password (and even MFA!). Only **regenerating a brand-new session ID immediately after authentication** — and rejecting attacker-supplied session IDs from URLs — breaks the chain.

> [!NOTE]
> **Real-world MitB intuition:** Because a Man-in-the-Browser Trojan sits *inside* the browser memory space, HTTPS protects the wire *outside* the browser but cannot see inside it. If a user approves a **\$10** transfer, the MitB component can silently rewrite the destination and change the amount to **\$10,000** while still rendering a fake **\$10** receipt on screen.

### CSRF Comparison

Learners often mix up **XSS Session Theft**, **Session Hijacking**, and **CSRF (Cross-Site Request Forgery)**. Here is the clean side-by-side distinction:

| Feature | Session Hijacking (Theft) | Cross-Site Request Forgery (CSRF) |
| :--- | :--- | :--- |
| **Does Attacker Learn the Token?** | **Yes** — attacker obtains and reuses the token | **No** — attacker never sees the cookie value |
| **Who Sends the Malicious Request?** | Attacker's own browser or HTTP client | Victim's own logged-in browser automatically attaching cookies |
| **Core Root Cause** | Exposed, predictable, or unrotated token | Browser auto-sends cookies on cross-origin requests without intent verification |
| **Can Attacker Read Responses?** | **Yes** — full interactive access | Usually **No** (Same-Origin Policy blocks cross-origin reads) |
| **Primary Defense** | `HttpOnly`, `Secure`, TLS, rotation, short expiry | `SameSite=Strict` or `Lax`, anti-CSRF synchronizer tokens, custom headers |

### Modern Token Theft: Infostealers, Bearer Tokens, DPoP, and CAE

On modern cloud apps and SaaS platforms, session hijacking frequently bypasses both passwords **and** MFA without touching the network at all:

- **Infostealer Cookie Theft:** Malware running on a victim's PC reads the browser's local cookie database and credential store, packaging active session cookies, browser fingerprints, and extensions for replay on another device (see the real-world [Genesis Market Case Study](../../Case%20Study/Genesis%20Market/README.md)).
- **Bearer Tokens ("Whoever Holds It, Uses It"):** Standard OAuth 2.0 access tokens and cookies behave like cash — if stolen, any client presenting the token is trusted until expiry.
- **DPoP (Demonstrating Proof-of-Possession, RFC 9449):** Sender-constrains an OAuth token by cryptographically binding it to a client-held private key (similar in goal to mTLS token binding). Even if an attacker steals the token string from a log or wire, they cannot replay it without the matching private key.
- **CAE (Continuous Access Evaluation):** Replaces passive "wait until token expires" trust with near-real-time event signaling between the identity provider and resource apps. When risk events occur (password reset, account disable, impossible travel, or flagged IP change), sessions are revoked almost immediately instead of surviving for the rest of the token's lifetime.

---

## 3. Network-Level Session Hijacking

Network-level hijacking targets Layer 3/4 transport conversations — historically cleartext protocols such as Telnet, FTP, or rlogin, and conceptually any unprotected TCP or UDP stream.

### TCP Sequence Mechanics and the ACK Storm

TCP tracks reliability with two 32-bit counters in every header:
- **Sequence Number (`SEQ`):** Byte offset of the first byte in the current segment.
- **Acknowledgment Number (`ACK`):** Next byte sequence number the sender expects to receive.

$$\text{Expected ACK} = \text{Received SEQ} + \text{Payload Length}$$

When an attacker injects a forged packet into a live TCP stream **without** sitting inline to silence the real client, the two legitimate endpoints fall out of sync:

```mermaid
sequenceDiagram
    participant C as Victim Client
    participant A as Attacker (Off-Path)
    participant S as Target Server

    Note over C,S: Normal sync: Server expects SEQ 1000
    A->>S: 1. Forged segment with SEQ 1000 (10 bytes payload)
    Note over S: Server accepts it and now expects SEQ 1010
    C->>S: 2. Real segment arrives with stale SEQ 1000
    S-->>C: 3. Unexpected ACK demanding 1010 (mismatch!)
    C-->>S: 4. Client replies with ACK showing 1000
    Note over C,S: ACK Storm: rapid ping-pong loop of mismatched ACKs
```

That rapid back-and-forth mismatch loop is called an **ACK Storm**. It stalls the session, consumes bandwidth, and leaves an unmistakable spike in network telemetry — which is why attackers try to desynchronize or terminate the victim cleanly instead.

### Core Network-Level Hijacking Techniques

| Technique | OSI Layer | Conceptual Mechanism | Key Exam Takeaway |
| :--- | :---: | :--- | :--- |
| **TCP/IP Sequence Number Prediction** | L4 | Analyzing how a host chooses Initial Sequence Numbers (ISNs); weak, predictable increments let an attacker compute the next valid `SEQ`/`ACK` pair | Modern OS kernels use cryptographic/randomized ISNs per RFC 6528 to defeat prediction |
| **Blind Hijacking** | L4 | Off-path attacker injects guessed/predicted packets into a stream **without** being able to see the server's replies | Attacker operates "blind" — fires commands assuming they succeed, relying on predictable ISNs |
| **RST Hijacking** | L4 | Sending a spoofed TCP `RST` packet with a valid sequence number to abruptly tear down a victim's connection | Disrupts availability or forces the victim to reconnect through an attacker-controlled path |
| **Source Routing** | L3 | Abusing IPv4 Loose Source Routing (LSR) or Strict Source Routing (SSR) options to steer packets through an attacker-controlled hop | Defeated by blocking IP source-routed packets on routers and firewalls |
| **UDP Hijacking** | L4 | UDP has no handshake or `SEQ`/`ACK` numbers; an attacker races to send a spoofed reply *before* the real peer answers | Defeated by cryptographic transport authentication (DTLS, IPsec, DNSSEC where applicable) |
| **ARP / ICMP Redirect MitM** | L2 / L3 | Poisoning ARP caches on a LAN (Module 08) or abusing ICMP Redirect messages so traffic routes through the attacker's host before reaching the gateway | Enables interception and clean inline hijacking; mitigated by DAI, static ARP, and ignoring ICMP Redirects |

> [!IMPORTANT]
> Modern transport stacks largely eliminate classic TCP hijacking by pairing **randomized ISNs** with **end-to-end encryption and integrity** (TLS 1.3, SSHv2, IPsec AH/ESP). Any forged packet fails HMAC/AEAD integrity checks and is discarded silently.

---

## 4. TLS Attacks Overview

When TLS is deployed inconsistently or on legacy cipher suites, attackers may try to downgrade or extract clues from the encrypted channel:

| Attack / Family | Concept | Impact on Sessions | Primary Mitigation |
| :--- | :--- | :--- | :--- |
| **SSL Stripping** | An active MitM intercepts the victim's first plain HTTP request and keeps the victim on HTTP while talking HTTPS to the server | Exposes session cookies and login forms in cleartext to the MitM | **HSTS** (`Strict-Transport-Security`) with `preload`, plus `Secure` cookie flag |
| **TLS Downgrade (e.g., POODLE, FREAK, Logjam)** | Tricking client and server into negotiating an older, weaker protocol version (SSLv3, TLS 1.0/1.1) or weak export cipher during the handshake | Weakens confidentiality/integrity of session traffic | Disable SSLv3/TLS 1.0/1.1 and weak ciphers; enforce **TLS 1.3** (which includes built-in downgrade protection sentinels) |
| **CRIME (Conceptual)** | Exploits **TLS-level compression** by measuring ciphertext length changes when known attacker-controlled text sits beside a secret cookie | Side-channel recovery of session tokens byte by byte over repeated requests | Disable TLS-level compression (removed in TLS 1.3) |
| **BREACH (Conceptual)** | Targets **HTTP-level compression** (gzip/brotli) when secrets (like CSRF tokens) are reflected alongside attacker-controlled input inside the same compressed HTTPS response | Allows length-oracle inference without breaking AES/RSA directly | Avoid reflecting secrets with user input; apply per-request random masking/padding to CSRF tokens; strict rate limits and `SameSite` |

Notice the crisp exam distinction: **CRIME = TLS compression**; **BREACH = HTTP compression**.

---

## 5. Cookie and JWT Security Essentials

### HTTP Cookie Security Flags

A hardened server response header should look like this:

```http
Set-Cookie: __Host-session_id=<128-bit-csprng-token>; Secure; HttpOnly; SameSite=Strict; Path=/; Max-Age=1800
```

| Attribute | Security Function | What It Stops | What It Does **Not** Stop |
| :--- | :--- | :--- | :--- |
| **`HttpOnly`** | Blocks client-side JavaScript (`document.cookie`) from reading the cookie | XSS-based cookie theft | CSRF attacks, MitB, or infostealers reading browser disk/memory |
| **`Secure`** | Browser sends the cookie **only over HTTPS** | Cleartext HTTP sniffing and sidejacking | XSS reading the cookie (unless `HttpOnly` is also set) |
| **`SameSite=Strict`** | Cookie is **never** sent on cross-site requests (even top-level link clicks) | Most CSRF attacks | Same-site XSS, subdomain attacks, or token theft on the endpoint |
| **`SameSite=Lax`** | Sent on safe top-level GET navigations (clicking a link), blocked on cross-site POST/subrequests | Cross-site state-changing POST CSRF while keeping UX smooth | GET requests that wrongly modify server state |
| **`SameSite=None`** | Sent on all cross-site requests (requires `Secure` in modern browsers) | Enables intentional third-party embeds/SSO | Offers **no** CSRF protection on its own — must pair with CSRF tokens |
| **`Domain`** | Controls which hosts receive the cookie; **omitting it** restricts the cookie to the exact issuing host (host-only) | Prevents broad subdomain leakage | Cannot block compromises on the issuing origin itself |
| **`Path`** | Limits the URL path prefix to which the cookie is sent (e.g., `/`, `/api`) | Reduces unnecessary exposure on unrelated paths | **Not** a strong security boundary across same-origin pages (shared DOM via XSS) |
| **`Max-Age` / `Expires`** | Bounds client-side cookie lifetime in seconds (or timestamp); omitting creates a browser-session cookie | Reduces window of opportunity for stale cookies | Does **not** replace server-side session expiration/revocation |

> [!TIP]
> **Bonus Prefix Check:** The `__Host-` prefix forces browsers to enforce three rules simultaneously: `Secure` must be set, `Path=/` must be set, and `Domain` must be omitted (host-only).

### JWT Security Basics

A **JSON Web Token (JWT)** has three Base64URL-encoded parts separated by dots: `header.payload.signature`. Remember: **Base64URL is encoding, NOT encryption** — anyone who holds a JWT can decode and read the payload claims unless JWE encryption is used.

```json
// Example decoded header and payload (illustrative only — never hardcode secrets)
{ "alg": "RS256", "typ": "JWT", "kid": "prod-key-2026-01" }
{ "sub": "user_4821", "iss": "https://auth.example.org", "aud": "api.example.org", "iat": 1766300000, "exp": 1766300900 }
```

| JWT Pitfall | Why It Is Dangerous | Secure Engineering Fix |
| :--- | :--- | :--- |
| **`alg: none` Bypass** | Misconfigured verification libraries accept unsigned tokens when the header declares `"alg": "none"` | Strictly allowlist expected signing algorithms server-side (reject `none` and mismatches) |
| **Algorithm Confusion (`RS256` → `HS256`)** | Server trusts the header's `alg` and verifies an HMAC signature using its *public* RSA key as a shared secret | Pin algorithm per key type; never let untrusted token headers pick the verification algorithm |
| **Weak HMAC Secret** | Short or dictionary-based symmetric secrets can be brute-forced offline to forge arbitrary tokens | Use high-entropy random secrets (256+ bits) or prefer asymmetric signing (`RS256`/`ES256`/`EdDSA`) with rotation |
| **Missing or Excessively Long `exp`** | Stolen tokens remain valid indefinitely because servers lack built-in stateless revocation | Require short `exp` (e.g., 5–15 min access tokens), validate `iss`/`aud`/`nbf`, and pair with rotating refresh tokens + server revocation list |
| **Sensitive Data in Payload** | Passwords, PII, or internal secrets inside claims are readable by anyone inspecting the token | Store only minimal opaque identifiers and scoped permissions |

---

## CEH v13 AI Perspective

AI changes both sides of session hijacking in CEH v13:

- **Offensive Pressure (AI-Assisted Abuse):** Adversaries use LLMs to craft highly convincing phishing lures and adversary-in-the-middle (AiTM) login pages targeting session cookies, automate JavaScript/extension review for weak token handling, and rapidly correlate leaked session artifacts with stolen browser fingerprints at scale.
- **Defensive Advantage (AI/ML Session Protection):** Identity providers and SIEM/UEBA platforms score active sessions continuously using ML behavioral baselines — flagging sudden changes in typing cadence, API call order, geolocation velocity, device TLS fingerprint (JA3/JA4), or ASN mid-session.
- **Key Guardrail:** AI risk scoring supplements — never replaces — deterministic cryptographic controls (`HttpOnly`, `Secure`, DPoP, short TTLs, and server-side revocation).

---

## Defense, Hardening & Detection Engineering

Use this checklist to harden both web applications and transport layers against session hijacking:

| Control | Layer | Specific Action | What It Neutralizes |
| :--- | :---: | :--- | :--- |
| **CSPRNG Session Tokens** | L7 | Generate opaque IDs with OS cryptographic RNGs (at least 128 bits of entropy) | Predictable token analysis |
| **Token Rotation on Login & Privilege Change** | L7 | Destroy the old session ID and issue a new one on login, MFA step-up, and role elevation | Session fixation |
| **TLS 1.3 + HSTS** | L4–L7 | Enforce HTTPS globally, disable SSLv3/TLS 1.0/1.1, set `Strict-Transport-Security: max-age=63072000; includeSubDomains; preload` | Sniffing, sidejacking, SSL stripping, downgrade attacks |
| **Idle & Absolute Timeouts** | L7 | Example policy: 15–30 min idle timeout, 8–12 hr absolute lifetime (shorter for admins) | Replay of forgotten or stolen tokens |
| **Content Security Policy (CSP)** | L7 | Strict `script-src` with nonces/hashes alongside contextual output encoding | XSS token theft and unauthorized script injection |
| **Step-Up Re-Authentication** | L7 | Require fresh password/MFA/WebAuthn verification for email changes, payouts, or API key creation | Post-hijack high-impact actions |
| **Session Revocation APIs & Logout** | L7 | Invalidate server-side session records and refresh tokens on logout, password reset, and incident response | Stale tokens living past account reset |
| **Sender-Constrained Tokens & CAE** | L7 | Adopt DPoP/mTLS binding and Continuous Access Evaluation on sensitive SaaS/API platforms | Replayed bearer tokens and infostealer cookie reuse |
| **Network Protection (IPsec / SSHv2 / DAI)** | L2–L4 | Authenticate and encrypt internal links; enable Dynamic ARP Inspection; drop IP source-routed packets and ICMP Redirects | TCP hijacking, RST injection, UDP races, ARP/ICMP MitM |

### Practical Detection Signals for SOC Teams

- **Same session ID used from two distinct IP/ASN/device fingerprints** within seconds ("impossible travel" or dual-use cookie replay).
- **Sudden change in User-Agent, Accept-Language, or TLS fingerprint (JA4)** mid-session right before sensitive API calls.
- **Repeated invalid JWT signature, `alg: none`, or expired-token probes** from a single client IP.
- **Traffic spikes in TCP `RST` packets or rapid duplicate `ACK` storms** between two internal hosts indicating active desynchronization.
- **Multiple unauthenticated-to-authenticated transitions carrying a URL-embedded session parameter** in web access logs (fixation attempts).

---

## High-Yield Exam Traps & Quick Distinctions

| Concept / Exam Prompt | Correct Answer | Common Distractor (Trap) |
| :--- | :--- | :--- |
| **Spoofing vs. Hijacking** | Spoofing happens **before** auth (forged identity); hijacking steals an **already authenticated** session | Treating IP spoofing as identical to hijacking |
| **Active vs. Passive Hijacking** | Passive only monitors; active interrupts/desynchronizes and injects commands | Saying passive hijacking injects RST frames |
| **Cookie flag that blocks XSS `document.cookie` theft** | **`HttpOnly`** | `Secure` (only enforces HTTPS) |
| **Cookie flag that defends against CSRF** | **`SameSite=Strict`** (or `Lax` for safe GET links) | `HttpOnly` (does **not** stop cross-site auto-submission) |
| **Cookie flag that stops cleartext Wi-Fi sidejacking** | **`Secure`** (paired with TLS/HSTS) | `Path=/` |
| **Primary fix for Session Fixation** | **Regenerate a fresh session ID immediately after login** | Stronger password complexity |
| **What triggers a TCP ACK Storm?** | **Sequence number desynchronization** between legitimate client and server | ICMP echo flood (Smurf) |
| **Malware modifying bank transfers *after* TLS inside the browser** | **Man-in-the-Browser (MitB)** | Classic network-wire MitM |
| **CRIME vs. BREACH** | **CRIME** targets **TLS** compression; **BREACH** targets **HTTP** compression | Reversing the two layers |
| **Preventing replay of a stolen OAuth bearer token** | **Sender-constraining via DPoP / mTLS** + **CAE** | Base64-encoding the JWT again |

---

## Practice Check (3 Original 312-50-Style Questions)

### Question 1
A security analyst reviews a web application's login flow and notices that an attacker can send a user a link containing a pre-generated session identifier. After the user signs in with valid credentials and MFA, the application continues authorizing requests under that exact same identifier, allowing the attacker to access the user's account. Which single countermeasure most directly eliminates this flaw?

- A) Enabling the `Secure` flag on the session cookie
- B) Increasing minimum password length and enforcing hardware MFA
- C) Regenerating and issuing a new CSPRNG session ID immediately upon successful authentication
- D) Switching the web server from HTTP/1.1 to HTTP/2

<details>
<summary><b>Reveal Answer & Explanation</b></summary>

**Correct Answer: C** — This scenario describes **Session Fixation**. Because the victim genuinely authenticated with both password and MFA, stronger credentials do not stop the attacker from reusing the pre-planted ID. Rotating (invalidating and replacing) the session ID immediately upon login breaks fixation. `Secure` (A) protects transport confidentiality, and HTTP/2 (D) does not fix application session management.

</details>

### Question 2
During an incident investigation, packet captures show a legacy internal Telnet session between a workstation and a server suddenly flooded with thousands of back-and-forth TCP `ACK` segments with mismatched sequence expectations right after an unexpected third-party packet entered the conversation. What phenomenon is occurring, and which protocol control best prevents it?

- A) Session sidejacking; add `SameSite=Strict`
- B) TCP ACK Storm caused by sequence desynchronization; replace cleartext Telnet with SSHv2 or protect traffic with IPsec
- C) BREACH compression attack; disable HTTP gzip
- D) CSRF; add anti-CSRF synchronizer tokens

<details>
<summary><b>Reveal Answer & Explanation</b></summary>

**Correct Answer: B** — When an off-path attacker injects a TCP segment into an active stream, the server advances its expected sequence number while the legitimate client falls behind, creating a rapid ping-pong mismatch loop known as an **ACK Storm**. Replacing Telnet with **SSHv2** (or deploying **IPsec** for cryptographic packet integrity and confidentiality) prevents injection and tampering. Options A, C, and D apply to HTTP/web applications.

</details>

### Question 3
A SaaS architect finds that session cookies are protected with `Secure` and `HttpOnly`, yet an attacker who infected a developer's laptop with infostealer malware still replayed a stolen OAuth access token from a completely different country for hours before it expired. Which pair of modern controls directly addresses *this* stolen-token replay risk?

- A) Changing `SameSite=Lax` to `SameSite=None` and adding `Path=/api`
- B) Turning on HTTP gzip compression and lowering password expiration to 30 days
- C) Using `alg: none` JWTs to speed up revocation lookups
- D) Sender-constraining tokens (DPoP or mTLS) combined with Continuous Access Evaluation (CAE) and shorter token TTLs

<details>
<summary><b>Reveal Answer & Explanation</b></summary>

**Correct Answer: D** — Cookie flags like `HttpOnly` and `Secure` protect against XSS and wire sniffing, not malware reading a local browser store or replaying a bearer token. **DPoP/mTLS** binds the token to a private key so a copied token string alone cannot be replayed elsewhere, while **CAE** and **short TTLs** revoke risky sessions quickly upon abnormal context shifts. Options A, B, and C weaken security.

</details>

---

## Related Repository Resources

- **Real-World Case Study:** [Genesis Market Case Study](../../Case%20Study/Genesis%20Market/README.md) — infostealer bots harvesting live session cookies, browser fingerprints, and stored logins at scale.
- **Official Courseware Deck:** [CEHv13 - Module 11 - Session Hijacking.pdf](./CEHv13%20-%20Module%2011%20-%20Session%20Hijacking.pdf)
- **Previous Module:** [Module 10 — Denial-of-Service](../Module%2010/README.md)
- **Next Module:** [Module 12 — Evading IDS, Firewalls, and Honeypots](../Module%2012/README.md)
- **Exam Hub:** [CEH v13 Exam Pattern & Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

<div align="center">

[← Previous: Module 10](../Module%2010/README.md) | [CEH Hub](../README.md) | [Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) | [Next: Module 12 →](../Module%2012/README.md)

</div>
