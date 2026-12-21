<div align="center">

# 🎯 CEH v13 — Module 11: Session Hijacking Practice Examination
### 30 Original Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational questions** align with **CEH Exam Blueprint v5.0 — Domain 4: Network and Perimeter Hacking (`30 / 125`, `24.0%`, shared across Modules 08–12)**. Attempt every item before reading the conceptual review at the end. All example addresses use reserved **RFC 5737** ranges.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** Which attribute on a Hypertext Transfer Protocol (HTTP) session cookie prevents client-side JavaScript from reading the cookie value via `document.cookie`?
- A) `Domain`
- B) `HttpOnly`
- C) `Path`
- D) `Max-Age`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Cookie-scoping flags restrict where cookies travel, whereas `HttpOnly` blocks client-side scripting APIs from reading session identifiers directly.

</details>

**Q2.** What does the `Secure` flag enforce on an HTTP session cookie?
- A) Encrypts the cookie payload using Advanced Encryption Standard (AES)
- B) Restricts browser transmission of the cookie to encrypted HTTPS connections
- C) Blocks all cross-site image requests
- D) Forces automatic rotation every five seconds

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Transport flags control whether browsers transmit session state over cleartext channels; restricting transmission to HTTPS keeps tokens confidential on the wire.

</details>

**Q3.** Which `SameSite` attribute setting offers the strongest default protection against cross-site state-changing requests by withholding cookies from all cross-site navigations and subrequests?
- A) `SameSite=None`
- B) `SameSite=Lax`
- C) `SameSite=Strict`
- D) `SameSite=Open`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Cross-site cookie policies dictate when browsers attach stored credentials automatically; stricter modes withhold cookies from third-party navigations to curb forged requests.

</details>

**Q4.** Why is storing a session identifier inside a Uniform Resource Locator (URL) query parameter considered insecure?
- A) URLs cannot exceed eight characters
- B) Tokens leak into browser history, proxy logs, screenshots, and outgoing `Referer` headers
- C) Browsers refuse to cache pages containing query strings
- D) Transport Layer Security (TLS) skips encrypting URL paths

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Placing bearer credentials in URLs widens accidental exposure across client logs, intermediary proxies, screenshots, and HTTP referral headers.

</details>

**Q5.** What is the core weakness behind **Session Fixation**?
- A) Users select weak Wi-Fi passphrases
- B) A server keeps reusing a pre-authentication session identifier after the user logs in
- C) Firewalls drop Transmission Control Protocol (TCP) acknowledgment packets
- D) Browsers disable cookies in private mode

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Trusting a pre-login session handle after authentication allows an initiator who knew that handle to inherit the elevated post-login session.

</details>

**Q6.** Which mechanism ensures a newly generated session token cannot be guessed by analyzing previous tokens?
- A) Sequential integer counters
- B) Current Unix timestamp concatenated with a username
- C) Cryptographically Secure Pseudo-Random Number Generator (CSPRNG) with sufficient entropy
- D) Base64 encoding of the client Internet Protocol (IP) address

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Session tokens rely on unpredictability; cryptographic randomness prevents statistical guessing from sequential or timestamp-derived patterns.

</details>

**Q7.** Which header instructs compliant browsers to communicate with a website exclusively over HTTPS, defending against SSL stripping downgrades?
- A) `X-Powered-By`
- B) `Strict-Transport-Security` (HSTS)
- C) `Server`
- D) `Cache-Control`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** HSTS instructs browsers to upgrade and enforce encrypted connections automatically, reducing opportunistic protocol downgrade windows.

</details>

**Q8.** How does **Man-in-the-Browser (MitB)** subvert HTTPS protections?
- A) By factoring Rivest–Shamir–Adleman (RSA) keys in real time
- B) By operating inside the endpoint browser after TLS decryption occurs
- C) By flooding Layer 2 switch Content Addressable Memory (CAM) tables
- D) By modifying Border Gateway Protocol (BGP) routes

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Endpoint browser compromise operates inside the trusted application context after transport encryption terminates, bypassing network-layer confidentiality alone.

</details>

**Q9.** What defines a **blind TCP session hijacking** scenario?
- A) The attacker loses network connectivity permanently
- B) The attacker injects forged traffic using guessed sequence numbers without seeing server replies
- C) A browser hides cookie expiration dates
- D) A server disables authentication temporarily

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Blind hijacking relies on predicting protocol sequence state to inject data without receiving visible confirmation traffic back from the peer.

</details>

**Q10.** What network symptom commonly appears during active TCP session desynchronization when both the legitimate client and an impersonator keep exchanging packets?
- A) Dynamic Host Configuration Protocol (DHCP) pool depletion
- B) An acknowledgment (`ACK`) storm caused by mismatched sequence numbers
- C) Complete Domain Name System (DNS) zone deletion
- D) Wireless beacon flooding

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** When two speakers hold mismatched TCP sequence expectations, continuous corrective acknowledgments create noisy traffic loops known as an ACK storm.

