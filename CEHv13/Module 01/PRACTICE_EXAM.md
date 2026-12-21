<div align="center">

# CEH v13 — Module 01 Practice Exam: Introduction to Ethical Hacking

### Blueprint Domain 1 (6% | ~7 of 125 Questions) • 30 Original Practice Questions

[![Module](https://img.shields.io/badge/Module-01%20of%2020-0078D4?style=for-the-badge)](./README.md)
[![Questions](https://img.shields.io/badge/Practice-30%20MCQs-10b981?style=for-the-badge)](#part-a--20-multiple-choice-questions-q1q20)
[![Blueprint](https://img.shields.io/badge/Blueprint-v5.0%20Domain%201-7c3aed?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

[📘 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🎯 Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **100% original educational practice questions aligned to CEH Exam Blueprint v5.0.**
> No leaked, copyrighted, or verbatim exam items are included. All scenarios are strictly defensive and educational, using documentation-reserved RFC 5737 IPv4 ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`) and reserved example domains.

---

## Exam Instructions

- **Part A (Q1–Q20):** Core multiple-choice knowledge checks.
- **Part B (Q21–Q25):** Practitioner scenario-based questions.
- **Part C (Q26–Q30):** Concept-differentiation questions targeting commonly confused pairs.
- Complete all 30 questions before reviewing the conceptual explanations at the end of this file.

---

## Part A — 20 Multiple-Choice Questions (Q1–Q20)

**Q1.** Before running active vulnerability probes against a client's web portal at `203.0.113.10`, which artifact establishes the legally binding boundary between lawful testing and unauthorized access?
- A) A verbal approval summary recorded in an internal chat channel
- B) A signed Letter of Authorization paired with defined scope and Rules of Engagement (RoE)
- C) A public bug-bounty blog post describing the company's security posture
- D) An internal network diagram shared by a junior system administrator

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Written permission—comprising signed authorization, bounded scope, and agreed engagement rules—forms the legal and operational line separating sanctioned assessment from unlawful access. Informal approvals or internal documentation do not confer legal testing rights.

</details>

**Q2.** In the eight-phase ethical hacking process, which phase directly follows scanning and focuses on interrogating discovered services for accounts, shares, and directory metadata?
- A) Remediation
- B) Reporting
- C) Enumeration
- D) Reconnaissance

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Structured ethical hacking moves sequentially from broad information collection and host discovery into direct service interrogation before analyzing specific flaws. Proper phase sequencing prevents missed assets and ensures accurate vulnerability triage.

</details>

**Q3.** Under the United States Computer Fraud and Abuse Act (CFAA, 18 U.S.C. § 1030), which action violates federal law even when an individual originally holds valid login credentials?
- A) Exceeding authorized access to protected systems outside granted permissions
- B) Reviewing publicly filed annual reports on a regulatory website
- C) Documenting security controls inside an approved sandbox lab
- D) Participating in an employer-mandated tabletop recovery drill

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Modern cybercrime statutes cover both unauthorized entry and exceeding granted privileges on protected systems. Valid credentials protect only actions performed within an organization's explicit authorization boundaries.

</details>

**Q4.** A healthcare clinic operating in the United States must apply administrative, physical, and technical safeguards specifically to protect electronic Protected Health Information (ePHI). Which law governs that mandate?
- A) General Data Protection Regulation (GDPR)
- B) Health Insurance Portability and Accountability Act (HIPAA)
- C) Payment Card Industry Data Security Standard (PCI-DSS)
- D) International Organization for Standardization (ISO) / International Electrotechnical Commission (IEC) 27001

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Sector-specific privacy and security regulations target distinct data classes, such as healthcare records, personal data of residents, or payment card environments. Management frameworks like ISO/IEC 27001 establish overarching management systems rather than healthcare-only mandates.

</details>

**Q5.** A Security Information and Event Management (SIEM) console collects a raw username, IP address `192.0.2.15`, and UTC timestamp. After correlating those fields to confirm an administrator login outside the maintenance window, what has the raw data become?
- A) Unstructured metadata
- B) Information
- C) Symmetric ciphertext
- D) Physical telemetry

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Raw observations lack operational meaning until analysts process and correlate them against baselines or policies. Contextualized records support risk decisions, alerting, and formal incident documentation.

</details>

**Q6.** Which set of safeguards primarily protects **data-in-use** while an application processes sensitive payroll records?
- A) Full-disk encryption and offline immutable tape archives
- B) Transport Layer Security (TLS) 1.3 tunnels and certificate pinning
- C) Memory hardening, least-privilege process isolation, and confidential computing
- D) Email gateway encryption and Domain Name System (DNS) filtering

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Protective controls align with the three data lifecycle states: storage, transmission, and active runtime processing. Memory and execution protections address risks that disk or transport encryption alone cannot cover.

</details>

**Q7.** An attacker modifies an organization's public billing page so legitimate payment amounts are altered silently without disrupting uptime or exposing customer passwords. Which Confidentiality, Integrity, and Availability (CIA) Triad property is primarily violated?
- A) Availability
- B) Confidentiality
- C) Integrity
- D) Non-repudiation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** The CIA Triad separates secrecy, unauthorized alteration, and operational uptime into distinct security properties. Tampering with transaction values harms trustworthiness even when confidentiality and uptime remain intact.

</details>

**Q8.** After a user successfully signs in with a Fast Identity Online 2 (FIDO2) security key, the application checks a Role-Based Access Control (RBAC) policy to confirm whether the account may export audit logs. Which Authentication, Authorization, and Accounting (AAA) component performs that permission check?
- A) Accounting
- B) Authentication
- C) Authorization
- D) Attestation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Access-control workflows divide identity verification, permission enforcement, and activity logging into discrete stages. Policy engines govern resource permissions after identity checks conclude.

</details>

**Q9.** Which security assurance control prevents a sender from credibly denying that they approved a high-value wire transfer after the message was submitted?
- A) Load balancing across redundant data centers
- B) Non-repudiation using asymmetric digital signatures, Public Key Infrastructure (PKI), and Write-Once-Read-Many (WORM) logs
- C) Symmetric disk encryption on the sender's laptop
- D) Network Address Translation (NAT) on the outbound firewall

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Non-repudiation binds an identity cryptographically to a specific action or record so disputes cannot plausibly negate origin or approval. Storage or transport utilities alone do not establish indisputable attribution.

</details>

**Q10.** In the comprehensive attack formula `Attack = Goal + TTP + Vulnerability + Opportunity`, what does the **Opportunity** term represent?
- A) The adversary's financial or ideological motivation
- B) The overarching behavioral tactic selected during planning
- C) Conditions that expose a weakness, such as an unpatched internet-facing service or missing Multi-Factor Authentication (MFA)
- D) The formal incident response escalation tree

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Attack feasibility requires motivation, repeatable methods, an underlying flaw, and accessible exposure conditions. Removing exposure reduces practical risk even when flaws cannot be immediately rewritten.

</details>

**Q11.** A vendor's signed software update package is compromised prior to shipment, pushing backdoored code into thousands of customer environments. Which cyber attack classification best fits this scenario?
- A) Close-in attack
- B) Passive attack
- C) Distribution (supply chain) attack
- D) Physical eavesdropping

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Supply-chain or distribution attacks compromise trusted upstream artifacts before end users receive them. Their blast radius spans every downstream environment trusting the vendor's distribution channel.

</details>

**Q12.** Within Defensive Information Warfare (IW), which stage focuses on maintaining playbooks, backup readiness, and contingency plans before an incident escalates?
- A) Deterrence
- B) Emergency preparedness
- C) Detection
- D) Prevention

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Defensive information warfare coordinates proactive hardening, deterrence, monitoring, preparedness, response, and recovery. Advance playbooks and validated backups shorten containment and restoration windows.

</details>

**Q13.** An independent researcher probes an organization's public portal without written consent, locates a flaw, and privately offers to disclose details without causing outages. How is this actor classified?
- A) White Hat hacker
- B) Gray Hat hacker
- C) Purple Team facilitator
- D) Script Kiddie

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Intent does not override missing consent in ethical hacking taxonomy or law. Unsolicited testing remains unauthorized regardless of whether an actor avoids destructive harm.

</details>

**Q14.** Which security team model pairs offensive simulation specialists directly with defensive engineers in real time so detection rules improve immediately after each exercise?
- A) Black Box auditing
- B) Purple Team
- C) External compliance board
- D) Corporate espionage unit

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Collaborative security operations shorten the feedback loop between adversary simulation and defensive tuning. Tight integration converts test findings rapidly into validated monitoring and hardening controls.

</details>

**Q15.** A development lead wants maximum vulnerability coverage on a tight two-week schedule and supplies assessors with source code, configuration exports, and architecture diagrams. Which penetration testing model matches this setup?
- A) Black Box testing
- B) Gray Box testing
- C) White Box testing
- D) Blind perimeter testing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Prior-knowledge models trade external realism against inspection depth and schedule efficiency. Full-knowledge assessments maximize flaw coverage when internal visibility is provided up front.

</details>

**Q16.** Why does the seven-stage Lockheed Martin Cyber Kill Chain give defenders an asymmetric advantage against linear external intrusions?
- A) Attackers can skip straight to the final objective without triggering any network traffic
- B) Disrupting any single stage prevents the intrusion from reaching its intended objective
- C) It guarantees zero false positives across all endpoint alerts
- D) It removes the need for backup and recovery planning

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Sequential intrusion models highlight dependencies linking early preparation through final impact. Interrupting any required link halts progression toward the adversary's objective.

</details>

**Q17.** How does Paul Pols' Unified Kill Chain (UKC) expand beyond perimeter-focused linear intrusion models?
- A) It limits analysis strictly to physical badge cloning
- B) It organizes 18 stages across three phases—Infiltration, Propagation, and Action—to cover internal movement and assumed-breach scenarios
- C) It replaces all technical risk assessments with qualitative surveys
- D) It evaluates only cryptographic key lengths

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Unified intrusion models combine perimeter entry with post-entry lateral movement and impact phases. Modeling internal propagation addresses assumed-breach realities missed by perimeter-only views.

</details>

**Q18.** Compared with version 1.1, which overarching core function did the National Institute of Standards and Technology (NIST) Cybersecurity Framework (CSF) 2.0 add at the center of the lifecycle?
- A) Recover
- B) Respond
- C) Govern
- D) Detect

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Updated enterprise risk frameworks elevate strategic oversight, policies, and supply-chain accountability across all operational functions. Embedding governance unifies technical execution with executive risk appetite.

</details>

**Q19.** An e-commerce server has an Asset Value (AV) of \$160,000, an Exposure Factor (EF) of `25%` per incident, and an Annualized Rate of Occurrence (ARO) of `0.5`. Using quantitative risk formulas (`SLE = AV × EF` and `ALE = SLE × ARO`), which pair of figures accurately states the Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE)?
- A) SLE \$40,000; ALE \$20,000
- B) SLE \$40,000; ALE \$80,000
- C) SLE \$80,000; ALE \$40,000
- D) SLE \$20,000; ALE \$10,000

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Quantitative loss analysis scales asset value by incident exposure percentage to estimate single-event impact, then multiplies by expected annual frequency for yearly exposure. Keeping those steps distinct prevents over- or under-allocating defensive budgets.

</details>

**Q20.** Which combination of Cyber Threat Intelligence (CTI) standards matches a standardized JSON data schema with its HTTPS transport protocol for automated exchange?
- A) Structured Threat Information Expression (STIX) for schema and Trusted Automated Exchange of Indicator Information (TAXII) for transport
- B) Common Vulnerabilities and Exposures (CVE) for schema and File Transfer Protocol (FTP) for transport
- C) ISO/IEC 27001 for schema and Simple Mail Transfer Protocol (SMTP) for transport
- D) Malware Information Sharing Platform (MISP) for transport and Hypertext Transfer Protocol (HTTP) for schema

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Interoperable threat-intelligence ecosystems separate structured content representation from encrypted transport mechanics. Combining standardized schemas with dedicated exchange protocols enables repeatable machine-to-machine sharing.

</details>

---

## Part B — 5 Scenario-Based Questions (Q21–Q25)

**Q21.** A contracted assessment team holds written RoE authorizing tests strictly against `203.0.113.0/24` during overnight maintenance hours. While reviewing routed responses, an engineer spots an unlisted internal payroll host at `198.51.100.18`. What is the correct immediate action?
- A) Run a low-rate scan against `198.51.100.18` to confirm ownership before notifying the client
- B) Halt interaction with `198.51.100.18` and escalate the scope discrepancy to the client sponsor in writing
- C) Verify whether the payroll host uses default credentials during the same maintenance window
- D) Include `198.51.100.18` in the exploit phase to demonstrate full blast radius

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Discovering unlisted systems during an engagement requires immediate restraint and formal written clarification from the sponsor. Sending active probes outside agreed boundaries violates engagement governance regardless of good intent.

</details>

**Q22.** A database asset has an AV of \$250,000, an EF of `20%`, and a baseline ARO of `0.4` events per year. A proposed control lowers the ARO to `0.1` events per year. Two vendors quote annual subscriptions of \$12,000 and \$22,000 respectively for the same risk reduction. Which decision aligns with quantitative cost-benefit guidance?
- A) Purchase the \$22,000 control because higher spend always delivers stronger security
- B) Purchase the \$12,000 control because its annual cost is below the \$15,000 annualized risk reduction
- C) Reject both options because any control exceeding \$5,000 is automatically uneconomical
- D) Purchase both controls simultaneously to double the Exposure Factor

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Cost-benefit analysis compares annual safeguard expenditure directly against the reduction in annualized loss expectancy produced by lowering frequency or exposure. Controls costing more than the risk reduction they deliver are financially unjustified unless mandated otherwise.

</details>

**Q23.** An executive board wants an unbiased measurement of whether its Blue Team can detect, triage, and contain a realistic adversary without receiving advance notice—and also wants the external assessment team kept unaware of internal defensive tooling layouts. Which engagement structure meets that objective?
- A) Announced White Box code review
- B) Automated vulnerability compliance scan
- C) Double-blind penetration test
- D) Internal self-audit checklist

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Notice policies dictate whether defenders and testers have prior awareness of internal layouts and exercise timing. Restricting knowledge on both sides tests authentic detection, escalation, and response readiness.

</details>

**Q24.** An incident response analyst maps a series of intrusions where a previously tracked actor reuses hosting infrastructure around `192.0.2.77` against a new financial victim. Which analytic model explicitly links Adversary, Capability, Infrastructure, and Victim as four vertices to support campaign pivoting?
- A) Open Systems Interconnection (OSI) reference model
- B) Diamond Model of Intrusion Analysis
- C) Quantitative risk matrix
- D) Bell-LaPadula confidentiality model

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Graph-based intrusion models connect core event elements—actor, capability, infrastructure, and target—to support relational pivoting across campaigns. Analysts cluster incidents using shared infrastructure or methods rather than relying solely on linear timelines.

</details>

**Q25.** During an authorized security review, an analyst plans to use a Large Language Model (LLM) assistant to summarize client findings and draft remediation notes. Which practice best aligns with responsible Artificial Intelligence (AI) security governance?
- A) Paste raw signed RoE contracts and unredacted secrets into a public chatbot for rapid editing
- B) Apply AI-generated production configuration changes directly without staging review
- C) Validate AI outputs against primary evidence, avoid exposing confidential scope data to unapproved external models, and test changes in staging first
- D) Delegate legal scope approval decisions entirely to automated AI reasoning

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** AI assistants accelerate triage and synthesis but introduce hallucination and confidentiality-leakage risks. Human validation, data minimization, and staged verification preserve accountability and engagement safety.

</details>

---

## Part C — 5 Concept-Differentiation Questions (Q26–Q30)

**Q26.** Which pairing correctly separates **Authentication (AuthN)** from **Authorization (AuthZ)**?
- A) AuthN tracks historical actions in logs; AuthZ encrypts network packets in transit
- B) AuthN verifies claimed identity; AuthZ determines permitted resources and actions
- C) AuthN assigns firewall rules; AuthZ confirms passwords cannot be denied later
- D) AuthN eliminates system downtime; AuthZ checks cryptographic message digests

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Identity verification proves who initiated a request, while permission enforcement bounds what that identity may access or change. Treating those stages as interchangeable leads to access-control design errors.

</details>

**Q27.** How do Common Vulnerabilities and Exposures (CVE), Common Weakness Enumeration (CWE), and Common Vulnerability Scoring System (CVSS) differ, and what distinguishes CVSS v4.0 from CVSS v3.1?
- A) CVE assigns the `0.0–10.0` numeric rating, CWE names individual products, and CVSS replaces Threat with a single static tier
- B) CVE uniquely identifies a known flaw, CWE catalogs underlying weakness classes, and CVSS scores severity; CVSS v4.0 introduces Threat and Supplemental metric groups beyond Base and Environmental
- C) All three terms are interchangeable synonyms issued solely for hardware firewalls
- D) CWE stores patch download URLs, CVE measures annual financial loss, and CVSS v4.0 removes Base scoring entirely

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Vulnerability ecosystems distinguish unique flaw identifiers, underlying weakness families, and numerical severity scoring frameworks. Newer scoring revisions incorporate exploit-maturity context and supplemental operational factors alongside base impact.

</details>

**Q28.** An organization purchases a cyber insurance policy to cover breach-notification expenses and downtime payouts rather than removing the underlying system. Which risk treatment option is being applied, and how does it differ from mitigation?
- A) Transfer shifts financial impact to a third party, whereas mitigation deploys controls to lower likelihood or impact
- B) Avoidance reduces password lengths, whereas transfer eliminates all regulatory obligations
- C) Mitigation buys insurance policies, whereas acceptance deploys Multi-Factor Authentication (MFA)
- D) Transfer permanently patches software flaws, whereas mitigation defers every fix without documentation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Risk treatment balances removing exposure, lowering likelihood or impact, shifting financial consequences, and formally retaining residual exposure. Insurance redistributes financial loss without reducing the technical probability of compromise.

</details>

**Q29.** A SOC manager requests machine-readable file hashes and IP addresses for automated firewall blocking, while a security architect asks for adversary Tactics, Techniques, and Procedures (TTPs) to refine defensive playbooks. Which CTI tiers satisfy those two requests respectively?
- A) Strategic CTI for firewall feeds; Operational CTI for board budgets
- B) Technical CTI for atomic Indicators of Compromise (IOCs); Tactical CTI for TTPs and playbooks
- C) Tactical CTI for raw packet captures; Technical CTI for geopolitical forecasts
- D) Operational CTI for automated blocking; Strategic CTI for file hash matching

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Threat intelligence tiers serve distinct operational horizons and consumer roles, from executive leadership to automated controls. Atomic observable indicators feed inline enforcement, whereas behavioral patterns inform architecture and playbooks.

</details>

**Q30.** Which statement accurately distinguishes **Defense-in-Depth** from **Zero Trust Architecture (ZTA)**?
- A) Defense-in-Depth trusts all internal subnets automatically, whereas ZTA removes encryption from internal links
- B) Defense-in-Depth layers independent protective controls so single failures do not expose critical assets, whereas ZTA continuously verifies and authorizes every request regardless of network location
- C) ZTA relies strictly on a single perimeter firewall, whereas Defense-in-Depth disables logging inside corporate offices
- D) Both frameworks prohibit role-based permissions inside cloud environments

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Layered defense minimizes single points of failure across independent controls, while zero-trust principles eliminate implicit location-based trust. Combining both approaches pairs structural resilience with continuous per-request verification.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

[← Previous: CEH v13 Hub](../README.md) • [📘 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [Next: Module 02 Practice Exam →](../Module%2002/PRACTICE_EXAM.md)

</div>
