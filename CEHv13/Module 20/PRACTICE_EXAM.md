<div align="center">

# 🎯 CEH v13 — Module 20: Cryptography Practice Examination
### 30 Original Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational questions** align with **CEH Exam Blueprint v5.0 — Domain 9: Cryptography (`6 / 125`, `4.8%`, Compact Priority)**. Attempt every item before reading the conceptual review at the end.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** Alice wants **only Bob** to read an encrypted message using asymmetric cryptography. Which key does Alice encrypt with?
- A) Alice's private key
- B) **Bob's public key**
- C) Bob's private key
- D) Base64 encoding key

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Asymmetric confidentiality uses the recipient's public key so only the matching private key can decrypt.

</details>

**Q2.** To create a **digital signature** proving authenticity, integrity, and non-repudiation, which key does Alice use to sign the message digest?
- A) **Alice's private key**
- B) Bob's public key
- C) Bob's private key
- D) No key at all

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Digital signatures bind content to the sender's private key, enabling public verification and non-repudiation.

</details>

**Q3.** Which symmetric cipher is the modern gold standard supporting `128/192/256`-bit keys over `128`-bit blocks (`10/12/14` rounds)?
- A) Legacy DES (`56`-bit)
- B) **AES** (Advanced Encryption Standard)
- C) RC4
- D) Caesar shift

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** AES provides strong, standardized symmetric block encryption across `128/192/256`-bit key sizes.

</details>

**Q4.** Which symmetric **block cipher mode** is considered **insecure** because identical plaintext blocks always yield identical ciphertext blocks?
- A) **ECB** (Electronic Codebook)
- B) GCM (Galois/Counter Mode)
- C) CTR (Counter Mode)
- D) AEAD

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** ECB encrypts matching blocks identically, leaking structural patterns across ciphertext.

</details>

**Q5.** Which AES mode provides **both confidentiality and built-in integrity/authentication** (**AEAD**)?
- A) ECB
- B) **GCM** (e.g., `AES-256-GCM`)
- C) Plaintext ASCII
- D) Unsalted MD5

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** GCM supplies AEAD—simultaneous encryption and authentication tag integrity.

</details>

**Q6.** Approximately what **RSA key size** equals the cryptographic strength of a compact **`256`-bit ECC** key?
- A) `256`-bit RSA
- B) `512`-bit RSA
- C) **`3072`-bit RSA**
- D) `64`-bit RSA

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Elliptic curve efficiency yields roughly equivalent security from much shorter keys (`256`-bit ECC ≈ `3072`-bit RSA).

</details>

**Q7.** Which **one-way hash algorithms** are retired for security due to practical collision flaws?
- A) SHA-256 and SHA-3
- B) **MD5 (`128`-bit) and SHA-1 (`160`-bit)**
- C) Argon2id and scrypt
- D) AES-256 and ChaCha20

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** MD5 and SHA-1 suffer known collision attacks and are deprecated for cryptographic assurance.

</details>

**Q8.** Which algorithm is recommended for **storing user passwords** because it is deliberately slow and **memory-hard** against GPU cracking?
- A) Fast unsalted SHA-256
- B) **Argon2id** (with unique random salt)
- C) MD5
- D) Base64

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Slow, memory-hard KDFs like Argon2id paired with random salts curb GPU cracking and rainbow tables.

</details>

**Q9.** What does **HMAC** (`Hash-based Message Authentication Code`) combine with a cryptographic hash?
- A) A **secret shared key** to verify both integrity and authenticity
- B) A public PNG image
- C) Plaintext timestamps only
- D) DNS TXT comments

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** HMAC mixes a secret key into hashing so unauthorized parties cannot forge valid tags.

</details>

**Q10.** Why does **TLS 1.3** combine asymmetric key exchange with symmetric encryption (**hybrid encryption**)?
- A) Asymmetric safely agrees on keys; symmetric (**AES-GCM / ChaCha20**) encrypts bulk traffic quickly
- B) Symmetric cannot protect more than 10 bytes
- C) Asymmetric is faster than AES
- D) Hybrid removes certificates

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Hybrid TLS pairs asymmetric key agreement with fast symmetric bulk encryption.

</details>

