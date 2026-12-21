<div align="center">

# 🎯 CEH v13 — Module 19: Cloud Computing Practice Examination
### 30 Original Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational questions** align with **CEH Exam Blueprint v5.0 — Domain 8: Cloud Computing (`6 / 125`, `4.8%`, Compact Priority)**. Attempt every item before reading the conceptual review at the end. All example addresses use reserved **RFC 5737** ranges.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** Under the Cloud **Shared Responsibility Model**, who is always responsible for **security *OF* the cloud** (physical datacenters, power, hardware, hypervisors)?
- A) The cloud customer
- B) The cloud service provider
- C) Public DNS registrars
- D) End-user web browsers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Cloud providers always secure underlying physical facilities, hardware, and virtualization layers (*security OF the cloud*).

</details>

**Q2.** Who always retains responsibility for **customer data, IAM least-privilege policies, and access governance** across IaaS, PaaS, and SaaS?
- A) The cloud customer
- B) The hardware chip manufacturer
- C) Public CDN caches
- D) Internet cafés

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Regardless of service model, customers retain accountability for their data, IAM policies, and access controls.

</details>

**Q3.** In an **IaaS** (Infrastructure as a Service) virtual machine, which additional responsibility belongs to the **customer** (unlike SaaS)?
- A) Cooling physical server racks
- B) Guest OS patching, host firewall rules, runtime updates, and application security
- C) Guarding datacenter doors
- D) Replacing physical hard drives

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** IaaS shifts operating-system patching, host firewalls, and application security onto the customer.

</details>

**Q4.** What is consistently the **#1 root cause of cloud data breaches**?
- A) Solar flares
- B) **Cloud misconfigurations** (public storage buckets, overly open security groups, excessive IAM rights)
- C) Broken monitor cables
- D) Slow office printers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** Simple configuration errors—public buckets, open ports, wide IAM rights—drive the majority of cloud incidents.

</details>

**Q5.** Which cloud security tool category continuously inspects control-plane configs for public buckets, open ports, and CIS benchmark drift?
- A) `CSPM` (Cloud Security Posture Management)
- B) `DHCP`
- C) `NTP`
- D) `DNS`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** CSPM continuously compares control-plane settings against security baselines to detect drift quickly.

</details>

**Q6.** Which tool category protects **running VMs, containers, and serverless workloads** at runtime?
- A) `CWPP` (Cloud Workload Protection Platform)
- B) `WHOIS`
- C) `SFTP`
- D) `TFTP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** CWPP instruments and defends active runtime workloads across VMs, containers, and serverless functions.

</details>

**Q7.** Which cloud category specializes in discovering **excessive, unused, or over-privileged IAM permissions**?
- A) `CIEM` (Cloud Infrastructure Entitlement Management)
- B) `IMAP`
- C) `POP3`
- D) `ARP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** CIEM highlights unused or overly permissive identities to restore least-privilege governance.

</details>

