# CEH v13 — Module 05: Vulnerability Analysis Practice Exam

[Module 05 Notes](./README.md) • [Important Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [CEH Hub](../README.md) • [Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

> Original educational practice questions mapped to **Blueprint v5.0 — Domain 3: System Hacking Phases and Attack Techniques** (`19 / 125 questions`, `15.2%` / ~`15%`, shared across Modules 05–07). Attempt all 30 items before reviewing the conceptual guide at the end.

---

## Part A — Multiple-Choice Questions (Q1–Q20)

**Q1.** What is the primary objective of a Vulnerability Assessment (VA) compared with Penetration Testing (PT)?
- A) Safely chain weaknesses to demonstrate business impact
- B) Broadly identify, classify, and prioritize known weaknesses without active exploitation
- C) Maintain covert long-term access across reboot cycles
- D) Replace patch management and secure configuration baselines

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Vulnerability Assessments focus on broad, repeatable identification and ranking of known flaws without active exploitation. Penetration Testing validates real-world business impact through authorized, controlled chaining of weaknesses.

</details>

**Q2.** In standard risk management terminology, risk arises from the interaction of which three core elements?
- A) Bandwidth, latency, and uptime
- B) Threat, vulnerability, and asset value
- C) Encryption, hashing, and authentication
- D) Compliance, auditing, and retention

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Risk reflects the likelihood and impact of a threat exercising a vulnerability against an asset of value. Controls aim to reduce one or more of these factors to an acceptable level.

</details>

**Q3.** Which activity belongs firmly in the pre-assessment phase of the Vulnerability Assessment lifecycle?
- A) Applying vendor patches to production servers
- B) Running aggressive checks against unmapped segments
- C) Defining scope, written authorization, blackout windows, and asset criticality
- D) Deleting raw scan logs after ticket creation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Pre-assessment establishes governance boundaries—scope, written permission, asset importance, and timing windows—before active collection begins. Skipping preparation risks service disruption and missed critical systems.

</details>

**Q4.** After remediation tickets are marked complete, why must teams execute a verification retest scan?
- A) To double the volume of archived reports
- B) To confirm fixes actually eliminated exposure without introducing regressions
- C) To permanently disable Intrusion Detection System (IDS) monitoring
- D) To convert every weakness into a zero-day advisory

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Closing tickets without verification assumes remediation succeeded completely and caused no regressions. Rescanning confirms the flaw is resolved in the live environment.

</details>

**Q5.** An organization deploys a cloud storage bucket with public read access due to an overlooked permission toggle. Which vulnerability root cause best describes this flaw?
- A) Memory-safety buffer overflow
- B) Security misconfiguration
- C) Unpatched kernel module
- D) Undisclosed zero-day flaw

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Misconfigurations stem from insecure deployment settings, excessive permissions, or disabled defaults rather than missing vendor code patches. Automated posture checks and hardening baselines address this category.

</details>

**Q6.** How does an authenticated (credentialed) scan typically compare with an unauthenticated network scan?
- A) Generates more network noise and more false alarms
- B) Cannot inspect local patch states or configuration compliance
- C) Uses read-only access to produce higher accuracy with lower network overhead
- D) Requires disabling encryption on every endpoint

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Authenticated scans query local package managers and settings directly using least-privilege credentials, cutting network noise and reducing guesswork. Unauthenticated scans rely on external banners and miss internal state.

</details>

**Q7.** Which observation model is safest for gaining continuous visibility into fragile Operational Technology (OT) networks without sending live probes?
- A) Aggressive active scanning
- B) Unauthenticated brute-force probing
- C) Passive traffic monitoring on mirrored network spans
- D) External perimeter disruption testing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Passive monitoring analyzes mirrored traffic or telemetry without injecting probes onto delicate devices. It preserves operational safety on legacy OT and safety-critical systems.

</details>

