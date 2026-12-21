<div align="center">

![CEH v13 Module 20 Banner](../images/banners/module_20_banner.jpg)

# 🛡️ CEH v13 — Module 20: Cryptography

### Phase 4 (Cloud & Cryptography) • Blueprint Domain 9 (5% | ~6 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-20%20of%2020-10b981?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-4%20%7C%20Cloud%20%26%20Crypto-6366f1?style=for-the-badge)](../README.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%209%20%7C%205%25%20~6%20Qs-0ea5e9?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

A beginner-friendly, exam-grade guide to modern cryptography, covering symmetric and asymmetric ciphers, block cipher modes, secure hashing and password KDFs, PKI and X.509 trust chains, TLS 1.3 and IPSec, cryptanalytic attacks, and post-quantum standards. Designed as the final foundational pillar for mastering CEH v13 312-50 theory and practical analysis.

[📖 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Part 1](./CEHv13%20-%20Module%2020%20-%20Cryptography%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2020%20-%20Cryptography%20Part%202.pdf) • [Part 3](./CEHv13%20-%20Module%2020%20-%20Cryptography%20Part%203.pdf) • [🏠 Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 20 Is Really About**
> Cryptography solves three everyday trust problems on the Internet:
> 1. **One Shared Key (Symmetric — AES-GCM / ChaCha20):** Super fast, like locking a suitcase with one physical key — ideal for bulk files and live traffic, *never* use **ECB** mode (it leaks patterns!).
> 2. **Open Padlock (Asymmetric — RSA / ECC / DH):** You hand everyone an open padlock (**Public Key**) while keeping the sole metal **Private Key** in your pocket. Anyone can lock a message for you, only you can open it — and **flipping** it lets you *sign* documents so anyone can verify it came from you! (And remember: **Diffie-Hellman** only swaps keys; it never encrypts data!)
> 3. **Digital Fingerprints (Hashing — SHA-256 / Argon2id) & Passports (PKI / X.509):** Hashes produce one-way fingerprints (`MD5` and `SHA-1` are broken!), slow salted KDFs protect passwords, and Certificate Authorities sign X.509 certificates proving you really reached `bank.com`.

## Exam Blueprint Snapshot

| Blueprint Metric | Module 20 Details |
| :--- | :--- |
| **Exam Domain** | **Domain 9 — Cryptography** |
| **Weight / Question Count** | **5% \| ~6 Qs** (out of 125 scored items on 312-50) |
| **Phase** | Phase 4 — Cloud & Cryptography |
| **312-50 Theory Focus** | CIA + Non-Repudiation, AES/ChaCha20/modes, RSA/ECC/DH, hashes vs HMAC vs KDFs, signatures, PKI/CRL/OCSP, TLS 1.3, IPSec, cryptanalysis, PQC |
| **CEH Practical Focus** | Identifying cipher/hash types, inspecting X.509 certificates, verifying digests and signatures, recognizing weak algorithms or modes |
| **Official Reference PDFs** | [Part 1](./CEHv13%20-%20Module%2020%20-%20Cryptography%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2020%20-%20Cryptography%20Part%202.pdf) • [Part 3](./CEHv13%20-%20Module%2020%20-%20Cryptography%20Part%203.pdf) |

---

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Core Goals, Vocabulary & Classical Ciphers](#1-core-goals-vocabulary--classical-ciphers)
  - [The Four Goals of Cryptography](#the-four-goals-of-cryptography)
  - [Essential Vocabulary & Kerckhoffs's Principle](#essential-vocabulary--kerckhoffss-principle)
  - [Classical Ciphers Overview](#classical-ciphers-overview)
- [2. Symmetric Cryptography & Block Cipher Modes](#2-symmetric-cryptography--block-cipher-modes)
  - [Symmetric vs Asymmetric Architecture](#symmetric-vs-asymmetric-architecture)
  - [Stream vs Block Ciphers & Core Algorithms](#stream-vs-block-ciphers--core-algorithms)
  - [AES Internal Structure](#aes-internal-structure)
  - [Block Cipher Modes (ECB, CBC, CTR, GCM)](#block-cipher-modes-ecb-cbc-ctr-gcm)
- [3. Asymmetric Cryptography & Hybrid Encryption](#3-asymmetric-cryptography--hybrid-encryption)
  - [RSA, ECC/Ed25519 & Diffie-Hellman/ECDH](#rsa-ecced25519--diffie-hellmanecdh)
  - [RSA vs ECC Key-Length Equivalence](#rsa-vs-ecc-key-length-equivalence)
  - [Hybrid Encryption in Real Protocols](#hybrid-encryption-in-real-protocols)
- [4. Cryptographic Hashing, HMAC & Password KDFs](#4-cryptographic-hashing-hmac--password-kdfs)
  - [Secure Hash Properties & Algorithm Status](#secure-hash-properties--algorithm-status)
  - [HMAC & Password Hashing KDFs (Argon2id, bcrypt, scrypt, PBKDF2)](#hmac--password-hashing-kdfs-argon2id-bcrypt-scrypt-pbkdf2)
- [5. Digital Signatures, X.509 Certificates & PKI Architecture](#5-digital-signatures-x509-certificates--pki-architecture)
  - [Digital Signatures vs Asymmetric Encryption](#digital-signatures-vs-asymmetric-encryption)
  - [X.509 Certificate Fields & PKI Trust Chains](#x509-certificate-fields--pki-trust-chains)
  - [Revocation: CRL vs OCSP vs OCSP Stapling](#revocation-crl-vs-ocsp-vs-ocsp-stapling)
- [6. Email, Transport & Full-Disk Security Protocols](#6-email-transport--full-disk-security-protocols)
  - [TLS 1.2 vs TLS 1.3, Forward Secrecy & HSTS](#tls-12-vs-tls-13-forward-secrecy--hsts)
  - [Email Security (PGP/GPG vs S/MIME) & SSH](#email-security-pgpgpg-vs-smime--ssh)
  - [IPSec (AH vs ESP, Tunnel vs Transport) & Disk Encryption](#ipsec-ah-vs-esp-tunnel-vs-transport--disk-encryption)
- [7. Cryptanalysis Attacks & Post-Quantum Cryptography](#7-cryptanalysis-attacks--post-quantum-cryptography)
  - [Classical & Modern Cryptanalysis Attacks](#classical--modern-cryptanalysis-attacks)
  - [Post-Quantum Cryptography (ML-KEM & ML-DSA)](#post-quantum-cryptography-ml-kem--ml-dsa)
- [8. Cryptographic Tooling Overview](#8-cryptographic-tooling-overview)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

![CEH v13 Module 20 Quick-Revision Card](../images/cards/module_20_card.png)

---

## 1. Core Goals, Vocabulary & Classical Ciphers

### The Four Goals of Cryptography

| Goal | What It Guarantees | Primary Mechanism | Everyday Example |
| :--- | :--- | :--- | :--- |
| **Confidentiality** | Only authorized parties can read the data | Symmetric/Asymmetric encryption (`AES-GCM`, `ChaCha20`) | Encrypted HTTPS traffic or BitLocker laptop disk |
| **Integrity** | Data was not altered in transit or at rest | Cryptographic hashes (`SHA-256`, `SHA-3`), `HMAC`, AEAD tags | Verifying a downloaded ISO checksum |
| **Authentication** | Proves the sender or server is genuinely who they claim | `HMAC`, digital signatures, X.509 certificates, SSH keys | Browser verifying a bank's TLS certificate |
| **Non-Repudiation** | Sender cannot credibly deny having sent or signed a message | Digital signatures (created with sender's unique private key) + PKI | Digitally signed legal contract or code-signing release |

```mermaid
flowchart LR
    Obj["Cryptographic Objective"] --> Conf["Confidentiality"]
    Obj --> Int["Integrity"]
    Obj --> Auth["Authentication & Non-Repudiation"]

    Conf --> Sym["Bulk Data: AES-GCM / ChaCha20"]
    Conf --> KeyEx["Key Exchange: ECDHE / RSA / ML-KEM"]
    Int --> Hash["Digest: SHA-256 / SHA-3"]
    Int --> MAC["Keyed Integrity: HMAC"]
    Auth --> Sig["Signatures: Ed25519 / RSA-PSS / ML-DSA"]
    Auth --> PKI["Identity Binding: PKI & X.509 Certs"]
```

### Essential Vocabulary & Kerckhoffs's Principle

| Term | Plain-Language Meaning |
| :--- | :--- |
| **Plaintext** | The original readable message or data before encryption |
| **Ciphertext** | The unreadable scrambled output produced by an encryption cipher |
| **Key & Keyspace** | The secret parameter controlling the cipher; *keyspace* is the total count of possible keys (e.g., 128-bit key = 2^128 possibilities) |
| **IV (Initialization Vector)** | Random/unpredictable starting value ensuring identical plaintexts encrypt to different ciphertexts (e.g., in CBC mode); not secret, must be fresh |
| **Salt** | Unique random value stored alongside each password hash so identical passwords produce totally different hashes (defeats rainbow tables) |
| **Nonce** | *"Number used once"* — strictly never repeated with the same key (critical in CTR, GCM, and ChaCha20; nonce reuse breaks security!) |
| **Cryptography / Cryptanalysis / Cryptology** | Designing secure ciphers / breaking ciphers / the umbrella science covering both |

> [!IMPORTANT]
> **Kerckhoffs's Principle:** A cryptosystem must stay secure even when every mathematical detail of the algorithm is completely public — *only the secret key needs to stay hidden*. "Security through obscurity" (hiding a homemade cipher) always fails.

### Classical Ciphers Overview

| Cipher | Technique | Key Weakness / Exam Note |
| :--- | :--- | :--- |
| **Caesar Cipher** | Shifts every letter by a fixed number (e.g., ROT13 shifts by 13) | Only 25 non-trivial shifts; trivial brute force |
| **Monoalphabetic Substitution** | Maps each letter to a fixed substitute letter | Vulnerable to **letter-frequency analysis** (e.g., `E`, `T`, `A`) |
| **Vigenère Cipher** | Polyalphabetic shift driven by a repeating keyword | Flattens simple frequency spikes, but breaks via repeating-key-length analysis (Kasiski) |
| **Transposition Cipher** | Rearranges character positions (rail fence, columnar) without changing symbols | Preserves original letter frequencies; defeated by anagramming/pattern checks |
| **XOR Cipher** | Combines plaintext bits with key bits using `⊕` (reversible: `P ⊕ K ⊕ K = P`) | Fast building block of stream ciphers; catastrophic if the key repeats |
| **One-Time Pad (Vernam)** | XOR with a key meeting **Shannon's 4 Rules** | **Only mathematically unbreakable cipher:** key must be (1) truly random, (2) as long as plaintext, (3) **never reused**, (4) strictly secret |

---

## 2. Symmetric Cryptography & Block Cipher Modes

### Symmetric vs Asymmetric Architecture

| Dimension | Symmetric Cryptography | Asymmetric (Public Key) Cryptography |
| :--- | :--- | :--- |
| **Keys Used** | **One shared secret key** for encrypt and decrypt | **Key pair:** Public key (shared) + Private key (secret) |
| **Speed** | **Very fast** (hardware-accelerated bulk encryption) | **Much slower** (heavy modular/curve math) |
| **Key Distribution** | Harder — requires a safe channel to share the secret | Simple — publish the public key openly |
| **Scaling Formula (N users)** | `N(N - 1) / 2` unique shared keys | `2N` total keys (`N` key pairs) |
| **Best Use** | Encrypting files, disks, streams, TLS traffic payloads | Key exchange, digital signatures, certificates |
| **Core Examples** | AES, ChaCha20, DES/3DES, Blowfish, Twofish | RSA, ECC/Ed25519, Diffie-Hellman/ECDH, DSA |

### Stream vs Block Ciphers & Core Algorithms

- **Stream ciphers** encrypt one bit or byte at a time by XORing plaintext with a pseudorandom keystream — lightweight and ideal for low-latency streams.
- **Block ciphers** transform fixed-size chunks (64 or 128 bits) through repeated rounds of substitution and permutation (requiring padding or stream-like modes for arbitrary lengths).

| Algorithm | Type | Block Size | Key Size | Status | Exam Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DES** | Block (16-round Feistel) | 64 bits | 56 bits (+ 8 parity) | **Broken** | Exhaustively brute-forced in hours |
| **3DES (Triple DES)** | Block (Encrypt-Decrypt-Encrypt) | 64 bits | 112 (2-key) / 168 (3-key) | **Deprecated** | Slow and 64-bit block limit (Sweet32); retired |
| **AES (Rijndael)** | Block (SPN) | **Strictly 128 bits** | 128 / 192 / 256 bits | **Global Standard** | 10 / 12 / 14 rounds; hardware-accelerated |
| **ChaCha20** | Stream (ARX) | Stream (512-bit state) | 256 bits | **Modern Standard** | Ultra-fast in software; TLS 1.3 & WireGuard (with Poly1305) |
| **Blowfish** | Block (Feistel) | 64 bits | 32–448 bits | Legacy | Still underlies `bcrypt`, avoid for bulk new data |
| **Twofish** | Block (Feistel) | 128 bits | 128 / 192 / 256 bits | Secure (niche) | AES finalist; supported in VeraCrypt cascades |
| **RC4** | Stream | Stream | Variable | **Broken** | Biased keystream; banned from WEP, WPA, and TLS |

### AES Internal Structure

No matter which key size you choose, **AES always operates on a 128-bit block** arranged as a 4 × 4 byte state matrix:

- **AES-128** → **10 rounds**
- **AES-192** → **12 rounds**
- **AES-256** → **14 rounds**
- **4 Round Steps:** `SubBytes` (non-linear S-box substitution) → `ShiftRows` (byte permutation) → `MixColumns` (diffusion mixing) → `AddRoundKey` (XOR with round subkey). *(The final round omits `MixColumns`.)*

### Block Cipher Modes (ECB, CBC, CTR, GCM)

| Mode | How It Works | IV / Nonce? | Integrity Built-In? | Verdict & Key Exam Trait |
| :--- | :--- | :--- | :--- | :--- |
| **ECB** (Electronic Codebook) | Encrypts each block independently with the same key | No | No | **INSECURE!** Identical plaintext blocks yield identical ciphertext blocks (leaks Linux Tux penguin outline!) |
| **CBC** (Cipher Block Chaining) | XORs each plaintext block with previous ciphertext block | Yes (random IV) | No (needs HMAC) | Legacy; serial encryption; vulnerable to **Padding Oracle** if padding errors leak |
| **CTR** (Counter) | Encrypts sequential counter values and XORs with plaintext | Yes (unique nonce) | No (needs MAC) | Turns block cipher into parallelizable stream cipher; never reuse nonce |
| **GCM** (Galois/Counter Mode) | CTR encryption **+** GHASH authentication tag (**AEAD**) | Yes (unique nonce) | **Yes (AEAD!)** | **Gold Standard!** Confidentiality + integrity + authenticity in one pass; default in TLS 1.3 |

```mermaid
flowchart TD
    subgraph Bad["ECB Mode (Insecure Pattern Leak)"]
        P1["Plaintext Block A"] --> E1["Encrypt (Key K)"] --> C1["Ciphertext X"]
        P2["Plaintext Block A"] --> E2["Encrypt (Key K)"] --> C2["Ciphertext X (Identical!)"]
    end

    subgraph Good["AES-GCM (AEAD Gold Standard)"]
        N["Unique Nonce + Counter"] --> Enc["AES Block Cipher"]
        P3["Plaintext Blocks"] --> XOR["XOR"]
        Enc --> XOR --> C3["Ciphertext"]
        C3 --> GH["GHASH + AAD"] --> Tag["Authentication Tag (Tamper Detection)"]
    end
```

---

## 3. Asymmetric Cryptography & Hybrid Encryption

### RSA, ECC/Ed25519 & Diffie-Hellman/ECDH

| Algorithm | Hard Math Problem | Primary Role | Key Exam Note |
| :--- | :--- | :--- | :--- |
| **RSA** | Factoring the product of two huge primes (`n = p × q`) | Key wrapping/transport, digital signatures | Public key = `(e, n)`; Private key = `(d, n)`. Slow; needs 2048–4096-bit keys |
| **ECC / Ed25519** | Elliptic Curve Discrete Logarithm Problem (`y² = x³ + ax + b`) | Compact signatures (`ECDSA`, `Ed25519`), TLS certs, SSH keys | Tiny keys, fast, low battery — **Ed25519** is modern best practice for signatures |
| **Diffie-Hellman (DH) / ECDH** | Discrete Logarithm Problem (or on elliptic curves) | **Key exchange ONLY** | **Cannot encrypt files or sign data!** Unauthenticated DH allows MitM — pair with certs (`ECDHE`) |

### RSA vs ECC Key-Length Equivalence

| Effective Symmetric Strength | RSA Key Size | ECC Key Size | Typical Standing |
| :--- | :--- | :--- | :--- |
| **80-bit** | 1024 bits | 160 bits | **Weak / retired** |
| **112-bit** | 2048 bits | 224 bits | Legacy transition |
| **128-bit** | 3072 bits | **256 bits** | **Modern standard baseline** |
| **256-bit** | 15,360 bits | **521 bits** | High-assurance / long-term |

### Hybrid Encryption in Real Protocols

Real systems never encrypt gigabytes with RSA. Instead, **hybrid encryption** pairs the best of both worlds: **asymmetric** cryptography establishes or exchanges a fresh random session key (solving key distribution), and **symmetric AEAD** (`AES-GCM` or `ChaCha20-Poly1305`) encrypts the bulk data at line speed.

```mermaid
sequenceDiagram
    autonumber
    participant Client as Client Browser
    participant Server as Web Server

    Server-->>Client: Sends X.509 certificate + ephemeral ECDHE public share
    Client->>Client: Verifies certificate chain via Root CA trust store
    Client->>Server: Sends ephemeral ECDHE public share
    Note over Client,Server: Both derive the SAME temporary Symmetric Session Key (never sent on wire!)
    Client->>Server: Bulk HTTP data encrypted with AES-GCM / ChaCha20-Poly1305
    Server-->>Client: Encrypted response (Confidentiality + AEAD Integrity)
```

---

## 4. Cryptographic Hashing, HMAC & Password KDFs

### Secure Hash Properties & Algorithm Status

A cryptographic hash maps any input size to a **fixed-length digest** and must satisfy five core properties:

1. **Fixed Output Length** — SHA-256 always outputs 256 bits (64 hex chars), whether hashing one letter or a movie.
2. **Pre-Image Resistance (One-Way)** — given digest `h`, it is infeasible to recover input `m`.
3. **Second Pre-Image Resistance (Weak Collision)** — given `m1`, infeasible to find a different `m2` with the same hash.
4. **Collision Resistance (Strong Collision)** — infeasible to find *any* two distinct messages sharing a hash.
5. **Avalanche Effect** — flipping 1 input bit scrambles roughly 50%+ of output bits unpredictably.

| Algorithm | Output Size | Construction | Status | Exam Note |
| :--- | :--- | :--- | :--- | :--- |
| **MD5** | 128 bits (32 hex) | Merkle-Damgård | **Broken** | Collisions crafted in seconds; never trust for security |
| **SHA-1** | 160 bits (40 hex) | Merkle-Damgård | **Broken** | Public collisions shown (SHAttered, 2017); retired from TLS/signing |
| **SHA-256 / SHA-512** | 256 / 512 bits | Merkle-Damgård (SHA-2) | **Secure** | Widely deployed default across TLS, Git, checksums, JWTs |
| **SHA-3** | 224–512 bits | **Keccak sponge** | **Secure** | Structurally distinct design from SHA-2; resists length-extension |

### HMAC & Password Hashing KDFs (Argon2id, bcrypt, scrypt, PBKDF2)

- **HMAC (Hash-Based Message Authentication Code):** A plain hash proves a file wasn't corrupted, *not* who created it (anyone can recompute SHA-256). Mixing a shared **secret key** with the message (`HMAC(K, m)`) delivers **Integrity + Sender Authentication**.
- **Why Fast Hashes Fail for Passwords:** `SHA-256` is built to be blazingly fast — meaning GPUs can test billions of password guesses per second. Passwords must use intentionally **slow, salted Key Derivation Functions (KDFs)**:

| Password KDF | Hardness Type | Key Feature | Best Practice Guidance |
| :--- | :--- | :--- | :--- |
| **Argon2id** | **Memory-hard + CPU-hard** | Winner of Password Hashing Competition; resists GPU/ASIC cracking and side-channels | **#1 Recommended default** for new systems |
| **bcrypt** | CPU-hard (adaptive Blowfish) | Configurable cost factor (`2^cost`); built-in salt | Mature and widely trusted *(note 72-byte input cap)* |
| **scrypt** | **Memory-hard + CPU-hard** | Forces attackers to burn large RAM per guess | Solid legacy alternative to Argon2id |
| **PBKDF2** | CPU-hard (iterated HMAC) | Widely FIPS-validated (e.g., paired with SHA-256/SHA-512) | Acceptable for compliance where Argon2id lacks modules (use high iteration counts!) |

> [!TIP]
> Always store a **unique random salt** per user alongside the hash (stops rainbow tables and hides duplicate passwords). An optional application-level **pepper** (stored separately in a secret manager/HSM, not in the database) adds extra defense if only the database dumps.

---

## 5. Digital Signatures, X.509 Certificates & PKI Architecture

### Digital Signatures vs Asymmetric Encryption

This is one of the highest-yield reversals on the 312-50 exam:

| Operation | Which Key Creates It? | Which Key Opens / Verifies It? | Security Goals Achieved |
| :--- | :--- | :--- | :--- |
| **Asymmetric Encryption** | **Recipient's PUBLIC key** | **Recipient's PRIVATE key** | **Confidentiality** |
| **Digital Signature** *(signs the message hash!)* | **Sender's PRIVATE key** | **Sender's PUBLIC key** | **Integrity + Authentication + Non-Repudiation** *(NOT Confidentiality!)* |

### X.509 Certificate Fields & PKI Trust Chains

A **Public Key Infrastructure (PKI)** binds an identity (such as `example.com`) to a public key using **X.509 v3** digital certificates signed by a trusted **Certificate Authority (CA)**.

| X.509 v3 Field | What It Stores |
| :--- | :--- |
| **Version & Serial Number** | Format version (`v3`) and unique CA-assigned certificate serial ID |
| **Signature Algorithm** | Algorithm used by the CA to sign the certificate (e.g., `sha256WithRSAEncryption` or ECDSA) |
| **Issuer** | Distinguished Name (DN) of the CA that signed this certificate |
| **Validity Period** | `Not Before` and `Not After` UTC expiration timestamps |
| **Subject** | Identity / domain owner of the certificate |
| **Subject Public Key Info** | Algorithm + the owner's actual **Public Key** |
| **Extensions** | **Subject Alternative Name (SAN)** (modern domain matching!), Key Usage, CRL Distribution Point, AIA/OCSP URL |
| **CA Digital Signature** | Proves the certificate wasn't forged or modified |

```mermaid
flowchart TD
    Root["Root CA (Offline, self-signed, inside OS/Browser Trust Store)"] -->|Signs| Inter["Intermediate CA (Issues day-to-day certs)"]
    RA["Registration Authority (RA - verifies requester identity)"] -->|Approves CSR| Inter
    Inter -->|Issues & signs| Leaf["Leaf Certificate (example.com X.509 v3)"]
    Leaf -->|TLS handshake + stapled status| Browser["Client Browser verifies full Chain of Trust"]
```

### Revocation: CRL vs OCSP vs OCSP Stapling

If a server's private key leaks *before* expiration, clients must learn the certificate is revoked:

| Method | How Revocation Is Checked | Strength | Limitation |
| :--- | :--- | :--- | :--- |
| **CRL** (Certificate Revocation List) | Client downloads a CA-published static list of revoked serial numbers | Simple, offline-cacheable | Large stale files; delayed revocation visibility |
| **OCSP** (Online Certificate Status Protocol) | Client queries the CA live for one cert (`Good`, `Revoked`, `Unknown`) | Real-time status | Extra handshake latency + **privacy leak** (CA sees every site you visit!) |
| **OCSP Stapling** | **Web server** fetches a signed, timestamped OCSP proof from the CA and *"staples"* it into the TLS handshake | **Fast, private, zero extra CA lookup** | Best combined with short certificate lifetimes (e.g., ACME/Let's Encrypt) |

---

## 6. Email, Transport & Full-Disk Security Protocols

### TLS 1.2 vs TLS 1.3, Forward Secrecy & HSTS

| Feature | TLS 1.2 | TLS 1.3 (RFC 8446) |
| :--- | :--- | :--- |
| **Handshake Latency** | 2-RTT standard handshake | **1-RTT** (plus optional 0-RTT resumption — replay-sensitive!) |
| **Key Exchange** | Static RSA *or* DHE/ECDHE | **Ephemeral DH/ECDHE mandatory** (drops static RSA key transport) |
| **Cipher Suites** | Permits legacy CBC/RC4/SHA-1 if misconfigured | **AEAD only:** `AES-GCM`, `ChaCha20-Poly1305` |
| **Perfect Forward Secrecy (PFS)** | Optional (depends on chosen cipher suite) | **Mandatory** |
| **Certificate Privacy** | Sent in cleartext during handshake | Encrypted after `ServerHello` |

- **Perfect Forward Secrecy (PFS):** Because `ECDHE`/`DHE` creates fresh temporary keys per session, stealing a server's long-term private key tomorrow **cannot decrypt previously captured traffic**.
- **HSTS (`Strict-Transport-Security`):** HTTP response header instructing browsers to connect *exclusively* over HTTPS, stopping SSL-stripping and protocol-downgrade attacks.

### Email Security (PGP/GPG vs S/MIME) & SSH

| Protocol | Trust Model | Format / Standards | Typical Use Case |
| :--- | :--- | :--- | :--- |
| **PGP / GPG** | **Web of Trust** (decentralized peers sign each other's public keys) | OpenPGP | Developers, privacy-focused email, verifying Linux packages & commits |
| **S/MIME** | **Hierarchical PKI** (centralized CAs issuing X.509 certificates) | X.509 / CMS | Corporate/enterprise email signing and encryption |
| **SSH (TCP `22`)** | Host key verification (`known_hosts`) + asymmetric user auth + symmetric session cipher | OpenSSH / RFC 4251–4254 | Encrypted remote administration, tunneling, Git over SSH |

### IPSec (AH vs ESP, Tunnel vs Transport) & Disk Encryption

**IPSec** secures IP-layer communications (commonly powering site-to-site VPNs) alongside **IKE / ISAKMP** for key negotiation:

| IPSec Choice | Core Difference | Key Exam Distinction |
| :--- | :--- | :--- |
| **AH** (Authentication Header — IP Proto `51`) | Authentication + Integrity + Anti-replay | **NO encryption!** (No confidentiality) |
| **ESP** (Encapsulating Security Payload — IP Proto `50`) | **Encryption** + Integrity + Authentication + Anti-replay | **Provides confidentiality** (most common in real VPNs) |
| **Transport Mode** | Protects only the **IP payload**; original IP header stays intact | **Host-to-host** communication |
| **Tunnel Mode** | Encapsulates & encrypts the **entire original IP packet** inside a new IP header | **Gateway-to-gateway / site-to-site VPN** |

**Full-Disk Encryption (FDE)** protects **data-at-rest** on lost or stolen hardware:
- **Microsoft BitLocker:** Windows FDE using **AES-XTS (128/256-bit)** sealed to the **TPM** chip.
- **VeraCrypt:** Open-source cross-platform encrypted volumes supporting cascading ciphers and hidden volumes.
- **Linux LUKS (`dm-crypt`):** Standard Linux kernel block-device encryption managed via `cryptsetup`.

---

## 7. Cryptanalysis Attacks & Post-Quantum Cryptography

### Classical & Modern Cryptanalysis Attacks

| Attack | Attacker Capability / Technique | Exam Takeaway |
| :--- | :--- | :--- |
| **Ciphertext-Only (COA)** | Has only intercepted ciphertext | Hardest attack; exploits weak keys/statistical leaks |
| **Known-Plaintext (KPA)** | Has matching pairs of plaintext and ciphertext | Classic weakness in predictable headers or reused XOR pads |
| **Chosen-Plaintext (CPA)** | Can submit arbitrary plaintext and see the encrypted output | Exposes deterministic ciphers like **ECB mode** |
| **Chosen-Ciphertext (CCA)** | Can submit crafted ciphertexts and observe decrypt behavior | Basis of padding oracle exploits |
| **Birthday Attack** | Exploits Birthday Paradox (23 people → >50% shared birthday) | Finds hash collisions in roughly **2^(n/2)** tries instead of 2^n! |
| **Meet-in-the-Middle** | Encrypts forward from plaintext and decrypts backward from ciphertext | Breaks **Double DES (2DES)** in **2^57** work instead of 2^112 |
| **Padding Oracle** | Reads subtle error/timing differences on CBC PKCS#7 padding validation | Recovers plaintext byte-by-byte without knowing the key (e.g., POODLE-family) |
| **Side-Channel Attack** | Measures physical leaks rather than breaking math | **Timing**, power consumption (**DPA**), EM radiation, acoustic noise |

### Post-Quantum Cryptography (ML-KEM & ML-DSA)

Large fault-tolerant quantum computers threaten *asymmetric* math first, fueling today's **"Harvest Now, Decrypt Later"** risk (capturing encrypted traffic now to decrypt years later):

- **Shor's Algorithm:** Threatens **RSA, ECC, and Diffie-Hellman** by solving factoring and discrete logs exponentially faster.
- **Grover's Algorithm:** Speeds up brute-force search quadratically — effectively *halving* symmetric/hash security bits (**AES-256** stays strong at ~128-bit post-quantum security!).

| NIST PQC Standard | Earlier Name | FIPS | Purpose | Replaces / Complements |
| :--- | :--- | :--- | :--- | :--- |
| **ML-KEM** | CRYSTALS-Kyber | **FIPS 203** | **Key Encapsulation Mechanism** (lattice-based) | RSA key transport / ECDHE |
| **ML-DSA** | CRYSTALS-Dilithium | **FIPS 204** | **Digital Signatures** (lattice-based) | RSA-PSS / ECDSA |
| **SLH-DSA** | SPHINCS+ | **FIPS 205** | Stateless hash-based **backup signatures** | Conservative hash-based fallback |

> [!NOTE]
> The real-world transition uses **hybrid PQC** (combining classic `X25519` + `ML-KEM`) and **crypto-agility** — building systems able to swap algorithms cleanly without rewriting applications.

---

## 8. Cryptographic Tooling Overview

| Tool | Primary Purpose | Common Everyday / Defensive Tasks |
| :--- | :--- | :--- |
| **OpenSSL** | General-purpose TLS & crypto Swiss-army toolkit | Generate keys and CSRs, inspect X.509 certificate chains and expiry dates, verify TLS 1.3 cipher negotiation, compute SHA-256 digests |
| **GPG (GnuPG)** | OpenPGP implementation for files, email & releases | Encrypt/decrypt files with asymmetric keys, verify detached signatures on downloads, manage Web of Trust keyrings |
| **Certbot** | Automated **ACME** client (e.g., Let's Encrypt) | Automate short-lived X.509 certificate issuance, DNS/HTTP domain validation, and unattended TLS renewals |

---

## CEH v13 AI Perspective

- **Defensive AI Advantages:** AI aids cryptographic asset discovery across massive estates (spotting hard-coded keys, expiring certificates, SHA-1 usage, and ECB mode ahead of **PQC migration**), detects subtle timing/side-channel anomalies in hardware labs, and automates policy validation across TLS gateways.
- **Emerging AI Risks:** Defenders should assume attackers use AI to automate scanning public repositories for misconfigured crypto primitives, craft smarter targeted password-profiling wordlists (reinforcing why **Argon2id + MFA** matter!), and create convincing voice/email impersonations whenever cryptographic sender verification (**S/MIME, PGP, DMARC/DKIM, FIDO2**) is absent.

---

## Defense, Hardening & Detection Engineering

| Layer | Use This (Modern Baseline) | Retire / Block This |
| :--- | :--- | :--- |
| **Symmetric Encryption** | **AES-256-GCM**, **AES-128-GCM**, **ChaCha20-Poly1305** | DES, 3DES, RC4, **ECB mode**, unauthenticated CBC |
| **Key Exchange & Signatures** | **ECDHE**, **Ed25519**, RSA-3072+ (PSS/OAEP), hybrid **ML-KEM** | Static RSA key transport, DH < 2048-bit, RSA-1024 |
| **Hashing & Integrity** | **SHA-256**, **SHA-384**, **SHA-512**, **SHA-3**, **HMAC-SHA256** | **MD5**, **SHA-1** |
| **Password Storage** | **Argon2id** (preferred), bcrypt, scrypt, high-iteration PBKDF2 + unique salt | Plaintext, unsalted MD5/SHA-1, raw fast SHA-256, reversible encryption |
| **Transport & Email** | **TLS 1.3** (or hardened TLS 1.2 + PFS + HSTS), **OCSP Stapling**, SSH Ed25519, S/MIME or PGP | SSLv2/3, TLS 1.0/1.1, unencrypted HTTP/FTP/Telnet |
| **Detection Signals** | Alert on certificate expiration (< 14–30 days), unexpected CA/issuer changes, TLS downgrade attempts, and weak cipher negotiations in load-balancer logs | — |

---

## High-Yield Exam Traps & Quick Distinctions

| Exam Topic | Common Trap vs Correct Answer |
| :--- | :--- |
| **Encryption vs Signing Keys** | *Encrypt:* Recipient's **PUBLIC** key → Decrypt with **PRIVATE**. *Sign:* Sender's **PRIVATE** key → Verify with **PUBLIC**. |
| **Diffie-Hellman Role** | **Key exchange ONLY** — cannot encrypt data or create digital signatures. |
| **AES Block Size** | **Always 128 bits** regardless of key size (128 = 10 rounds, 192 = 12 rounds, 256 = 14 rounds). |
| **ECB Mode** | Leaks patterns because identical plaintext blocks always yield identical ciphertext blocks. |
| **Hash vs HMAC vs KDF** | **Hash** = integrity fingerprint • **HMAC** = keyed integrity + auth • **KDF** (Argon2id/bcrypt) = slow salted password hashing. |
| **Salt vs IV vs Nonce** | **Salt** = per-password uniqueness • **IV** = random block-mode starter (CBC) • **Nonce** = never repeat with same key (CTR/GCM). |
| **Birthday Attack** | Collision complexity drops from `2^n` to **`2^(n/2)`** (why short hashes fail). |
| **Meet-in-the-Middle** | Breaks **2DES** in `2^57` operations instead of `2^112`. |
| **OCSP Stapling** | Web server caches signed CA status and includes it in the TLS handshake — fixes latency and privacy leaks. |
| **PGP vs S/MIME** | **PGP/GPG** = decentralized Web of Trust • **S/MIME** = hierarchical PKI / X.509 CAs. |
| **IPSec AH vs ESP** | **AH** = integrity/auth, **NO encryption** • **ESP** = encryption + integrity/auth. **Tunnel** = entire packet (VPN gateway) • **Transport** = payload only (host-to-host). |
| **Shor vs Grover & PQC** | **Shor** threatens RSA/ECC/DH → migrate to **ML-KEM (Kyber)** & **ML-DSA (Dilithium)**. **Grover** halves symmetric strength → **AES-256** stays strong. |

---

## Practice Check (3 Original 312-50-Style Questions)

### Question 1
An organization encrypts scanned bitmap images using **AES-256** without realizing the library defaulted to **ECB mode**. Analysts can still make out silhouettes of logos and text in the encrypted image. What caused this failure?

- A) AES-256 only uses a 64-bit block size.
- B) ECB encrypts identical plaintext blocks into identical ciphertext blocks, preserving structural patterns.
- C) AES-256 is broken by Grover's algorithm on standard laptops.
- D) The image lacked a password salt.

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: B — ECB preserves patterns.**  
AES always uses a **128-bit** block size. The flaw is **ECB mode**: each block is encrypted independently with the same key, so identical background/logo blocks produce identical ciphertext blocks. Fix: switch to an authenticated mode with a unique nonce such as **AES-GCM** or **ChaCha20-Poly1305**.

</details>

### Question 2
Bob sends Alice a signed software release so Alice can confirm it came from Bob and was not modified in transit (secrecy is not needed). Which key **creates** the digital signature, and which key **verifies** it?

- A) Created with Alice's public key; verified with Bob's private key.
- B) Created with Bob's public key; verified with Bob's private key.
- C) Created with Bob's private key; verified with Bob's public key.
- D) Created with Diffie-Hellman; verified with MD5.

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: C — Bob's private key creates; Bob's public key verifies.**  
A digital signature hashes the release and signs that digest using the **sender's (Bob's) private key**. Anyone holding Bob's **public key** can verify integrity, authenticity, and non-repudiation. (Diffie-Hellman cannot sign, and MD5 is broken.)

</details>

### Question 3
A security architect needs to migrate a TLS gateway away from classic RSA/ECDH key exchange because adversaries may be capturing encrypted traffic today for decryption once large quantum computers mature. Which NIST-standardized **Post-Quantum** algorithm directly addresses key encapsulation?

- A) **ML-KEM** (formerly CRYSTALS-Kyber, FIPS 203).
- B) **SHA-1** (160-bit Merkle-Damgård).
- C) **3DES** (Encrypt-Decrypt-Encrypt).
- D) **ECB-RSA** hybrid padding.

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: A — ML-KEM (FIPS 203).**  
**ML-KEM** (CRYSTALS-Kyber) is NIST's primary post-quantum **Key Encapsulation Mechanism** designed to protect key exchange against Shor's algorithm ("Harvest Now, Decrypt Later"), while **ML-DSA** (Dilithium, FIPS 204) handles post-quantum digital signatures.

</details>

---

## Related Repository Resources

- [⚡ Hashcat Masterclass](../../tools/Hashcat/README.md) — Practical password hash auditing concepts, KDF speeds, and defensive strength testing
- [📖 CEH v13 Curriculum Hub](../README.md) — All 20 modules and phase roadmap
- [🎯 CEH Exam Pattern & 50 Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) — Full blueprint breakdown and mock questions
- [⬅️ Module 19 — Cloud Computing](../Module%2019/README.md)

---

<div align="center">

[⬅️ Previous: Module 19 — Cloud Computing](../Module%2019/README.md) | [📖 CEH Hub](../README.md) | [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) | [Next: Exam Pattern & 50 Practice Questions ➡️](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>