**Q8.** Which unified platform combines **CSPM + CWPP + CIEM** into one cloud security suite?
- A) `CNAPP` (Cloud-Native Application Protection Platform)
- B) `WEP`
- C) `TELNET`
- D) `ICMP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** CNAPP consolidates posture, runtime workload defense, and entitlement governance into a unified view.

</details>

**Q9.** Which security control monitors **Shadow IT** and enforces policy over enterprise **SaaS** usage?
- A) `CASB` (Cloud Access Security Broker)
- B) `CAM` table
- C) `MBR`
- D) `BIOS`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** CASB extends visibility, Shadow IT discovery, and data policies across cloud SaaS apps.

</details>

**Q10.** Why is running a Docker/Kubernetes container with **`privileged: true`** or mounting the host Docker socket hazardous?
- A) Slightly larger PNG logos
- B) Grants broad host-level capabilities enabling straightforward **container escape** to the underlying node
- C) Disables DNS resolution
- D) Blocks HTTPS downloads

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** Privileged containers and mounted Docker sockets weaken kernel isolation and allow host takeover.

</details>

**Q11.** Which **Kubernetes** control limits **east-west pod-to-pod network traffic** inside a cluster?
- A) `NetworkPolicies`
- B) Public `S3` buckets
- C) Plaintext `ConfigMaps`
- D) Open guest Wi-Fi

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Kubernetes `NetworkPolicies` restrict east-west traffic between pods instead of leaving clusters flat.

</details>

**Q12.** Which admission-control tools enforce **policy-as-code** (blocking privileged pods or untrusted images) before Kubernetes deploys them?
- A) `OPA` (Open Policy Agent) / `Kyverno`
- B) `Telnet` / `FTP`
- C) `NetBIOS` / `SMB`
- D) `WEP` / `TKIP`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** Admission controllers like OPA/Kyverno block non-compliant manifests before pods ever schedule.

</details>

**Q13.** Which container scanner identifies **OS/library CVEs and misconfigurations** inside container images and IaC templates in CI/CD?
- A) `Trivy`
- B) `nbtstat`
- C) `tracert`
- D) `dig`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Trivy scans container layers and Infrastructure-as-Code templates early in CI/CD pipelines.

</details>

**Q14.** Why should **CI/CD pipelines** authenticate to clouds using **OpenID Connect (OIDC)** federation instead of hardcoded static access keys?
- A) Eliminates long-lived static secrets by issuing short-lived, workflow-scoped tokens
- B) Slows down builds permanently
- C) Removes TLS encryption
- D) Exposes tokens publicly

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** OIDC federation trades long-lived static keys for ephemeral, scoped identity tokens.

</details>

**Q15.** What key **cloud link-local metadata IP** (`169.254.169.254`) must be protected with **IMDSv2** and outbound allowlists?
- A) Instance Metadata Service (`IMDS`)
- B) Home printer gateway
- C) Public DNS root server
- D) Office PBX server

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** Link-local metadata endpoints carry temporary role credentials; protecting them blocks SSRF escalation.

</details>

**Q16.** Which **multi-cloud assessment** tools audit AWS/Azure/GCP security posture during authorized reviews?
- A) `ScoutSuite` and `Prowler`
- B) `Bluejack` tools
- C) `Telnet` clients
- D) `SNMPv1` scripts

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** ScoutSuite and Prowler automate read-only multi-cloud posture checks against security benchmarks.

</details>

**Q17.** What risk arises when **public object storage buckets** (S3/Blob/GCS) omit Block Public Access and encryption policies?
- A) Unauthorized global browsing or download of confidential backups and data
- B) Faster DNS resolution
- C) Automatic OS patching
- D) Stronger MFA enforcement

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Unprotected storage buckets expose sensitive archives globally; Block Public Access prevents accidental exposure.

</details>

**Q18.** Why must **Kubernetes `etcd`** always be encrypted at rest and isolated strictly from untrusted networks?
- A) `etcd` stores all cluster state, configurations, and Secrets
- B) `etcd` runs corporate email
- C) `etcd` hosts browser cookies
- D) `etcd` manages office Wi-Fi channels

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** `etcd` holds cluster state and Kubernetes Secrets, making encryption and isolation critical.

</details>

**Q19.** Which **deployment model** blends private on-premises infrastructure with public cloud workloads?
- A) Hybrid cloud
- B) Air-gapped standalone laptop
- C) Single USB thumb drive
- D) Unmanaged switch

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Hybrid cloud bridges private/on-prem control with elastic public cloud services.

</details>

**Q20.** What does **CloudTrail / Cloud Audit Logging** paired with anomaly alerting (e.g., GuardDuty) provide?
- A) Immutable control-plane accountability tracking *who changed what IAM/storage/network setting and when*
- B) Free Wi-Fi bandwidth
- C) Automatic hardware cooling
- D) Client-side CSS styling

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Control-plane audit logging creates traceability for IAM, network, and storage changes.

</details>

---

## Part B — 5 Scenario-Based Questions

**Q21.** A developer accidentally marks a cloud storage bucket containing customer exports as publicly readable. Which automated guardrail catches and blocks this before exposure?
- A) Account-level **Block Public Access** + **CSPM** continuous drift alerting + **KMS** encryption
- B) Renaming the bucket to `private-data` without changing ACLs
- C) Disabling CloudTrail logging
- D) Sharing root credentials with contractors

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Account-level public-access blocks, CSPM drift alerts, and KMS encryption layer preventive and detective controls.

</details>

**Q22.** A Kubernetes platform team discovers multiple pods run as `root` with `privileged: true` inside production (`192.0.2.0/24`). Which pair of controls fixes existing and future deployments?
- A) Enforce **Pod Security Standards (`restricted`)** via **OPA/Kyverno** admission policies and switch to minimal rootless images
- B) Grant cluster-admin RBAC to every pod
- C) Mount `/var/run/docker.sock` inside public containers
- D) Turn off `NetworkPolicies`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Restricted Pod Security Standards enforced via admission control plus rootless images prevent future privileged pods.

</details>

**Q23.** GitHub Actions deployments currently store permanent AWS IAM keys inside repo secrets (`198.51.100.0/24`). What upgrade removes long-lived credential risk?
- A) Migrate CI/CD auth to **OIDC federation** issuing short-lived role tokens per workflow
- B) Paste the keys into `README.md`
- C) Remove MFA from root accounts
- D) Disable secret scanning

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Short-lived OIDC federation eliminates exposed long-term secrets inside repository settings.

</details>

**Q24.** An enterprise discovers employees are uploading sensitive spreadsheets to unapproved personal cloud drives. Which solution provides SaaS visibility and policy enforcement?
- A) **CASB** (Cloud Access Security Broker) integrated with DLP and SSO
- B) Disabling Ethernet ports globally
- C) Switching to WEP Wi-Fi
- D) Turning off TLS inspection

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** CASB + DLP + SSO brings sanctioned control and visibility over unsanctioned Shadow IT file uploads.

</details>

**Q25.** A cloud team notices a serverless function (`FaaS`) holds `AdministratorAccess` wildcard IAM permissions even though it only reads one table (`203.0.113.0/24`). What remediation applies?
- A) Use **CIEM** analysis to trim IAM policy down strictly to **least-privilege read access on that single table**
- B) Keep wildcard admin rights forever for convenience
- C) Hardcode database passwords in environment comments
- D) Expose the function without auth

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Trimming wildcard permissions down to exact required table access limits blast radius dramatically.

</details>

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How do **IaaS**, **PaaS**, and **SaaS** differ under Shared Responsibility?
- A) Customer manages OS/apps/data in **IaaS**, apps/data (not OS) in **PaaS**, and primarily users/data/IAM in **SaaS**
- B) Cloud providers always own customer data in every model
- C) Customers patch physical server BIOS in SaaS
- D) All three carry identical customer obligations

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Management responsibility shifts progressively from customer toward provider moving IaaS → PaaS → SaaS.

</details>

**Q27.** How does **CSPM** differ from **CWPP**?
- A) **CSPM** audits *cloud control-plane configs* (buckets, IAM, SGs); **CWPP** protects *running workloads* (VMs, containers, serverless)
- B) CWPP manages physical datacenter badges
- C) CSPM encrypts Bluetooth traffic
- D) Both are DNS record types

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Configuration posture separates CSPM from active runtime defense handled by CWPP.

</details>

**Q28.** How does **CNAPP** relate to **CSPM**, **CWPP**, and **CIEM**?
- A) **CNAPP** unifies CSPM + CWPP + CIEM into one integrated cloud-native security platform
- B) CNAPP replaces TLS encryption
- C) CNAPP applies only to physical switches
- D) CNAPP disables cloud logging

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** CNAPP merges CSPM, CWPP, and CIEM capabilities rather than treating them as disconnected silos.

</details>

**Q29.** How does a **public cloud** differ from a **hybrid cloud**?
- A) Public cloud runs solely on shared provider infrastructure; hybrid integrates private/on-prem resources with public cloud services
- B) Hybrid cloud forbids internet access completely
- C) Public cloud uses dedicated private buildings owned by each customer
- D) Both forbid encryption

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Blending private/on-prem systems with public cloud characterizes hybrid architectures.

</details>

**Q30.** How does **IMDSv1** differ from **IMDSv2** on AWS?
- A) IMDSv1 answers simple unauthenticated GET requests; IMDSv2 enforces a custom HTTP `PUT` session token and hop limit mitigating SSRF
- B) IMDSv2 exposes credentials publicly on DNS
- C) IMDSv1 encrypts metadata with quantum keys
- D) Both behave identically against SSRF

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Session-oriented `PUT` tokens and hop limits make IMDSv2 resistant to simple GET-based SSRF requests.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[⬅️ Module 18 Exam](../Module%2018/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [➡️ Module 20 Exam](../Module%2020/PRACTICE_EXAM.md)**

</div>