**Q8.** Why do enterprises favor agent-based vulnerability scanning for remote employee laptops?
- A) Agents operate only inside isolated on-premises server racks
- B) Agents evaluate host posture even when devices roam outside the corporate network
- C) Agents eliminate the need for operating system patches
- D) Agents replace Identity and Access Management (IAM) controls

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Endpoint agents assess posture locally regardless of Virtual Private Network (VPN) connectivity or office location. This fills blind spots created by remote work and ephemeral workloads.

</details>

**Q9.** Which scanner logic dynamically alters its subsequent test sequence based on responses discovered earlier in the same scan?
- A) Tree-based scanner
- B) Inference-based scanner
- C) Static baseline spreadsheet
- D) Manual banner checklist

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Inference-based engines evaluate responses during runtime to prune irrelevant checks and focus on detected technologies. Tree-based engines execute static, predetermined branches.

</details>

**Q10.** How do Common Vulnerabilities and Exposures (CVE) and Common Weakness Enumeration (CWE) differ in purpose?
- A) CVE categorizes root coding mistakes; CWE identifies one product-specific flaw
- B) Both measure only organizational financial loss
- C) CVE uniquely identifies one specific flaw; CWE classifies the underlying weakness type
- D) CWE applies solely to wireless protocols

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** CVE assigns a unique identifier to one specific disclosed flaw in a product. CWE groups recurring root coding and design weakness patterns across products.

</details>

**Q11.** What problem does Common Platform Enumeration (CPE) solve in vulnerability management workflows?
- A) Scoring real-world exploitation probability over the next 30 days
- B) Providing a standardized naming syntax for exact software, operating system, and hardware versions
- C) Replacing encrypted transport protocols during scans
- D) Encrypting local credential stores on endpoints

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** CPE creates a machine-readable naming convention for operating systems, applications, and hardware. Scanners and databases rely on it to match assets accurately against known advisories.

</details>

**Q12.** What primary role does the National Vulnerability Database (NVD) serve alongside raw CVE records?
- A) Selling commercial antivirus licenses
- B) Enriching vulnerability entries with severity scores, affected-version metadata, and references
- C) Blocking malicious network packets directly at enterprise firewalls
- D) Hosting internal organization asset inventories

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** The NVD enriches raw vulnerability records with standardized severity evaluations, version mappings, and reference links. Security teams consume this enriched context for triage automation.

</details>

**Q13.** What does inclusion on the Cybersecurity and Infrastructure Security Agency (CISA) Known Exploited Vulnerabilities (KEV) catalog signal?
- A) A theoretical issue never observed outside research labs
- B) An informational configuration tip with zero security impact
- C) Confirmed active exploitation in real-world environments
- D) A vendor-deprecated product exempt from remediation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** The CISA KEV catalog tracks flaws with verified real-world exploitation evidence. Appearance there elevates remediation urgency regardless of raw severity labels alone.

</details>

**Q14.** What does the Exploit Prediction Scoring System (EPSS) estimate?
- A) Exact monetary loss after a data breach
- B) Relative probability that a published vulnerability will be exploited within the next 30 days
- C) Time required to install an operating system upgrade
- D) Total number of open network ports on a target host

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** EPSS applies statistical modeling to estimate near-term exploitation likelihood over a 30-day window. Combining likelihood with severity and exposure improves patch prioritization.

</details>

**Q15.** In Common Vulnerability Scoring System (CVSS) v4.0, which metric group replaces the v3.1 Temporal group?
- A) Environmental
- B) Threat
- C) Compliance
- D) Structural

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** CVSS v4.0 renames the former Temporal group to Threat to emphasize real-world exploitation maturity and context. This better aligns scoring language with modern risk triage.

</details>

**Q16.** How do CVSS v4.0 Supplemental metrics affect the final numeric severity score?
- A) They double the numeric score on internet-facing systems
- B) They automatically downgrade all findings to Low severity
- C) They provide operational context without altering the numeric score
- D) They replace Base metrics entirely

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** Supplemental metrics capture operational attributes such as safety impact and recovery considerations for human decision-making. They do not change the calculated numeric CVSS score.

</details>

