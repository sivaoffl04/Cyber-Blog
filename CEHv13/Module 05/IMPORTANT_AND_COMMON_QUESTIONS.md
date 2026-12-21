# CEH v13 — Module 05: Important and Commonly Tested Questions

[Module 05 Notes](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH Hub](../README.md) • [Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

> **Blueprint v5.0 Scope:** Module 05 (*Vulnerability Analysis*) maps to **Domain 3: System Hacking Phases and Attack Techniques** — **`19 / 125 questions (15.2% / ~15% rounded)` | HIGH Priority** (shared across Modules 05–07). All material is strictly conceptual and defensive.

---

## High-Yield Facts Table

| Topic | Key Exam Distinction / Fact |
| :--- | :--- |
| **VA vs. PT** | VA = broad automated discovery without active exploitation; PT = deeper authorized validation of business impact |
| **4-Phase Lifecycle** | Pre-Assessment (scope & asset criticality) → Assessment → Post-Assessment & Prioritization → Remediation & Retest |
| **Credentialed vs. Unauthenticated** | Credentialed uses read-only access for lower noise and fewer false alarms; unauthenticated checks external banners only |
| **Tree-Based vs. Inference-Based** | Tree-based follows rigid fixed branches; inference-based adapts dynamically from earlier probe results |
| **CVE / CWE / CPE** | CVE = single specific flaw; CWE = weakness category; CPE = standardized software/OS/hardware naming |
| **NVD / CISA KEV / EPSS** | NVD = enriched scores & metadata; KEV = confirmed active exploitation; EPSS = 30-day exploitation probability |
| **CVSS v3.1 & v4.0** | Score bands: None (`0.0`), Low (`0.1–3.9`), Medium (`4.0–6.9`), High (`7.0–8.9`), Critical (`9.0–10.0`) |
| **CVSS v4.0 Updates** | Metric groups: Base, Threat (replaces Temporal), Environmental, Supplemental (non-scoring context) |
| **Accuracy Matrix** | TP = real flaw flagged; TN = clean host clean; FP (Type I) = false alarm; FN (Type II) = missed real flaw (highest risk) |
| **Core Scanners** | Nessus (NASL plugins), OpenVAS (NVT feeds), Qualys (cloud SaaS agents), Trivy (containers, repos, IaC) |

---

## 12 Important and Commonly Tested Questions

1. **How does a Vulnerability Assessment differ from a Penetration Test?**
   A Vulnerability Assessment aims for broad, repeatable discovery and prioritization without actively exploiting flaws. A Penetration Test performs authorized validation to prove how weaknesses combine into real business impact.

2. **Why is the Pre-Assessment phase mandatory before scanning?**
   It establishes written authorization, target scope, blackout windows, and asset criticality ratings. Without it, teams risk disrupting fragile systems or overlooking high-value assets.

3. **Why does a Remediation phase always require a retest scan?**
   Closing a ticket does not prove a fix succeeded in production or prevented regressions. A verification scan provides objective confirmation that exposure is gone.

4. **Why do credentialed scans produce fewer false alarms than unauthenticated scans?**
   Credentialed scans read actual installed package versions and local settings using least-privilege access. Unauthenticated scans infer status from external banners, missing vendor-backported patches.

5. **When should defenders choose passive scanning over active scanning?**
   Passive monitoring suits fragile Operational Technology (OT), legacy, or safety-critical hosts where probes could cause instability. It inspects mirrored traffic with zero network disruption.

6. **What distinguishes an inference-based scanner from a tree-based scanner?**
   An inference-based scanner adjusts upcoming checks dynamically based on what earlier responses reveal. A tree-based scanner executes a fixed, predetermined decision tree.

7. **How do CVE, CWE, and CPE work together?**
   CVE uniquely names one disclosed vulnerability, CWE classifies the underlying coding or design weakness type, and CPE standardizes affected product names and versions. Together they enable automated lookup across tools.

8. **What extra value do NVD, CISA KEV, and EPSS add beyond raw CVE records?**
   NVD enriches records with standardized severity metrics and references, KEV highlights verified active exploitation, and EPSS estimates 30-day exploitation probability. Combining them prevents teams from prioritizing purely by static severity.

9. **What changed between CVSS v3.1 and CVSS v4.0?**
   CVSS v4.0 renames the Temporal group to Threat, refines user-interaction and attack-requirement concepts, separates vulnerable versus subsequent system impact, and adds non-scoring Supplemental context. The `0.0–10.0` qualitative severity bands remain consistent.

10. **Why is CVSS alone insufficient to schedule patching Service Level Agreements (SLAs)?**
    CVSS measures technical severity, not internet exposure, asset criticality, or active attacker interest. Mature triage pairs severity with exposure, EPSS likelihood, and KEV status.

11. **Why is a False Negative worse than a False Positive?**
    A False Positive wastes analyst verification time on a harmless system. A False Negative hides an actual exploitable weakness behind an apparent clean report.

12. **How do Nessus, OpenVAS, Qualys, and Trivy fit into a modern stack?**
    Nessus and OpenVAS cover enterprise network and host assessments using NASL plugins and NVT feeds respectively. Qualys emphasizes cloud-managed SaaS agent coverage, while Trivy scans container images, code repositories, and Infrastructure as Code.

---

## Top 5 Common Exam Traps

- **Credentialed noise myth:** Exams often imply authenticated scans are louder—in reality, they generate *less* network traffic and fewer false positives than unauthenticated banner scans.
- **False Positive vs. False Negative:** False Positive is annoying triage noise; **False Negative (Type II)** is the critical silent blind spot.
- **CVSS v4.0 naming:** Look for **Threat** (not Temporal) and remember Supplemental metrics add context **without changing the numeric score**.
- **Severity equals risk fallacy:** An exposed moderate flaw under active exploitation outranks an isolated critical flaw with no exploit activity.
- **Scanner terminology swap:** Keep **NASL** paired with **Nessus** and **NVT** paired with **OpenVAS / Greenbone**.

---

## Must-Memorize Quick Checklist

- [ ] VA (breadth, no exploitation) vs. PT (depth, authorized validation)
- [ ] 4-phase lifecycle order including mandatory Pre-Assessment and Retest
- [ ] Credentialed vs. unauthenticated & active vs. passive trade-offs
- [ ] Inference-based (dynamic) vs. tree-based (rigid) scanner logic
- [ ] Distinct roles of CVE, CWE, CPE, NVD, CISA KEV, and EPSS
- [ ] CVSS severity bands (`0.0–10.0`) and v4.0 metric group updates
- [ ] Confusion matrix definitions (`TP`, `TN`, `FP`, `FN`)
- [ ] Primary fit of Nessus, OpenVAS, Qualys, and Trivy

---

<div align="center">

[Module 05 Notes](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH Hub](../README.md) • [Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>
