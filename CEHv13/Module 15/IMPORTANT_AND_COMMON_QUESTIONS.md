<div align="center">

# ⭐ CEH v13 — Module 15: Important & Commonly Tested Questions
### SQL Injection (Safe Conceptual Study) • High-Yield Blueprint Concepts • Exam Traps

[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!IMPORTANT]
> **Blueprint v5.0 Weightage:** **Domain 5 — Web Application Hacking (`18 / 125 questions` • `14.4%` • HIGH Priority)**, shared across Modules 13–15. Written strictly **AV-clean and conceptual** (zero raw attack strings). Items summarize **commonly tested concepts**—never leaked or guaranteed verbatim exam questions.

---

## 1. High-Yield Facts & Definitions Table

| Concept | Key Definition / Exam Anchor |
| :--- | :--- |
| **Root Cause** | Mixing untrusted user input directly into SQL command text |
| **#1 Primary Exam Fix** | **Parameterized Queries / Prepared Statements** (bound parameters) |
| **Dynamic Identifiers** | `ORDER BY` columns / `ASC`/`DESC` → **immutable server-side allowlist** |
| **In-Band: Error-Based** | Reads verbose DB errors returned directly in the response |
| **In-Band: UNION-Based** | Merges matching-column query results into page output |
| **Blind: Boolean-Based** | Infers True/False from subtle page-content changes |
| **Blind: Time-Based** | Infers True/False from deliberate response latency |
| **Out-of-Band (OOB)** | Separate DNS/HTTP callback from DB → stopped by **egress blocking** |
| **Second-Order (Stored)** | Saved first, concatenated unsafely later in a separate workflow |
| **NoSQL Injection** | Unvalidated JSON operator objects manipulating document-DB queries |
| **Default RDBMS Ports** | MySQL **`3306`** • MSSQL **`1433`** • PostgreSQL **`5432`** • Oracle **`1521`** |

---

## 2. 12 Important & Commonly Tested Questions (With Clear Answers)

1. **What single control is the primary fix for SQL Injection?**  
   **Parameterized queries (prepared statements)** — they strictly separate SQL code structure from user data values at the driver protocol level.
2. **Why do WAFs or regex blocklists fail as a primary SQLi fix?**  
   Encoding/syntax variations bypass fragile pattern lists; only structural query separation fixes the root cause.
3. **Why can't `ORDER BY` column names use bound parameter placeholders?**  
   Placeholders pass literal *data*, not SQL identifiers/keywords—validate dynamic column names against a **strict server-side allowlist**.
4. **How do you recognize Time-Based Blind SQLi?**  
   No visible errors and identical page text, yet measurable latency delays appear only on true conditions.
5. **How does Second-Order SQLi hide from basic single-page tests?**  
   Input is saved cleanly first and triggers later inside a separate admin/reporting query.
6. **How do defenders stop Out-of-Band (OOB) SQLi callbacks?**  
   Block unnecessary outbound Internet egress directly from the database server tier.
7. **Are NoSQL databases like MongoDB immune to injection?**  
   No—passing raw unvalidated user JSON query operators directly into lookups allows query logic manipulation.
8. **What are the 4 classic RDBMS default TCP ports to memorize?**  
   MySQL **`3306`**, MSSQL **`1433`**, PostgreSQL **`5432`**, Oracle **`1521`**.
9. **Why does Least Privilege matter even if an app uses prepared statements?**  
   If any raw query slips through later, a limited DB account prevents full database/admin takeover.
10. **Can ORMs still introduce SQL injection?**  
    Yes—whenever developers bypass parameterized ORM methods and concatenate raw untrusted strings manually.
11. **Why suppress raw DB error messages externally?**  
    They leak DB engine version, table names, and column hints useful for fingerprinting.
12. **What defensive monitoring tool spots abnormal database query patterns?**  
    **DAM (Database Activity Monitoring)** paired with private subnet isolation and WAF layers.

---

## 3. Top 5 Common Exam Traps

| Common Mistake | Correct Exam Fact |
| :--- | :--- |
| Picking regex/input-validation over prepared statements | **Prepared statements** are ALWAYS the #1 primary SQLi fix |
| Confusing Time-Based Blind with Error-Based | Errors = In-band; latency with *no* error = **Time-Based Blind** |
| Assuming ORMs guarantee 100% safety | Raw string queries inside ORMs remain vulnerable |
| Forgetting default DB ports | MySQL `3306`, MSSQL `1433`, PostgreSQL `5432`, Oracle `1521` |
| Thinking NoSQL cannot be injected | Unvalidated query operator objects enable **NoSQL injection** |

---

## 4. Must-Memorize Quick Checklist

- [ ] **Defense stack:** Prepared Statements → Allowlists (`ORDER BY`) → Least Privilege → No raw errors → Egress block → DAM/WAF
- [ ] **Taxonomy:** In-Band (Error, UNION) • Blind (Boolean, Time) • Out-of-Band • Second-Order
- [ ] **Ports:** `1433` (MSSQL) • `1521` (Oracle) • `3306` (MySQL) • `5432` (PostgreSQL)

---

<div align="center">

**[📖 Module Notes](./README.md) • [🎯 30-Q Practice Exam](./PRACTICE_EXAM.md) • [🏠 CEH Hub](../README.md)**

</div>