**Q17.** Which numeric range corresponds to the Critical severity band in both CVSS v3.1 and v4.0?
- A) `0.1–3.9`
- B) `4.0–6.9`
- C) `7.0–8.9`
- D) `9.0–10.0`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** CVSS classifies scores from `9.0` to `10.0` as Critical, reflecting severe potential impact across confidentiality, integrity, and availability. Lower bands distinguish High, Medium, Low, and None.

</details>

**Q18.** In a scanner accuracy confusion matrix, why is a False Negative (Type II error) generally considered the most dangerous outcome?
- A) It creates minor triage noise that delays weekly meetings
- B) It leaves an actual vulnerability unreported and unaddressed
- C) It confirms a host is completely patched
- D) It automatically quarantines healthy servers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** A False Negative creates a silent blind spot where real exposure appears clean in reports. Defenders lose visibility and leave exploitable weaknesses unpatched.

</details>

**Q19.** Which pairing accurately matches commercial and open-source network scanners with their native check terminology?
- A) Nessus uses Network Vulnerability Tests (NVT); OpenVAS uses Nessus Attack Scripting Language (NASL)
- B) Nessus uses NASL plugins; OpenVAS uses NVT feeds
- C) Both rely strictly on manual packet capture review
- D) Neither supports scheduled scanning

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Nessus organizes checks using proprietary NASL plugins, while OpenVAS / Greenbone distributes NVT feeds. Both support enterprise host and network assessments.

</details>

**Q20.** Which open-source scanner is specifically well-suited for inspecting container images, code repositories, and Infrastructure as Code (IaC) templates in cloud-native pipelines?
- A) Trivy
- B) Legacy dial-up modem auditor
- C) Plaintext protocol sniffer
- D) Wireless signal meter

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Trivy targets modern cloud-native artifacts including container images, source repositories, and IaC configurations. Integrating it earlier catches flaws before deployment.

</details>

---

## Part B — Scenario-Based Questions (Q21–Q25)

**Q21.** An unauthenticated scan flags dozens of Linux web servers as critically outdated based solely on service version banners. Engineering confirms the operating system vendor already backported security fixes while preserving the original banner version. Which error occurred, and what change most directly improves accuracy?
- A) False Negative; increase firewall packet drops
- B) False Positive; transition to least-privilege credentialed scanning
- C) True Positive; remove all patch monitoring
- D) True Negative; switch entirely to external perimeter scans

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Backported fixes keep legacy banner text intact while patching underlying flaws, triggering False Positives on unauthenticated scans. Credentialed scanning inspects true installed package states to eliminate guesswork.

</details>

**Q22.** A triage team must prioritize two unpatched flaws. Flaw X has a Moderate technical severity score, sits on an Internet-facing portal, appears on the CISA KEV catalog, and shows high EPSS probability. Flaw Y has a Critical technical severity score on an isolated, air-gapped lab system with no observed exploitation. Which should be remediated first and why?
- A) Flaw Y, because technical severity alone determines risk
- B) Neither, because both lack complete compliance paperwork
- C) Flaw X, because exposure plus active exploitation creates far higher real-world risk
- D) Delay both until the next annual penetration test

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Technical severity alone ignores exposure and active threat activity. An Internet-facing flaw under confirmed active exploitation poses far more immediate risk than an isolated critical flaw.

</details>

**Q23.** A hospital needs visibility into legacy medical imaging hosts that frequently crash when receiving unexpected network probes. Which assessment approach balances safety with visibility?
- A) Continuous aggressive active scanning during clinical hours
- B) Passive network telemetry combined with carefully scoped maintenance-window validation
- C) Turning off all network segmentation between patient devices and guest Wi-Fi
- D) Running unauthenticated port sweeps across every subnet hourly

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Sensitive medical and OT environments require non-intrusive passive visibility to prevent downtime. Controlled validation should occur only during approved maintenance windows.

</details>

