<div align="center">

# ⭐ CEH v13 — Module 19: Important & Commonly Tested Questions
### Cloud Computing • High-Yield Blueprint Concepts • Exam Traps • Quick Checklist

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 8 — Cloud Computing (`6 / 125 questions` • `4.8%` • Compact Priority)**. Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **Shared Responsibility** | Provider = security **OF** the cloud • Customer = **data, IAM** (+ OS in IaaS!) |
| **#1 Cloud Risk** | **Misconfigurations** (public S3/Blob/GCS buckets, open SGs, wildcard IAM) |
| **Metadata Endpoint** | **`169.254.169.254`** — protect with **IMDSv2** (`PUT` token + hop limit) |
| **Container Escape Risks** | `privileged: true` • mounting `/var/run/docker.sock` • unencrypted `etcd` |
| **K8s Controls** | RBAC • `NetworkPolicies` • Pod Security Standards • **OPA / Kyverno** |
| **CI/CD Auth** | **OIDC federation** (short-lived tokens instead of static IAM keys) |
| **CSPM / CWPP / CIEM** | **Config** posture / **Runtime** workloads / **IAM** entitlements |
| **CNAPP / CASB** | Unified CSPM+CWPP+CIEM / SaaS & Shadow IT broker |
| **Audit Tools** | `ScoutSuite`, `Prowler`, `Trivy`, CloudTrail + GuardDuty |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **In IaaS, PaaS, and SaaS, what does the customer ALWAYS own?**  
   **Customer data, IAM policies, MFA, and access governance.**
2. **Who patches the guest OS inside an IaaS virtual machine?**  
   The **customer** (in PaaS/SaaS, the provider patches the OS).
3. **What is the #1 root cause of cloud breaches?**  
   **Misconfigurations** (public buckets, open `0.0.0.0/0` rules, overly wide IAM roles).
4. **How do CSPM, CWPP, CIEM, and CNAPP differ?**  
   **CSPM** = configs; **CWPP** = runtime workloads; **CIEM** = excessive IAM rights; **CNAPP** = all three unified!
5. **What mitigates SSRF against `169.254.169.254`?**  
   **AWS IMDSv2** (`PUT` session token + hop limit) + strict outbound allowlists.
6. **Why is `privileged: true` or mounting `/var/run/docker.sock` dangerous?**  
   It exposes host-level privileges enabling straightforward **container escape** to the node.
7. **How do Kubernetes teams block bad pod configs automatically?**  
   Admission controllers (**OPA / Kyverno**) enforcing **Pod Security Standards (`restricted`)**.
8. **Why prefer OIDC in CI/CD pipelines over static cloud keys?**  
   Eliminates permanent leaked keys by issuing short-lived workflow-scoped tokens.
9. **What tool detects Shadow IT and enforces SaaS DLP?**  
   **CASB** (Cloud Access Security Broker).
10. **What protects data inside public storage buckets even if ACLs drift?**  
    Account-level **Block Public Access** + **KMS encryption** + **CSPM** drift alerting.
11. **Why must Kubernetes `etcd` be encrypted and isolated?**  
    `etcd` stores entire cluster state and **Secrets**.
12. **Which tools audit cloud posture read-only against CIS benchmarks?**  
    **`ScoutSuite`**, **`Prowler`**, and **`Trivy`** (for containers/IaC).

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Thinking "cloud provider secures everything" | Customer ALWAYS owns **data, IAM & access** |
| Confusing CSPM with CWPP | **CSPM** = configs; **CWPP** = runtime |
| Naming a bucket privately instead of blocking ACLs | Enable **Block Public Access** + IAM least priv |
| Storing static IAM keys in GitHub repos | Use **OIDC federation** |
| Leaving `etcd` or Docker socket exposed | Encrypt `etcd`; never mount Docker socket in untrusted pods |

---

## 4. Must-Memorize Quick Checklist

- [ ] **Shared Responsibility:** OF (provider) vs. IN (customer)
- [ ] **Acronyms:** `CSPM`, `CWPP`, `CIEM`, `CNAPP`, `CASB`, `OIDC`, `IMDSv2`
- [ ] **K8s hardening:** `RBAC`, `NetworkPolicies`, `OPA/Kyverno`, rootless images, `Trivy`, encrypted `etcd`

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
