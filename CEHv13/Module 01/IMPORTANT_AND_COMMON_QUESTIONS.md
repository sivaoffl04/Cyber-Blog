<div align="center">

# CEH v13 — Module 01: Important & Commonly Tested Questions

### Introduction to Ethical Hacking • Blueprint v5.0 Domain 1 High-Yield Review

[![Module](https://img.shields.io/badge/Module-01%20of%2020-0078D4?style=for-the-badge)](./README.md)
[![Practice Exam](https://img.shields.io/badge/Practice-30--Q%20Exam-10b981?style=for-the-badge)](./PRACTICE_EXAM.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-v5.0%20Domain%201-7c3aed?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

[📘 Module Notes](./README.md) • [📝 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🎯 Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Curriculum Alignment Notice:** Items below represent **commonly tested curriculum concepts & high-yield important questions aligned to CEH Exam Blueprint v5.0**. They are original educational study notes—not verbatim exam items or leaked dumps.

> [!IMPORTANT]
> **Blueprint v5.0 Weight Box — Module 01 (`Introduction to Ethical Hacking`)**
> - **Domain 1:** `7 / 125 questions (5.6% / ~6% rounded)` | **Compact Priority**
> - Focus on rapid, accurate recall of authorization boundaries, core security models, risk formulas, vulnerability standards, and threat-intelligence tiers.

---

## 1. High-Yield Facts & Definitions Table

| Concept / Term | Crisp Definition | Key Exam Signal |
| :--- | :--- | :--- |
| **Written Authorization & RoE** | Signed permission defining scope, windows, exclusions, and escalation | Legal line separating lawful assessment from unauthorized access |
| **8-Phase Ethical Hacking Process** | Recon → Scanning → Enumeration → Vuln Analysis → Exploitation → Post-Exploitation → Reporting → Remediation | Enumeration follows scanning to query accounts/shares/metadata |
| **Data States** | Data-at-Rest, Data-in-Transit, Data-in-Use | Controls match lifecycle state (storage, network, runtime memory) |
| **CIA Triad** | Confidentiality, Integrity, Availability | Core data properties preserved by controls |
| **AAA Model** | Authentication, Authorization, Accounting | Access-transaction flow (who, what, audit record) |
| **Non-Repudiation** | Proof binding an identity to an action so it cannot be denied | Asymmetric digital signatures, PKI, WORM logs |
| **Attack Formula** | `Attack = Goal + TTP + Vulnerability + Opportunity` | Opportunity reflects exposed, unmitigated conditions |
| **Gray Hat Hacker** | Probes targets without permission, regardless of benevolent intent | Still unauthorized and illegal without written consent |
| **Red / Blue / Purple Teams** | Offense / Defense / Collaborative real-time tuning | Purple bridges simulation directly into detections |
| **Cyber Kill Chain vs. UKC** | 7 sequential external stages vs. 18 stages across 3 phases | UKC covers internal lateral propagation and assumed breach |
| **NIST CSF 2.0** | Adds **Govern** as overarching core function | Strategy, policy, and supply-chain oversight |
| **Diamond Model** | Four vertices: Adversary, Capability, Infrastructure, Victim | Pivots relationships across intrusion campaigns |
| **Quantitative Risk Formulas** | `SLE = AV × EF`; `ALE = SLE × ARO` | Justify safeguard only if annual cost < annualized risk reduction |
| **STIX / TAXII / MISP** | JSON CTI schema / HTTPS transport / open-source sharing platform | Automated machine-readable IOC exchange |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

**1. What is the single boundary separating ethical hacking from illegal activity?**
Written permission—a signed Letter of Authorization, bounded scope, and Rules of Engagement (RoE)—draws the legal line. On the exam, "good intent," responsible disclosure, or low-rate probes never substitute for prior consent.

**2. How do the CIA Triad, AAA Model, and Non-Repudiation fit together?**
CIA defines *what* security protects (secrecy, tamper resistance, uptime), while AAA governs *each access request* (identity check, permission check, audit trail). Non-repudiation adds cryptographic accountability so an actor cannot plausibly deny signing or sending a transaction.

**3. What separates Authentication (AuthN) from Authorization (AuthZ)?**
AuthN verifies *who* a user or service is (passwords, FIDO2, biometrics), whereas AuthZ decides *what* that identity may do (RBAC, least privilege). Exam distractors routinely swap these two steps.

**4. Why do analysts protect Data-at-Rest, Data-in-Transit, and Data-in-Use separately?**
Each lifecycle state faces different exposure paths: storage encryption protects disks, TLS/VPN shields network links, and memory hardening/confidential computing guards active runtime processing. Leaving one state unprotected creates a blind spot.

**5. When is Gray Hat activity legally acceptable?**
Never without prior written authorization. Statutes such as the Computer Fraud and Abuse Act (CFAA) prohibit unauthorized access or exceeding authorized access regardless of non-destructive intent.

**6. How do Black Box, Gray Box, and White Box tests differ in trade-offs?**
Black Box maximizes external realism with zero internal context, White Box delivers deepest flaw coverage using source code and diagrams, and Gray Box balances both with partial privileges. Scenario questions match testing models directly to client goals and timelines.

**7. How does the Cyber Kill Chain compare with the Diamond Model and Unified Kill Chain?**
The Cyber Kill Chain models linear external intrusions where breaking any stage stops progression, while the Unified Kill Chain extends that view internally across Infiltration, Propagation, and Action. The Diamond Model instead maps four-vertex event relationships for campaign pivoting.

**8. What major change distinguishes NIST CSF 2.0 from CSF 1.1?**
NIST CSF 2.0 adds **Govern** at the center to emphasize enterprise risk appetite, policy, roles, and supply-chain oversight across every other function.

**9. How are Asset Value, EF, SLE, ARO, and ALE used in safeguard decisions?**
Multiply Asset Value by Exposure Factor to compute Single Loss Expectancy (`SLE`), then multiply by Annualized Rate of Occurrence (`ARO`) to get Annualized Loss Expectancy (`ALE`). A control is cost-effective when its annual price is less than the annualized loss reduction it achieves.

**10. How do CVE, CWE, and CVSS differ, and what did CVSS v4.0 update?**
CVE assigns a unique ID to a specific publicly disclosed flaw, CWE categorizes the underlying weakness class, and CVSS supplies the `0.0–10.0` severity score. CVSS v4.0 adds **Threat** (replacing Temporal) and **Supplemental** metric groups alongside Base and Environmental context.

**11. What distinguishes Tactical CTI from Technical CTI, and how are STIX/TAXII used?**
Tactical CTI describes adversary TTPs for architects and playbooks, whereas Technical CTI delivers atomic Indicators of Compromise (IOCs) such as hashes and IPs for automated blocking. STIX formats that intelligence in JSON and TAXII transports it over HTTPS.

**12. How does CEH v13 frame AI in ethical hacking and defense?**
AI serves as a force multiplier for recon synthesis, anomaly detection, alert summarization, and code review—not a replacement for human accountability. Practitioners must verify AI outputs against primary evidence and keep sensitive RoE or client data out of unapproved external models.

---

## 3. Top 5 Common Exam Traps

| Mistake | Correct Fact |
| :--- | :--- |
| Treating non-malicious Gray Hat probing as lawful | Without written permission, Gray Hat testing remains unauthorized |
| Confusing Integrity (tamper detection) with Authentication (identity proof) | Hashing/FIM protect Integrity; credentials/FIDO2 verify identity |
| Labeling cyber insurance as risk mitigation | Insurance is **risk transfer** (financial impact shift), not technical reduction |
| Saying CVE assigns the `0.0–10.0` numeric severity score | **CVSS** assigns the score; **CVE** is only the unique flaw identifier |
| Reversing Tactical CTI and Technical CTI | **Tactical = TTPs**; **Technical = IOCs** (hashes, IPs, domains) |

---

## 4. Must-Memorize Quick Checklist

- **Core Formulas:**
  - `Attack = Goal + TTP + Vulnerability + Opportunity`
  - `Risk = Threat × Vulnerability × Impact`
  - `SLE = AV × EF` | `ALE = SLE × ARO`
  - Safeguard rule: `ALE before − ALE after > Annual Safeguard Cost`
- **CVSS Ranges:** None `0.0` | Low `0.1–3.9` | Medium `4.0–6.9` | High `7.0–8.9` | Critical `9.0–10.0`
- **Key Laws & Frameworks:** CFAA (18 U.S.C. § 1030), CMA (1990), GDPR, HIPAA, PCI-DSS, ISO/IEC 27001, IT Act (2000), NIST CSF 2.0 (`Govern`)
- **Acronyms:** RoE, CIA, AAA, RBAC/ABAC, WORM, CTI, IOC, TTP, STIX, TAXII, MISP, ZTA, UKC, UEBA, SOAR, ePHI

---

<div align="center">

[📘 Module Notes](./README.md) • [📝 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)

</div>