**Q24.** A global enterprise must assess both traveling employee laptops that rarely connect to headquarters and headless office printers that cannot run third-party software. Which deployment model best covers both asset classes?
- A) Agentless perimeter scanning only
- B) Agent-based scanning on every device including printers
- C) Hybrid approach combining endpoint agents for laptops with agentless network scanning for printers
- D) Manual spreadsheets updated annually

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** No single deployment mode fits every asset type in hybrid enterprises. Pairing endpoint agents with agentless network scanning closes coverage gaps across roaming and unmanaged devices.

</details>

**Q25.** A DevSecOps team wants automated checks that fail builds when container base images contain known high-risk library flaws or misconfigured Kubernetes manifests before reaching production. Where does this capability fit best?
- A) After an incident response investigation closes
- B) Inside Continuous Integration and Continuous Delivery (CI/CD) automation using cloud-native scanning tools such as Trivy
- C) Strictly inside quarterly executive slide decks
- D) Replaced by periodic physical badge audits

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Embedding container and IaC checks inside CI/CD pipelines shifts security verification left. Defects are remediated automatically prior to production exposure.

</details>

---

## Part C — Concept-Differentiation Questions (Q26–Q30)

**Q26.** Which statement cleanly differentiates a Vulnerability Assessment (VA) from a Penetration Test (PT)?
- A) VA proves multi-step exploitability; PT only checks version banners
- B) VA emphasizes breadth and automated inventory; PT emphasizes depth and authorized impact validation
- C) VA runs once a decade; PT runs continuously every minute
- D) VA requires zero authorization; PT requires zero scoping

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** VA delivers broad automated hygiene inventories, whereas PT tests how weaknesses chain together to threaten business objectives. Mature programs schedule VA frequently and PT periodically.

</details>

**Q27.** Which pairing correctly separates CVE, CWE, and CPE?
- A) CVE = weakness category; CWE = hardware vendor; CPE = exploit archive
- B) CVE = single specific flaw; CWE = weakness class; CPE = standardized product/version identifier
- C) CVE = risk score; CWE = patch schedule; CPE = firewall rule
- D) All three are interchangeable synonyms for software patches

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Each standard fills a distinct layer: identifying the flaw (CVE), naming the root mistake (CWE), and describing the affected technology version (CPE). Together they enable interoperable tracking.

</details>

**Q28.** Which trio correctly distinguishes the core question answered by CVSS, EPSS, and CISA KEV?
- A) CVSS = active exploitation; EPSS = asset value; KEV = coding flaw class
- B) CVSS = technical severity; EPSS = 30-day exploitation likelihood; KEV = confirmed active exploitation
- C) CVSS = patch cost; EPSS = scanner speed; KEV = compliance certification
- D) All three measure identical attributes using different scales

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Effective prioritization blends severity (CVSS), near-term probability (EPSS), and verified active abuse (KEV). Relying on any single signal causes either alert fatigue or missed threats.

</details>

**Q29.** How does a tree-based scanner engine differ conceptually from an inference-based scanner engine?
- A) Tree-based scanners adapt dynamically mid-scan; inference-based scanners follow fixed checklists
- B) Tree-based scanners execute predefined linear decision branches; inference-based scanners tailor checks dynamically from earlier discoveries
- C) Only tree-based scanners can scan web applications
- D) Inference-based scanners never generate network packets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Rigid tree-based workflows follow fixed logic paths, whereas inference-based workflows dynamically adapt based on live findings. Dynamic adjustment saves time and reduces unnecessary probes.

</details>

**Q30.** How does a False Positive (Type I error) differ from a False Negative (Type II error) in vulnerability scanning?
- A) False Positive misses a real flaw; False Negative raises a false alarm
- B) False Positive flags a nonexistent flaw; False Negative misses an actual flaw
- C) Both describe correctly validated findings
- D) Neither affects analyst workload or organizational exposure

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** False Positives waste triage effort on nonexistent issues, whereas False Negatives silently overlook real flaws. Defense-in-depth and credentialed checks help minimize both error types.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

[Module 05 Notes](./README.md) • [Important Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [Previous: Module 04 Practice Exam](../Module%2004/PRACTICE_EXAM.md) • [Next: Module 06 Practice Exam](../Module%2006/PRACTICE_EXAM.md)

</div>