</details>

**Q11.** Which **JSON Web Token (JWT)** configuration flaw lets an attacker bypass signature verification on poorly implemented parsers?
- A) Short expiration windows (`exp`)
- B) Accepting an unsigned `alg: none` header or weak symmetric signing secrets
- C) Using RS256 asymmetric signatures with validated key identifiers
- D) Keeping tokens strictly in memory

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Token integrity depends on strict algorithm allowlisting and strong signing keys; accepting unsigned headers or guessable secrets lets forged claims pass validation.

</details>

**Q12.** What is the primary danger of treating a **JWT payload** as confidential storage?
- A) JWT payloads are compressed irreversibly
- B) Standard JWT payloads are Base64URL-encoded for readability, not encrypted
- C) Browsers strip JWT signatures automatically
- D) JWTs work only over unencrypted HTTP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Encoding transforms representation for safe transport without hiding content; sensitive data requires encryption rather than Base64 encoding.

</details>

**Q13.** Which modern standard (**RFC 9449**) binds access tokens to a client's cryptographic key pair to stop simple stolen-cookie replay?
- A) Demonstrating Proof-of-Possession (DPoP)
- B) Post Office Protocol v3 (POP3)
- C) Simple Network Management Protocol v1 (SNMPv1)
- D) Address Resolution Protocol (ARP)

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Proof-of-possession protocols tie tokens cryptographically to a client key so copied bearer credentials fail validation on another host.

</details>

**Q14.** What role does **Continuous Access Evaluation (CAE)** play in mitigating session token theft?
- A) Permanently removes Multi-Factor Authentication (MFA)
- B) Enables near-real-time session revocation when risk signals or credential changes occur
- C) Lengthens cookie lifetimes indefinitely
- D) Replaces TLS certificates with plaintext tokens

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Event-driven session evaluation shortens the abuse window by revoking tokens rapidly after identity risk changes rather than waiting for token expiration.

</details>

**Q15.** What is **session sidejacking**?
- A) Replaying captured session cookies from unencrypted traffic after an HTTPS login step
- B) Guessing a user's recovery questions via phone calls
- C) Physically stealing an unencrypted hard drive
- D) Installing a malicious firmware image on a switch

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Protecting only the login exchange leaves subsequent plaintext session cookies exposed to passive interception on shared networks.

</details>

**Q16.** Which cookie prefix enforces `Secure`, `Path=/`, and prohibits a `Domain` attribute to defend against subdomain cookie tampering?
- A) `__Temp-`
- B) `__Host-`
- C) `__Open-`
- D) `__User-`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Standardized cookie prefixes bind cookies tightly to HTTPS, root paths, and exact origins, mitigating cross-subdomain overwrite risks.

</details>

**Q17.** Which dual timeout strategy limits exposure when an authenticated session token is abandoned or captured?
- A) Idle timeout and absolute maximum lifetime timeout
- B) DNS TTL and ARP cache timeout
- C) TCP keepalive only
- D) Infinite session persistence with manual logout

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Pairing inactivity limits with hard maximum lifetimes bounds how long either an abandoned or captured token stays usable.

</details>

**Q18.** Why does **TLS 1.3** reduce session-layer downgrade exposure compared to legacy transport versions?
- A) It removes encryption on internal subnets
- B) It drops weak legacy ciphers and enforces ephemeral key exchange with forward secrecy
- C) It transmits session keys in HTTP headers
- D) It allows unauthenticated fallback to plaintext HTTP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Modern TLS versions eliminate obsolete cipher choices and require forward-secret key exchange so long-term key loss does not expose past sessions.

</details>

**Q19.** Which **TCP flag** ends a session abruptly and is abused in reset hijacking scenarios?
- A) `PSH`
- B) `URG`
- C) `RST`
- D) `SYN`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** TCP reset control packets abort active connections immediately, enabling disruptive session termination if spoofed successfully.

</details>

**Q20.** What security benefit does requiring **re-authentication** before sensitive actions (such as changing MFA settings or wiring funds) provide?
- A) Improves image caching speeds
- B) Reduces the blast radius of a hijacked low-assurance session token
- C) Eliminates the need for HTTPS
- D) Prevents DNS cache poisoning

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Step-up authentication forces fresh identity proof before high-impact operations, limiting harm from stolen standard session cookies.

</details>

---

## Part B — 5 Scenario-Based Questions

**Q21.** Users on a public café wireless network (`192.0.2.0/24`) log into a web portal over HTTPS, then get redirected to HTTP pages carrying the same session cookie. Which remediation directly eliminates this exposure?
- A) Shorten usernames to four characters
- B) Enforce HTTPS site-wide, enable HSTS, and mark session cookies `Secure`
- C) Remove the `HttpOnly` flag so JavaScript tracks connections
- D) Move the web server to TCP port `8080`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Full-site TLS paired with HSTS and `Secure` cookies prevents mixed-content redirects from exposing active credentials in cleartext.