**Q11.** What guarantee does **Perfect Forward Secrecy (PFS)** provide?
- A) Passwords never expire
- B) Compromising a server's long-term private key later does **not** decrypt past captured sessions
- C) Certificates stay valid forever
- D) Browsers skip HTTPS checks

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Ephemeral session keys ensure future long-term key compromise leaves prior recordings unreadable.

</details>

**Q12.** Which **X.509 certificate** revocation method has the *web server* fetch and attach a signed CA status proof during TLS handshakes, improving speed and privacy?
- A) **OCSP Stapling**
- B) Plaintext HTTP polling
- C) Manual paper mail
- D) Disabled revocation checking

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** OCSP Stapling caches CA-signed validity proofs at the server, cutting latency and client-tracking leakage.

</details>

**Q13.** Which **PKI** component remains strictly **offline** inside high-security vaults as the ultimate trust anchor?
- A) **Root CA** (Certificate Authority)
- B) Browser cache
- C) Public web root
- D) Office router

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Keeping Root CAs offline guards the trust anchor behind strict physical and operational controls.

</details>

**Q14.** Which **IPsec** protocol provides **confidentiality (encryption)** in addition to integrity and authentication?
- A) `AH` (Authentication Header)
- B) **`ESP`** (Encapsulating Security Payload)
- C) `ICMP`
- D) `ARP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** ESP encrypts payloads for VPN confidentiality; AH only authenticates headers and data.

</details>

**Q15.** In **IPsec VPN gateways**, which mode encapsulates the **entire original IP packet** inside a new outer IP header?
- A) Transport mode
- B) **Tunnel mode**
- C) Monitor mode
- D) Plaintext mode

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Tunnel mode wraps the entire original IP packet for secure gateway-to-gateway VPN routing.

</details>

**Q16.** How does **PGP / GPG** differ fundamentally from **S/MIME** for trust establishment?
- A) PGP uses a decentralized **Web of Trust**; S/MIME relies on hierarchical **X.509 CAs**
- B) S/MIME uses zero certificates
- C) PGP forbids asymmetric keys
- D) Both are Wi-Fi standards

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Decentralized Web of Trust defines PGP/GPG, whereas hierarchical CAs underpin S/MIME.

</details>

**Q17.** Which mathematical attack finds **two distinct inputs sharing the same hash** in roughly $2^{n/2}$ attempts rather than $2^n$?
- A) **Birthday attack**
- B) MAC flooding
- C) Tailgating
- D) Slowloris

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Birthday paradox math halves collision bit security relative to raw hash output length.

</details>

**Q18.** Why did **Double-DES** fail to deliver `112`-bit security (`56 + 56`)?
- A) **Meet-in-the-Middle** attack reduces effective strength to roughly **`2^57`**
- B) DES keys expire daily
- C) It cannot run on 64-bit CPUs
- D) Only works over UDP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Meet-in-the-Middle attacks reduce Double-DES far below naïve doubled key length expectations.

</details>

**Q19.** Which **NIST Post-Quantum Cryptography (PQC)** algorithms standardize quantum-resistant key encapsulation and digital signatures?
- A) **ML-KEM (Kyber)** and **ML-DSA (Dilithium)**
- B) DES and RC4
- C) MD5 and SHA-1
- D) WEP and TKIP

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** NIST standardized ML-KEM and ML-DSA to defend key exchange and signatures against quantum adversaries.

</details>

**Q20.** Which **quantum algorithm** halves the effective security margin of symmetric ciphers (motivating migration from `AES-128` to **`AES-256`**)?
- A) **Grover's algorithm** (while **Shor's algorithm** threatens RSA/ECC!)
- B) Caesar shift
- C) Bubble sort
- D) DHCP relay

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Grover's quadratic search speedup motivates `256`-bit symmetric keys, while Shor's targets RSA/ECC.

</details>

---

## Part B — 5 Scenario-Based Questions

**Q21.** An engineering team encrypts bitmap logos using **AES-ECB** and discovers recognizable shapes still show through the ciphertext. What single configuration change eliminates the pattern leak?
- A) Switch from ECB to **`AES-256-GCM`** (unique nonce/IV per message)
- B) Compress the image twice before ECB
- C) Switch to legacy DES-ECB
- D) Base64-encode the output

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Randomized authenticated modes (`AES-256-GCM`) eliminate repeating ciphertext block patterns completely.

</details>

**Q22.** A security audit discovers a web app stores passwords using unsalted **MD5**. What migration protects accounts against fast GPU cracking and rainbow tables?
- A) Re-hash with **`Argon2id`** (or `bcrypt`/`scrypt`) using a **unique per-user random salt**
- B) Encode passwords in Base64
- C) Truncate passwords to 6 characters
- D) Switch to unsalted SHA-1

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Migrating to salted Argon2id dramatically increases cracking cost and invalidates precomputed tables.

</details>

**Q23.** A compliance review reveals an IPsec site-to-site VPN tunnel was configured with **`AH`** instead of **`ESP`**. What critical exposure occurs?
- A) Traffic is authenticated, **yet completely unencrypted** on the wire—switch to **`ESP` in Tunnel mode**
- B) Packets travel faster with zero risk
- C) DNS stops resolving
- D) Wi-Fi channels overlap

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** AH leaves traffic readable in transit; confidentiality requires ESP in Tunnel mode.

</details>

**Q24.** Users report privacy concerns when browsers contact a CA directly on every site visit to check certificate validity, causing occasional timeouts. Which mechanism fixes both issues?
- A) Enable **OCSP Stapling** on the web server
- B) Disable certificate validation globally
- C) Replace TLS with HTTP
- D) Use self-signed Root CAs everywhere

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Server-stapled OCSP responses eliminate live browser-to-CA calls while preserving revocation checks.

</details>

**Q25.** A hospital prepares a 10-year data archive needing resilience against *"harvest now, decrypt later"* quantum threats. Which strategic steps apply?
- A) Maintain **`AES-256`** symmetric encryption, crypto agility, and plan migration toward **NIST PQC (`ML-KEM` / `ML-DSA`)**
- B) Downgrade to `RSA-512` and `MD5`
- C) Remove encryption entirely
- D) Rely on Caesar ciphers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Long-horizon sensitive data benefits from `AES-256`, crypto agility, and NIST PQC planning.

</details>

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How does **encryption** differ from **hashing** and **encoding**?
- A) Encryption is reversible *only with a key*; hashing is *one-way* integrity; encoding (Base64) has *no secret key*
- B) Base64 encrypts secrets safely
- C) Hashing reverses cleanly with a public key
- D) All three are identical

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Reversibility and key requirement separate encryption (keyed), hashing (one-way), and encoding (unkeyed representation).

</details>

**Q27.** How does **symmetric cryptography** differ from **asymmetric cryptography**?
- A) Symmetric uses one shared secret key (very fast for bulk data); asymmetric uses a public/private key pair (solves key exchange & signatures)
- B) Asymmetric is faster for multi-gigabyte video streams
- C) Symmetric supports digital signatures without shared secrets
- D) Both use identical single keys

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Speed favors symmetric ciphers for bulk data; key-pair separation empowers asymmetric exchange and signatures.

</details>

**Q28.** How does **CRL** differ from **OCSP** and **OCSP Stapling**?
- A) **CRL** downloads periodic revocation lists; **OCSP** queries status live; **OCSP Stapling** lets the *server* deliver cached CA-signed status
- B) CRL encrypts passwords
- C) OCSP signs Wi-Fi frames
- D) All three stop ARP spoofing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Distribution method separates downloaded lists (CRL), live queries (OCSP), and server-attached proofs (Stapling).

</details>

**Q29.** How do **Shor's algorithm** and **Grover's algorithm** affect cryptography differently?
- A) **Shor's** breaks public-key factoring/curves (`RSA`/`ECC`); **Grover's** gives a quadratic speedup against symmetric keys (`AES-256` remains strong!)
- B) Grover's breaks `AES-256` instantly
- C) Shor's affects only Base64
- D) Neither impacts cryptography

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Asymmetric factoring/curve math faces full compromise under Shor's; symmetric ciphers only halve margin under Grover's.

</details>

**Q30.** How does **IPsec AH** differ from **IPsec ESP**?
- A) **AH** provides integrity/auth *only* (no encryption); **ESP** provides **encryption** plus integrity/auth
- B) ESP forbids VPN tunneling
- C) AH uses `AES-256-GCM` for confidentiality
- D) Both disable authentication

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Encryption distinguishes ESP from authentication-only AH inside IPsec suites.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[⬅️ Module 19 Exam](../Module%2019/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md)**

</div>
