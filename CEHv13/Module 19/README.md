<div align="center">

![CEH v13 Module 19 Banner](../images/banners/module_19_banner.jpg)

# 🛡️ CEH v13 — Module 19: Cloud Computing

### Phase 4 (Cloud & Cryptography) • Blueprint Domain 8 (5% | ~6 Qs) • 312-50 & CEH Practical

[![Module](https://img.shields.io/badge/Module-19%20of%2020-10b981?style=for-the-badge)](../README.md)
[![Phase](https://img.shields.io/badge/Phase-4%20%7C%20Cloud%20%26%20Crypto-6366f1?style=for-the-badge)](../README.md)
[![Blueprint](https://img.shields.io/badge/Blueprint-Domain%208%20%7C%205%25%20~6%20Qs-0ea5e9?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)
[![Exam](https://img.shields.io/badge/Exam-312--50-ef4444?style=for-the-badge)](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

A clear, exam-focused guide to cloud architecture, the Shared Responsibility Model, high-impact cloud misconfigurations, container and Kubernetes security, serverless pipelines, and modern cloud defense stacks. Built for beginners and CEH v13 candidates who want practical conceptual mastery without unsafe attack scripts.

[📖 CEH Hub](../README.md) • [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) • [📋 PDF Part 1](./CEHv13%20-%20Module%2019%20-%20Cloud%20Computing%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2019%20-%20Cloud%20Computing%20Part%202.pdf) • [Part 3](./CEHv13%20-%20Module%2019%20-%20Cloud%20Computing%20Part%203.pdf) • [🏠 Repo Root](../../README.md)

</div>

---

> [!TIP]
> **💡 In Simple Words — What Module 19 Is Really About**
> Think of cloud computing like housing: **On-Premises** means you own the house and fix everything yourself; **IaaS** is renting an empty house (the provider maintains the structure, you patch the OS and lock the doors); **PaaS** is a serviced apartment (you just bring your code and data); **SaaS** is a hotel (you manage your login and data); and **FaaS / Serverless** is booking a conference room strictly by the minute.
>
> In the cloud, **identity is the new perimeter**, and most breaches do **not** happen because someone broke the cloud provider's hypervisor — they happen because a customer left a storage bucket public, granted wildcard IAM access, allowed SSRF against the instance metadata endpoint (`169.254.169.254`), or ran privileged containers.

## Exam Blueprint Snapshot

| Blueprint Metric | Module 19 Details |
| :--- | :--- |
| **Exam Domain** | **Domain 8 — Cloud Computing** |
| **Weight / Question Count** | **5% \| ~6 Qs** (out of 125 scored items on 312-50) |
| **Phase** | Phase 4 — Cloud & Cryptography |
| **312-50 Theory Focus** | Service & deployment models, Shared Responsibility, cloud risks, IMDSv1 vs IMDSv2, containers/Kubernetes, CSPM/CWPP/CIEM/CNAPP/CASB |
| **CEH Practical Focus** | Reading IAM policies, spotting public object storage exposure, identifying weak metadata/container configurations, auditing posture findings |
| **Official Reference PDFs** | [Part 1](./CEHv13%20-%20Module%2019%20-%20Cloud%20Computing%20Part%201.pdf) • [Part 2](./CEHv13%20-%20Module%2019%20-%20Cloud%20Computing%20Part%202.pdf) • [Part 3](./CEHv13%20-%20Module%2019%20-%20Cloud%20Computing%20Part%203.pdf) |

---

## Table of Contents

- [Exam Blueprint Snapshot](#exam-blueprint-snapshot)
- [1. Cloud Service & Deployment Models](#1-cloud-service--deployment-models)
  - [Service Models (IaaS, PaaS, SaaS, FaaS)](#service-models-iaas-paas-saas-faas)
  - [Deployment Models (Public, Private, Hybrid, Community, Multi-Cloud)](#deployment-models-public-private-hybrid-community-multi-cloud)
- [2. The Shared Responsibility Model](#2-the-shared-responsibility-model)
- [3. Top Cloud Security Risks & Misconfigurations](#3-top-cloud-security-risks--misconfigurations)
  - [Why Misconfiguration Is the Number-One Root Cause](#why-misconfiguration-is-the-number-one-root-cause)
  - [Core Cloud Risk Register](#core-cloud-risk-register)
  - [IAM Policy Logic & Privilege Creep](#iam-policy-logic--privilege-creep)
  - [SSRF & Instance Metadata Service (IMDSv1 vs IMDSv2)](#ssrf--instance-metadata-service-imdsv1-vs-imdsv2)
- [4. Container & Kubernetes Security](#4-container--kubernetes-security)
  - [Container & Cluster Architecture Overview](#container--cluster-architecture-overview)
  - [Docker Escape & Supply-Chain Risks](#docker-escape--supply-chain-risks)
  - [Kubernetes Security Controls](#kubernetes-security-controls)
- [5. Serverless & CI/CD Security](#5-serverless--cicd-security)
  - [Serverless / FaaS Considerations](#serverless--faas-considerations)
  - [CI/CD Federation, Short-Lived Tokens & Secret Managers](#cicd-federation-short-lived-tokens--secret-managers)
- [6. Cloud Assessment Tooling Overview](#6-cloud-assessment-tooling-overview)
- [7. Cloud Defense Stack & Monitoring](#7-cloud-defense-stack--monitoring)
  - [CSPM, CWPP, CIEM, CNAPP & CASB](#cspm-cwpp-ciem-cnapp--casb)
  - [Encryption, Logging & Zero Trust IAM](#encryption-logging--zero-trust-iam)
- [CEH v13 AI Perspective](#ceh-v13-ai-perspective)
- [Defense, Hardening & Detection Engineering](#defense-hardening--detection-engineering)
- [High-Yield Exam Traps & Quick Distinctions](#high-yield-exam-traps--quick-distinctions)
- [Practice Check (3 Original 312-50-Style Questions)](#practice-check-3-original-312-50-style-questions)
- [Related Repository Resources](#related-repository-resources)

![CEH v13 Module 19 Quick-Revision Card](../images/cards/module_19_card.png)

---

## 1. Cloud Service & Deployment Models

The **NIST SP 800-145** definition of cloud computing highlights five essential characteristics — *on-demand self-service, broad network access, resource pooling, rapid elasticity, and measured service* — delivered across flexible service and deployment models.

```mermaid
flowchart LR
    NIST["NIST Cloud Computing"] --> Char["5 Essential Characteristics"]
    NIST --> Svc["Service Models"]
    NIST --> Dep["Deployment Models"]

    Svc --> IaaS["IaaS: Raw VMs, storage, networks"]
    Svc --> PaaS["PaaS: Managed OS and runtime"]
    Svc --> SaaS["SaaS: Ready-to-use applications"]
    Svc --> FaaS["FaaS: Event-driven functions"]

    Dep --> Pub["Public"]
    Dep --> Priv["Private"]
    Dep --> Hyb["Hybrid"]
    Dep --> Comm["Community"]
    Dep --> Multi["Multi-Cloud"]
```

### Service Models (IaaS, PaaS, SaaS, FaaS)

| Service Model | Provider Manages | Customer Manages | Real-World Examples | Primary Security Focus |
| :--- | :--- | :--- | :--- | :--- |
| **IaaS** (Infrastructure as a Service) | Physical facilities, hardware, virtualization/hypervisor | OS patching, virtual networking, runtime, apps, IAM, data | AWS EC2, Azure VMs, Google Compute Engine | Host hardening, VPC firewalls, IMDSv2, IAM |
| **PaaS** (Platform as a Service) | Hardware, hypervisor, OS, middleware, runtime patching | Application code, app dependencies, configs, IAM, data | AWS Elastic Beanstalk, Azure App Service, Google App Engine, Heroku | Secure coding, API auth, secrets, access roles |
| **SaaS** (Software as a Service) | Entire infrastructure and application stack | User identities, SSO/MFA, sharing settings, data governance | Microsoft 365, Google Workspace, Salesforce | Identity hygiene, DLP, CASB, third-party OAuth apps |
| **FaaS / Serverless** | Servers, OS, scaling, idle runtime pools | Function code, triggers, per-function IAM role, dependencies | AWS Lambda, Azure Functions, Google Cloud Functions | Least-privilege roles, event validation, dependency hygiene |

### Deployment Models (Public, Private, Hybrid, Community, Multi-Cloud)

| Deployment Model | Ownership & Tenancy | Typical Use Case | Key Advantage | Key Security Challenge |
| :--- | :--- | :--- | :--- | :--- |
| **Public Cloud** | Multi-tenant infrastructure owned by a CSP, accessed over the Internet | Web apps, elastic analytics, startups and enterprises | High scalability, pay-as-you-go | Strict tenant isolation, misconfiguration exposure |
| **Private Cloud** | Single-tenant infrastructure dedicated to one organization (on-prem or hosted) | Strict regulatory or legacy internal workloads | Maximum control and isolation | Higher cost, internal patching and staffing burden |
| **Hybrid Cloud** | Private cloud **integrated** with public cloud for data/app portability | Sensitive data on-prem with cloud-burst compute | Flexibility and compliance balance | Securing interconnect links (VPN/Direct Connect) and unified IAM |
| **Community Cloud** | Shared by organizations with common compliance or mission goals | Healthcare consortia, government agencies, research groups | Shared cost with tailored governance | Cross-organization trust and access boundaries |
| **Multi-Cloud** | Using **two or more public CSPs** (e.g., AWS + Azure + GCP) | Avoiding vendor lock-in, regional resilience, best-of-breed services | Portability and resiliency | Configuration drift across different IAM and logging models |

> [!NOTE]
> **Exam Distinction:** **Hybrid Cloud** links *different* cloud types (typically private + public) as an integrated system, whereas **Multi-Cloud** combines *multiple public* providers (e.g., AWS and Azure) — often leading to inconsistent policies if centralized governance is missing.

---

## 2. The Shared Responsibility Model

The Shared Responsibility Model draws the exact legal and operational line between **security *of* the cloud** (provider duty) and **security *in* the cloud** (customer duty).

| Security Layer | On-Premises | IaaS | PaaS | SaaS |
| :--- | :---: | :---: | :---: | :---: |
| **Data Classification & Encryption Controls** | Customer | **Customer** | **Customer** | **Customer** |
| **Endpoints, Devices & Client Security** | Customer | **Customer** | **Customer** | **Customer** |
| **Identity & Access Management (IAM / MFA)** | Customer | **Customer** | **Customer** | **Customer** |
| **Application Logic, Code & APIs** | Customer | **Customer** | **Customer** | CSP |
| **Operating System & Patch Management** | Customer | **Customer** | CSP | CSP |
| **Network Controls (Security Groups / NACLs)** | Customer | **Customer** | Shared | CSP |
| **Virtualization & Hypervisor Layer** | Customer | CSP | CSP | CSP |
| **Physical Hardware, Power & Datacenter** | Customer | CSP | CSP | CSP |

> [!IMPORTANT]
> **Golden CEH Rule:** Regardless of whether you pick IaaS, PaaS, SaaS, or FaaS, the **customer is always accountable for data protection, classification, and identity/access management**. Moving to the cloud never outsources accountability for user permissions or leaked data.

---

## 3. Top Cloud Security Risks & Misconfigurations

### Why Misconfiguration Is the Number-One Root Cause

On-premises incidents historically leaned heavily on unpatched perimeter servers. In the cloud, **customer misconfiguration** is the dominant root cause of breaches — public storage, overly broad IAM policies, exposed management ports, missing MFA, and disabled audit trails happen in seconds through automated APIs or Infrastructure-as-Code (IaC) templates.

### Core Cloud Risk Register

| Risk Area | What Goes Wrong | Real-World Impact | Primary Mitigation |
| :--- | :--- | :--- | :--- |
| **Misconfiguration (#1 Root Cause)** | Default/permissive security groups, disabled encryption, open management ports, drifting IaC | Instant Internet exposure of sensitive assets | Automated CSPM, IaC scanning, policy-as-code guardrails |
| **IAM Privilege Creep** | Accumulated unused rights, wildcard `*` actions/resources, long-lived static keys | Small foothold escalates to full account takeover | Least privilege, CIEM reviews, short-lived role credentials |
| **Public Object Storage Buckets** | AWS S3, Azure Blob, or GCS buckets left readable/listable/writable anonymously | Mass exfiltration of backups, PII, source code, or malware staging | Block Public Access defaults, bucket policies, automated alerts |
| **Unencrypted Data** | Missing encryption at rest (storage, snapshots, databases) or cleartext transit | Data disclosure via stolen disks, snapshots, or intercepted traffic | KMS-backed encryption at rest, mandatory TLS 1.2/1.3 in transit |
| **API Exposure** | Unauthenticated control-plane/app APIs, missing rate limits, broken object authorization | Bulk data scraping, resource hijacking, cryptojacking | API gateways, OAuth/OIDC auth, schema validation, WAF |
| **Account Hijacking** | Phished admin logins, reused passwords, missing MFA, leaked API keys in git repos | Full tenant compromise and ransomware/deletion | Phishing-resistant MFA (FIDO2), secret scanning, anomaly alerts |
| **SSRF & IMDS Exposure** | App fetches attacker-supplied URLs reaching `169.254.169.254` | Theft of temporary instance IAM credentials | Enforce **IMDSv2**, egress filtering, input URL validation |
| **Shadow IT** | Staff spin up unapproved cloud accounts or SaaS apps outside security visibility | Unmonitored data sprawl and compliance violations | CASB discovery, SSO enforcement, cloud billing governance |
| **Multi-Tenant Isolation Failures** | Shared hardware/control plane edge cases or broken tenant ID checks in SaaS apps | Cross-tenant data leaks or noisy-neighbor DoS | Strong tenant scoping, dedicated hosts for regulated data |

The **Cloud Security Alliance (CSA)** Top Threats list reinforces these exact patterns: misconfiguration and inadequate change control, insufficient identity/key management, insecure APIs, account hijacking, and lack of cloud security architecture.

### IAM Policy Logic & Privilege Creep

Cloud IAM engines evaluate access deterministically:

1. **Explicit Deny** always wins — even if another policy grants `Allow`.
2. **Explicit Allow** grants access only when no explicit `Deny` matches.
3. **Implicit Deny** blocks everything else by default.

Over time, **privilege creep** happens when teams attach broad managed policies or wildcard permissions (`"Action": "*"`, `"Resource": "*"`) to avoid troubleshooting errors. Watch for high-risk IAM permissions on the exam that enable **privilege escalation or cross-account pivoting** when over-scoped:

- **`iam:AttachUserPolicy` / `iam:PutUserPolicy`** — lets an identity grant itself administrator policies.
- **`iam:CreateAccessKey`** — allows generating new long-lived credentials for another principal.
- **`iam:PassRole`** — allows assigning a higher-privilege service role to compute or serverless resources.
- **`sts:AssumeRole`** — enables switching into elevated or cross-account roles when trust policies are too permissive.

### SSRF & Instance Metadata Service (IMDSv1 vs IMDSv2)

Cloud VMs query a special **link-local metadata IP (`169.254.169.254`)** to obtain configuration details and temporary IAM role credentials. If a web app on that VM suffers from **Server-Side Request Forgery (SSRF)**, an attacker can trick the app into fetching metadata on their behalf.

```mermaid
sequenceDiagram
    autonumber
    actor Client as External Request
    participant App as Vulnerable Web App on VM
    participant IMDS as Metadata Service (169.254.169.254)

    Note over Client,IMDS: IMDSv1 (Single-step GET - Vulnerable to basic SSRF)
    Client->>App: Sends URL pointing to metadata path
    App->>IMDS: Plain HTTP GET (no session token)
    IMDS-->>App: Returns temporary IAM role credentials
    App-->>Client: Leaks credentials in response

    Note over Client,IMDS: IMDSv2 (Session-oriented PUT - Defends classic SSRF)
    Client->>App: Attempts plain GET via SSRF
    App->>IMDS: GET without token header
    IMDS-->>App: 401 Unauthorized (blocked)
    App->>IMDS: Valid host issues HTTP PUT with TTL header
    IMDS-->>App: Returns short-lived session token
    App->>IMDS: HTTP GET with token header (hop limit = 1)
    IMDS-->>App: Returns scoped metadata to host only
```

| Cloud Provider | Metadata Endpoint | Required Header / Protection |
| :--- | :--- | :--- |
| **AWS EC2 (IMDSv1)** | `http://169.254.169.254/latest/meta-data/` | None (**deprecated / disable it!**) |
| **AWS EC2 (IMDSv2)** | `http://169.254.169.254/latest/meta-data/` | Session token from `PUT /latest/api/token` sent in `X-aws-ec2-metadata-token` header + hop limit `1` |
| **Microsoft Azure** | `http://169.254.169.254/metadata/instance?api-version=...` | `Metadata: true` |
| **Google Cloud (GCP)** | `http://metadata.google.internal/computeMetadata/v1/` | `Metadata-Flavor: Google` |

> [!TIP]
> **Why `IMDSv2` stops classic SSRF:** Most SSRF bugs only allow simple `GET` requests without arbitrary custom headers or an initial `PUT` token handshake. Setting the metadata hop limit to `1` also stops routed container pods from reaching the host VM's metadata endpoint unnecessarily.

---

## 4. Container & Kubernetes Security

### Container & Cluster Architecture Overview

Unlike virtual machines — which each run a separate guest OS kernel atop a hypervisor — **containers share the host operating system's kernel**, relying on Linux **namespaces** (isolation) and **cgroups** (resource limits). That efficiency makes container misconfigurations far riskier for host compromise.

```mermaid
flowchart TD
    subgraph CP["Kubernetes Control Plane"]
        API["API Server (TCP 6443)"]
        ETCD["etcd Store (TCP 2379 - Secrets)"]
        Sched["Scheduler & Controller Manager"]
        Adm["Admission Controllers (OPA / Kyverno)"]
    end

    subgraph WN["Worker Node"]
        Kub["Kubelet API (TCP 10250)"]
        Sock["Container Runtime / Docker Socket"]
        Pod1["App Pod (Restricted PSS)"]
        Pod2["DB Pod (NetworkPolicy Isolated)"]
    end

    User["Authenticated Admin / CI"] -->|RBAC + TLS| API
    API --> Adm
    API <--> ETCD
    API <--> Sched
    API -->|Authorized commands| Kub
    Kub --> Sock
    Sock --> Pod1
    Sock --> Pod2
    Pod1 -.->|Allow only DB port| Pod2
```

### Docker Escape & Supply-Chain Risks

| Risk Factor | Why It Is Dangerous | Safe Hardening Fix |
| :--- | :--- | :--- |
| **`privileged: true` / `--privileged`** | Disables container isolation and grants broad host kernel capabilities and device access | Never run production apps privileged; drop `ALL` capabilities and add only needed ones |
| **Docker Socket Mount (`/var/run/docker.sock`)** | Grants root-equivalent control over the host container engine to spawn arbitrary containers | Avoid mounting the socket into app containers; use rootless runtimes or isolated build runners |
| **Unauthenticated Docker TCP Port `2375`** | Exposes full remote daemon control in cleartext (`2376` uses TLS, still must enforce mutual TLS) | Disable remote TCP unless required; enforce mutual TLS (mTLS) and network restrictions |
| **Host Namespace / Path Mounts** | `hostPID`, `hostNetwork`, or mounting `/` lets containers inspect or modify host processes and files | Block host mounts via Pod Security Standards and admission controllers |
| **Running as UID `0` (root)** | Any container flaw starts with root inside the container, raising escape blast radius | Enforce `runAsNonRoot: true` and read-only root filesystems |
| **Image Supply-Chain CVEs** | Outdated base images, unverified tags (`latest`), secrets baked into layers, typosquatted packages | Use minimal distroless images, pin immutable digests, scan with Trivy, sign images (e.g., Sigstore/Cosign) |

### Kubernetes Security Controls

- **RBAC (Role-Based Access Control):** Scope permissions with namespace-level `Role` objects instead of broad `ClusterRole` bindings. Never allow `system:anonymous` access to the API server (`6443`) or unauthenticated Kubelet API (`10250`).
- **NetworkPolicies:** Default Kubernetes allows every pod to talk to every other pod (flat east-west traffic). Apply **default-deny ingress/egress NetworkPolicies** and explicitly permit only required service paths.
- **Pod Security Standards (PSS):** Replaced legacy PodSecurityPolicy with three tiered profiles — **Privileged** (unrestricted), **Baseline** (blocks known escalations like privileged mode and host mounts), and **Restricted** (hardened best practices: non-root, dropped capabilities, seccomp).
- **Admission Controllers (OPA Gatekeeper & Kyverno):** Intercept API requests *before* pods persist to `etcd`, enforcing policy-as-code rules such as "reject `:latest` tags", "require non-root", or "block `hostPath` mounts".
- **`etcd` Secret Protection:** Encrypt Kubernetes `Secrets` at rest in `etcd` (`2379`) using a KMS provider, restrict network access strictly to the API server, and prefer external secret managers over static manifests.

---

## 5. Serverless & CI/CD Security

### Serverless / FaaS Considerations

Serverless removes OS patching, but **application-layer, identity, and event risks remain firmly yours**:

- **Event Injection:** Functions ingest input from storage uploads, message queues, and webhooks — not just HTTP forms. Validate and sanitize every event payload.
- **Per-Function Least Privilege:** Avoid sharing one giant execution role across dozens of functions; scope each function's IAM role to the exact table, bucket, or queue it needs.
- **Dependency Bloat & Cold-Start Hygiene:** Bundle only minimal vetted packages, avoid caching sensitive data in reusable `/tmp` directories across warm invocations, and set strict timeouts and concurrency limits to prevent denial-of-wallet billing spikes.

### CI/CD Federation, Short-Lived Tokens & Secret Managers

Modern cloud pipelines eliminate static, long-lived admin access keys stored inside repository variables:

```mermaid
flowchart LR
    Repo["CI/CD Runner (e.g., GitHub Actions)"] -->|1. Requests signed JWT| OIDC["OIDC Identity Provider"]
    OIDC -->|2. Short-lived ID token| Repo
    Repo -->|3. Presents JWT to trust policy| STS["Cloud STS / Workload Identity"]
    STS -->|4. Verifies repo, branch & claims| STS
    STS -->|5. Issues temporary scoped token| Cloud["Target Cloud API"]
```

- **OIDC Federation:** Lets CI/CD runners exchange a cryptographically signed identity token for temporary cloud credentials scoped to a single repository, branch, or environment — zero static keys to rotate or leak.
- **Short-Lived Credentials:** Use STS session tokens (minutes to hours) rather than permanent IAM user keys.
- **Dedicated Secret Managers:** Store runtime credentials, API tokens, and DB passwords in **AWS Secrets Manager**, **Azure Key Vault**, **Google Secret Manager**, or **HashiCorp Vault** with automated rotation and audit logging — never in source code or container build args.

---

## 6. Cloud Assessment Tooling Overview

In authorized cloud security assessments and blue-team audits, defenders rely on automated posture and vulnerability scanners. Understanding each tool's **role** (without memorizing exploit syntax) is high-yield for 312-50:

| Tool | Primary Role | Cloud / Target Scope | Typical Authorized Use Case |
| :--- | :--- | :--- | :--- |
| **ScoutSuite** | Multi-cloud posture auditing (read-only) | AWS, Azure, GCP, Alibaba, Oracle | Generates HTML risk reports highlighting IAM, storage, and network misconfigurations |
| **Prowler** | Cloud security assessment & compliance | AWS, Azure, GCP, Kubernetes | Maps live configurations against CIS Benchmarks, SOC 2, PCI-DSS, HIPAA, and NIST |
| **Trivy** | Vulnerability, IaC & container scanning | Container images, OS packages, Terraform/K8s YAML, SBOMs, git secrets | CI/CD gate catching CVEs, misconfigured Dockerfiles, and leaked credentials pre-deploy |
| **Pacu** | Authorized AWS security testing framework | AWS (IAM, EC2, S3, Lambda, RDS) | Conceptual red-team assessment tool validating blast radius of compromised keys |
| **Cloud-Enum** | External cloud asset discovery | AWS S3, Azure Blobs, GCP Buckets | Defensive attack-surface checks to spot accidentally exposed public buckets |
| **MicroBurst** | Authorized Azure assessment toolkit | Microsoft Azure / Entra ID | Conceptual evaluation of Azure storage, App Services, and identity hygiene |

---

## 7. Cloud Defense Stack & Monitoring

### CSPM, CWPP, CIEM, CNAPP & CASB

Exam questions frequently test whether you can match a scenario to the right cloud defense acronym:

| Acronym | Full Name | What It Protects / Monitors | Exam Keyword Clue |
| :--- | :--- | :--- | :--- |
| **CSPM** | Cloud Security Posture Management | Control-plane **configurations** across clouds (buckets, firewalls, IAM defaults, encryption) | *"Misconfiguration drift & CIS compliance"* |
| **CWPP** | Cloud Workload Protection Platform | **Running workloads** (VMs, containers, K8s pods, serverless) at runtime | *"Runtime EDR, container integrity, CVE scanning"* |
| **CIEM** | Cloud Infrastructure Entitlement Management | Complex multi-cloud **IAM permissions** and unused/excessive rights | *"Right-sizing entitlements & least privilege"* |
| **CNAPP** | Cloud-Native Application Protection Platform | **Unified platform** combining CSPM + CWPP + CIEM + IaC/image scanning | *"Single pane from code to runtime"* |
| **CASB** | Cloud Access Security Broker | Policy enforcement **between users and SaaS/cloud apps** (DLP, SSO, Shadow IT) | *"Shadow IT discovery & SaaS DLP"* |

### Encryption, Logging & Zero Trust IAM

```mermaid
flowchart TD
    ID["Zero Trust IAM (SSO, FIDO2 MFA, OIDC, CIEM)"] --> Build["Shift-Left CI/CD (Trivy, IaC Scan, Signed Images)"]
    Build --> Posture["Posture & Policy (CSPM, SCPs, OPA / Kyverno)"]
    Posture --> Runtime["Runtime Defense (CWPP, KMS, NetworkPolicies, IMDSv2)"]
    Runtime --> Detect["Telemetry & Detection (CloudTrail, Flow Logs, GuardDuty, Security Hub)"]
    Detect -.->|Continuous feedback| ID
```

- **KMS & Encryption:** Use a **Key Management Service (KMS)** backed by HSMs for envelope encryption (data encryption keys wrapped by master keys), automatic key rotation, separate key policies from IAM admin policies, and TLS 1.2/1.3 for all data in transit.
- **Native Telemetry (AWS Example & Equivalents):**
  - **AWS CloudTrail** *(Azure Activity Log / GCP Audit Logs)* — records *who called which API, from where, and when*.
  - **Amazon CloudWatch** *(Azure Monitor / Cloud Monitoring)* — operational metrics, application logs, and threshold alarms.
  - **Amazon GuardDuty** *(Defender for Cloud / Security Command Center)* — ML-based threat detection over CloudTrail, VPC Flow Logs, and DNS logs.
  - **AWS Security Hub** — aggregates CSPM compliance checks and GuardDuty alerts into one prioritized dashboard.
- **Zero Trust IAM:** Assume breach, enforce phishing-resistant MFA everywhere, separate human SSO from workload roles, use **Service Control Policies (SCPs)** / **Permission Boundaries** as hard guardrails, and review cross-account trust policies regularly.

---

## CEH v13 AI Perspective

- **Defensive AI Advantages:** AI/ML engines power behavioral anomaly detection across millions of CloudTrail and Entra ID events (flagging unusual `AssumeRole` chains or impossible travel), automatically correlate attack paths across IAM + public storage + CVEs inside CNAPP graphs, and assist teams in authoring safer Terraform/OPA policies faster.
- **Emerging AI Cloud Risks:** Attackers can use AI to correlate exposed APIs and naming patterns at scale. Conversely, poorly secured enterprise **AI / RAG cloud apps** risk leaking private S3/Blob documents through overly broad retrieval service roles, exposing vector databases without auth, or enabling **prompt injection** against agentic tools with excessive IAM or SSRF access. Unapproved **Shadow AI** SaaS tools also expand DLP risk — bringing CASB governance front and center.

---

## Defense, Hardening & Detection Engineering

| Control Area | Practical Hardening Baseline | High-Signal Detection Telemetry |
| :--- | :--- | :--- |
| **Object Storage** | Enable account-wide Block Public Access; enforce bucket encryption & TLS-only policies | Alert on ACL/policy changes removing public access blocks or sudden high-volume object reads |
| **IAM & Access** | Enforce FIDO2 MFA; eliminate root access keys; use OIDC & temporary STS credentials | Detect creation of new IAM keys, inline admin policy attachments, or cross-account role assumptions |
| **Metadata (IMDS)** | Require **IMDSv2** across all VMs; set hop limit to `1`; restrict outbound proxy egress | Flag temporary instance credentials used from unexpected external IP addresses or user agents |
| **Containers & K8s** | Enforce Restricted PSS; block privileged/host mounts via OPA or Kyverno; encrypt `etcd` | Monitor admission-controller denials, `exec` into production pods, and unexpected outbound egress |
| **Logging & Audit** | Enable multi-region immutable audit logs stored in a separate security account | High-priority alert immediately if CloudTrail / audit logging is stopped, paused, or modified |

---

## High-Yield Exam Traps & Quick Distinctions

| Exam Topic | Common Trap vs Correct Answer |
| :--- | :--- |
| **Shared Responsibility** | *Trap:* "In SaaS, the CSP secures my user data access." → **Correct:** Customer **always** owns Data Classification and IAM/Access in IaaS, PaaS, and SaaS. |
| **#1 Cloud Breach Cause** | *Trap:* "CSP hypervisor zero-days." → **Correct:** **Customer misconfiguration** (public storage, wildcard IAM, missing MFA/logging). |
| **IMDSv1 vs IMDSv2** | *Trap:* "IMDSv2 changes the IP address." → **Correct:** Same IP (`169.254.169.254`), but IMDSv2 requires a session token issued via HTTP **`PUT`** and passed in a custom header. |
| **Metadata Headers** | **AWS IMDSv2:** `X-aws-ec2-metadata-token` • **Azure:** `Metadata: true` • **GCP:** `Metadata-Flavor: Google`. |
| **Docker Daemon Ports** | **TCP `2375`** = unencrypted/often unauthenticated remote Docker API (critical risk) • **TCP `2376`** = TLS-enabled Docker API. |
| **Kubernetes Core Ports** | **`6443`** = API Server • **`10250`** = Kubelet API • **`2379`** = `etcd` (cluster state & secrets). |
| **CSPM vs CWPP vs CIEM vs CASB vs CNAPP** | **CSPM** = configs/compliance • **CWPP** = runtime workloads • **CIEM** = IAM entitlements • **CASB** = user-to-SaaS DLP/Shadow IT • **CNAPP** = unified combo. |
| **IAM Policy Precedence** | **Explicit `Deny`** always overrides Explicit `Allow`; absent rule = **Implicit `Deny`**. |
| **Hybrid vs Multi-Cloud** | **Hybrid** = private + public integrated • **Multi-Cloud** = two or more public CSPs. |
| **CI/CD Auth** | **OIDC federation** replaces long-lived static cloud access keys with short-lived, claim-scoped tokens. |

---

## Practice Check (3 Original 312-50-Style Questions)

### Question 1
A company moves its customer database to a **PaaS** offering. After an incident, investigators find that an employee accidentally assigned a broad read role to an external contractor's account, leaking customer records. Under the **Shared Responsibility Model**, who is primarily accountable for this failure?

- A) The Cloud Service Provider, because PaaS manages the underlying OS and database engine.
- B) The Customer, because identity, access management, and data governance always remain the customer's responsibility.
- C) Both parties equally under the hypervisor protection clause.
- D) The hardware vendor supplying the datacenter servers.

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: B — The Customer.**  
In *every* cloud service model (IaaS, PaaS, and SaaS), the customer always retains responsibility for **Data Classification, Identity & Access Management (IAM), and user permissions**. The CSP secures the platform, OS, and physical infrastructure, not misassigned customer roles.

</details>

### Question 2
An EC2-hosted web application has an SSRF flaw that lets an unauthenticated caller trigger arbitrary HTTP `GET` requests from the server. Which control directly neutralizes basic SSRF theft of temporary IAM credentials from `169.254.169.254`?

- A) Changing the EC2 instance's public IP address daily.
- B) Upgrading the instance storage volume from gp2 to gp3.
- C) Enforcing **IMDSv2** so requests require a session token obtained via an HTTP `PUT` request and custom header.
- D) Switching the container runtime to privileged mode.

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: C — Enforcing IMDSv2.**  
**IMDSv2** turns metadata retrieval into a session-oriented flow requiring an HTTP `PUT` token request and custom token header (`X-aws-ec2-metadata-token`), blocking classic single-step `GET`-based SSRF requests. Pairing this with a hop limit of `1` further restricts container-based forwarding.

</details>

### Question 3
A security architect wants **one** unified solution to discover SaaS Shadow IT and enforce Data Loss Prevention (DLP) on employee uploads to third-party cloud apps — **distinct** from scanning cloud control-plane configs for public buckets. Which pair of tools correctly matches **SaaS Shadow IT/DLP** vs **cloud config posture**?

- A) **CASB** for Shadow IT/DLP; **CSPM** for cloud configuration posture.
- B) **CSPM** for Shadow IT/DLP; **CWPP** for cloud configuration posture.
- C) **CIEM** for Shadow IT/DLP; **CASB** for cloud configuration posture.
- D) **KMS** for Shadow IT/DLP; **RBAC** for cloud configuration posture.

<details>
<summary><b>Show Answer & Explanation</b></summary>

**Correct Answer: A — CASB for Shadow IT/DLP; CSPM for cloud configuration posture.**  
**CASB** sits between users and cloud/SaaS apps to discover Shadow IT and enforce DLP/access rules. **CSPM** audits cloud control planes (buckets, security groups, encryption settings) for misconfigurations and compliance drift.

</details>

---

## Related Repository Resources

- [🔐 GitHub Security & DevSecOps Guide](../../GitHub_Security/README.md) — OIDC federation, secret scanning, and CI/CD pipeline hardening
- [📖 CEH v13 Curriculum Hub](../README.md) — All 20 modules and phase roadmap
- [🎯 CEH Exam Pattern & 50 Practice Questions](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) — Full blueprint breakdown and mock questions
- [⬅️ Module 18 — IoT & OT Hacking](../Module%2018/README.md) • [➡️ Module 20 — Cryptography](../Module%2020/README.md)

---

<div align="center">

[⬅️ Previous: Module 18 — IoT & OT Hacking](../Module%2018/README.md) | [📖 CEH Hub](../README.md) | [🎯 Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) | [Next: Module 20 — Cryptography ➡️](../Module%2020/README.md)

</div>