</details>

**Q22.** Security reviewers test a banking login at `198.51.100.10` and observe that the session identifier assigned on the unauthenticated home page remains identical after successful authentication. What issue exists and how is it corrected?
- A) Predictable DNS ID — switch to UDP `161`
- B) Session Fixation — issue a fresh CSPRNG session identifier immediately after login
- C) Slowloris exhaustion — enable ICMP rate limits
- D) ARP spoofing — disable browser cookies

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Regenerating a fresh unpredictable session handle at authentication breaks the link between pre-login and authenticated state.

</details>

**Q23.** An incident team discovers malware stole a signed-in employee's browser cookie jar from `203.0.113.25`, bypassing password and MFA prompts at a cloud SaaS app. What immediate response step stops ongoing misuse?
- A) Ask the user only to clear browser cache on their laptop
- B) Revoke active server-side refresh/session tokens immediately and adopt hardware-bound tokens or CAE
- C) Change the employee's desktop wallpaper
- D) Disable logging on the identity provider

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Client-side cache clearing leaves server-side sessions active; revoking central session and refresh state closes the stolen-cookie window.

</details>

**Q24.** A web application displays an unusual increase in session replay alerts from distant geographies minutes after users visit a comment forum that lacks output encoding. Which pair of defenses addresses both the root leak and cookie exposure?
- A) Output encoding / Content Security Policy (CSP) plus `HttpOnly` cookies
- B) Enabling `Allow-Origin: *` plus disabling HTTPS
- C) Using Base64 session IDs plus `SameSite=None`
- D) Lengthening idle timeouts plus removing rate limiting

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Output encoding and CSP reduce script injection execution while `HttpOnly` blocks direct script access to session cookies.

</details>

**Q25.** A corporate developer stores an internal API secret and user role claim inside a JWT payload signed with a short dictionary word. What dual risk exists?
- A) Only slow rendering latency
- B) Plainly readable encoded claims plus offline forgery risk from a weak signing secret
- C) Automatic DNS zone transfer exposure
- D) Unencrypted Layer 2 wireless beacons

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Readable Base64 claims combined with weak shared signing secrets expose sensitive data and allow unauthorized claim modification.

</details>

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How does **session hijacking** differ from **spoofing**?
- A) Hijacking takes over an existing authenticated session; spoofing falsifies identity from scratch
- B) Spoofing always requires physical hardware; hijacking never uses networks
- C) Hijacking only affects DNS; spoofing only affects printers
- D) Both terms describe identical password-spraying attacks

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Spoofing fabricates identity from the start, whereas hijacking assumes control of an already validated, live communication session.

</details>

**Q27.** How does **passive hijacking** differ from **active hijacking**?
- A) Active hijacking never sends packets
- B) Passive hijacking observes traffic without altering the flow, while active hijacking injects or disrupts traffic to take control
- C) Passive hijacking requires root privileges on a switch; active hijacking does not
- D) Both require identical network placement with no difference in detectability

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Passive observation collects session state silently, while active takeover alters, injects, or terminates traffic directly.

</details>

**Q28.** What distinguishes **session replay** from **session fixation**?
- A) Replay reuses a captured valid token after login; fixation forces a victim to authenticate under a pre-selected token
- B) Fixation uses hardware tokens exclusively
- C) Replay works only on offline files
- D) Fixation encrypts user traffic automatically

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Fixation seeds a token before login; replay reuses a valid authenticated token harvested after login already occurred.

</details>

**Q29.** How does **Cross-Site Request Forgery (CSRF)** differ from **session hijacking**?
- A) In CSRF, the attacker steals the cookie string directly; in hijacking, the cookie stays hidden
- B) In CSRF, the victim's browser sends an unintended authenticated request automatically without exposing the cookie value; in hijacking, the attacker obtains or controls the session itself
- C) CSRF affects only Layer 1 cabling
- D) Hijacking cannot occur over HTTP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** CSRF abuses automatic browser credential attachment without reading the token value; hijacking directly acquires or drives the session token.

</details>

**Q30.** How does **Man-in-the-Middle (MitM)** differ from **Man-in-the-Browser (MitB)**?
- A) MitM intercepts traffic *on the network path* between endpoints; MitB manipulates data *inside the browser process* after TLS decryption
- B) MitB operates only on switches; MitM operates only in RAM
- C) MitM cannot affect unencrypted traffic
- D) Both require disabling the operating system firewall

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** MitM resides along the network path, whereas MitB executes inside the endpoint browser where decrypted session data already exists.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[⬅️ Module 10 Exam](../Module%2010/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [➡️ Module 12 Exam](../Module%2012/PRACTICE_EXAM.md)**

</div>
