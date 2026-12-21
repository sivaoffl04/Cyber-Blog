<div align="center">

# ⭐ CEH v13 — Module 20: Important & Commonly Tested Questions
### Cryptography • High-Yield Blueprint Concepts • Exam Traps • Quick Checklist

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 9 — Cryptography (`6 / 125 questions` • `4.8%` • Compact Priority)**. Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **Encrypt vs. Sign** | **Encrypt** = receiver's **PUBLIC** key • **Sign** = sender's **PRIVATE** key |
| **AES Details** | `128`-bit block • keys `128/192/256` (`10/12/14` rounds) • use **`AES-256-GCM`** (AEAD) |
| **Insecure Mode** | **`ECB`** leaks identical plaintext block patterns! |
| **ECC vs. RSA** | **`256`-bit ECC ≈ `3072`-bit RSA** |
| **Broken Hashes** | **`MD5` (`128`-bit)** and **`SHA-1` (`160`-bit)** — never use for security |
| **Password Hashing** | **`Argon2id`**, `bcrypt`, `scrypt`, `PBKDF2` (**+ unique random salt!**) |
| **PKI Trust Chain** | **Root CA** (offline!) → Intermediate CA → Leaf **X.509 v3** cert |
| **Revocation** | **CRL** (list) • **OCSP** (live query) • **OCSP Stapling** (*fastest & private!*) |
| **IPsec AH vs. ESP** | **AH** = auth only (NO encryption!) • **ESP** = **encryption** + auth |
| **PGP/GPG vs. S/MIME** | **Web of Trust** (decentralized) vs. **CA hierarchy** |
| **Post-Quantum (PQC)** | **ML-KEM (Kyber)** & **ML-DSA (Dilithium)** • **Shor's** (RSA/ECC) vs **Grover's** (AES) |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **Which keys achieve BOTH confidentiality and digital signature?**  
   Encrypt with **receiver's PUBLIC key**; sign the hash with **sender's PRIVATE key**.
2. **Why is AES-ECB insecure?**  
   Identical plaintext blocks produce identical ciphertext blocks, leaking recognizable data patterns.
3. **Why is `AES-256-GCM` preferred over CBC?**  
   GCM is an **AEAD** mode providing both fast confidentiality *and* built-in authentication/integrity.
4. **Which hash algorithm should store passwords?**  
   **`Argon2id`** (memory-hard, slow, unique random salt per user)—*never* MD5, SHA-1, or fast unsalted SHA-256.
5. **What is the core difference between Encryption, Hashing, and Encoding?**  
   Encryption is reversible *with a key*; hashing is *one-way*; encoding (Base64) has *no secret key*.
6. **Why does TLS 1.3 use hybrid encryption?**  
   Asymmetric crypto agrees on ephemeral session keys (**PFS**); symmetric crypto encrypts bulk data fast.
7. **Compare CRL, OCSP, and OCSP Stapling.**  
   CRL downloads lists; OCSP queries CAs live; **OCSP Stapling** attaches cached CA-signed status right on the server.
8. **Why does IPsec need ESP instead of AH for VPN privacy?**  
   **AH** provides integrity/auth only with **no encryption**; **ESP** provides encryption + auth.
9. **What is the Birthday Attack against hashes?**  
   Finds two colliding inputs in roughly $2^{n/2}$ attempts rather than $2^n$.
10. **Why did Double-DES fail to reach `112`-bit strength?**  
    **Meet-in-the-Middle** cuts effective strength down to roughly `2^57`.
11. **How does PGP/GPG trust differ from S/MIME?**  
    PGP/GPG uses decentralized **Web of Trust**; S/MIME uses hierarchical **Certificate Authorities**.
12. **How do Shor's and Grover's quantum algorithms differ?**  
    **Shor's** breaks RSA/ECC (requiring **ML-KEM / ML-DSA**); **Grover's** halves symmetric strength (keep **`AES-256`**!).

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Reversing Encrypt vs. Sign keys | Encrypt = **Receiver PUBLIC**; Sign = **Sender PRIVATE** |
| Treating Base64 as encryption | Base64 is **unkeyed encoding** (zero secrecy) |
| Picking fast SHA-256 for passwords | Use slow, salted **`Argon2id`** |
| Picking IPsec `AH` for encrypted VPNs | **`ESP`** encrypts; `AH` does NOT |
| Picking `AES-ECB` for data protection | Always use **`AES-256-GCM`** |

---

## 4. Must-Memorize Quick Checklist

- [ ] **Goals:** Confidentiality • Integrity • Authentication • Non-Repudiation
- [ ] **Symmetric:** `AES-256-GCM`, `ChaCha20` • Avoid `DES/3DES/RC4/ECB`
- [ ] **Asymmetric:** `RSA (3072+)`, `ECC (256)`, `Ed25519`, `ECDH` • **PQC:** `ML-KEM`, `ML-DSA`
- [ ] **PKI & TLS:** Offline Root CA • `X.509 v3` • `OCSP Stapling` • `TLS 1.3` (PFS)

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
