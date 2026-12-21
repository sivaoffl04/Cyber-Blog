<div align="center">

# 🎯 CEH v13 — Module 15: SQL Injection Practice Examination
### 30 Original Conceptual Exam-Style Questions • 20 MCQs • 5 Scenarios • 5 Concept-Differentiation Items

[📖 Module Notes](./README.md) • [⭐ Important & Common Questions](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [🏠 CEH Hub](../README.md) • [🗺️ Master Exam Guide](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

</div>

---

> [!NOTE]
> **Study Instructions:** These **30 original, educational, AV-clean conceptual questions** align with **CEH Exam Blueprint v5.0 — Domain 5: Web Application Hacking (`18 / 125`, `14.4%`, shared across Modules 13–15)**. No raw attack payloads are included. Attempt every item before reading the conceptual review at the end. All example addresses use reserved **RFC 5737** ranges.

---

## Part A — 20 Multiple-Choice Questions

**Q1.** What is the **fundamental architectural cause** of Structured Query Language Injection (SQLi)?
- A) Slow network cables
- B) Mixing untrusted user input directly into command syntax so the database parser treats data as executable instructions
- C) Using encrypted HTTPS connections
- D) Turning on database audit logs

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 001</b></summary>

**Concept Review:** Mixing untrusted values straight into SQL command text blurs the boundary between program structure and literal data inside the database parser.

</details>

**Q2.** What is the **single MOST effective, primary defense** against SQL Injection across programming languages?
- A) Hiding error pages behind custom themes
- B) Parameterized queries (prepared statements with bound parameters)
- C) Changing the database TCP port number
- D) Filtering quotes only in client-side JavaScript

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 002</b></summary>

**Concept Review:** Parameterized queries compile the fixed SQL template separately from bound values, stopping untrusted input from altering query structure.

</details>

**Q3.** Which SQLi class returns results directly within the **same HTTP response** by triggering visible database syntax or type errors?
- A) Error-based in-band SQLi
- B) Time-based blind SQLi
- C) Out-of-band DNS SQLi
- D) Physical hardware fault

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 003</b></summary>

**Concept Review:** Error-based in-band techniques observe verbose engine messages returned straight inside the active HTTP response.

</details>

**Q4.** Which SQLi class combines rows from a separate read query with the page's normal output when column counts match?
- A) UNION-based in-band SQLi
- B) Boolean blind SQLi
- C) Cache poisoning
- D) ARP spoofing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 004</b></summary>

**Concept Review:** UNION-based in-band techniques merge compatible extra query results directly into the rendered application response.

</details>

**Q5.** When a web page prints **zero errors and zero extra rows**, yet returns *true/false* differences (such as *"found"* vs. *"not found"*), which SQLi category is indicated?
- A) Error-based SQLi
- B) Boolean-based blind (inferential) SQLi
- C) Out-of-band HTTP SQLi
- D) Stored XSS

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 005</b></summary>

**Concept Review:** Boolean inferential checks observe binary behavioral changes when no direct query data or errors appear.

</details>

**Q6.** How is **time-based blind SQLi** inferred during an authorized assessment?
- A) Reading database passwords directly in HTTP headers
- B) Observing intentional measurable response-latency differences when a conditional check evaluates true vs. false
- C) Listening to fan noise in a datacenter
- D) Scanning wireless beacon frames

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 006</b></summary>

**Concept Review:** Time-based inferential checks detect conditional truth values exclusively via measurable server response latency.

</details>

**Q7.** When direct and timing feedback are both unavailable, which SQLi channel uses separate external callbacks (such as DNS lookups)?
- A) Out-of-band (OOB) SQLi
- B) In-band error-based SQLi
- C) Layer 2 MAC flooding
- D) Session fixation

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 007</b></summary>

**Concept Review:** Out-of-band channels rely on secondary external callbacks (such as DNS/HTTP) when normal response timing is unobservable.

</details>

**Q8.** Which defensive network control directly shuts down **out-of-band DNS/HTTP SQLi callbacks** from a database server?
- A) Disabling TLS encryption
- B) Blocking unnecessary outbound (egress) internet traffic from the database tier
- C) Granting the DB service account admin rights
- D) Enabling directory listing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 008</b></summary>

**Concept Review:** Preventing unnecessary outbound database egress breaks secondary callback channels entirely.

</details>

**Q9.** What defines **second-order (stored) SQLi**?
- A) Input is submitted safely first and stored, then later concatenated unsafely into a separate backend query or report
- B) Two browsers load the same CSS file
- C) A backup drive fills up twice
- D) A query uses two tables legitimately

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 009</b></summary>

**Concept Review:** Second-order flaws trigger downstream when previously persisted data is later concatenated unsafely into another query.

</details>

**Q10.** Why can **dynamic SQL identifiers** such as `ORDER BY` column names or `ASC`/`DESC` directions *not* rely purely on bound value placeholders?
- A) Bound parameters carry literal data values, not SQL grammar keywords or identifiers; use strict server-side allowlists instead
- B) Databases forbid sorting completely
- C) TLS blocks `ORDER BY` clauses
- D) Allowlists disable indexing

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 010</b></summary>

**Concept Review:** SQL placeholders bind literal data only; dynamic structural names require strict server-side allowlists.

</details>

**Q11.** Why do **blocklist (regex keyword) filters** routinely fail as a standalone SQLi defense?
- A) They block HTTPS certificates
- B) Encoding variations, comments, and unexpected syntax contexts bypass fragile pattern lists easily
- C) They prevent database backups
- D) Databases ignore parameterized queries when regex exists

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 011</b></summary>

**Concept Review:** Pattern-based blocklists struggle against encoding, comment, and syntax variations, leaving core parser risk intact.

</details>

**Q12.** Which **Object-Relational Mapping (ORM)** practice can reintroduce SQL injection risk?
- A) Using built-in safe query builders with bound values
- B) Bypassing the ORM to build raw concatenated query strings from untrusted input
- C) Mapping tables with typed models
- D) Applying least-privilege database roles

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 012</b></summary>

**Concept Review:** ORMs stay safe only when using parameterized builders; dropping down to raw string concatenation reopens injection risk.

</details>

**Q13.** What does **principle of least privilege** mean for a web application's database account?
- A) Connecting every app as global superuser (`root`/`sa`)
- B) Granting only the exact table-level read/write permissions the application requires
- C) Disabling authentication locally
- D) Sharing one admin password across all microservices

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 013</b></summary>

**Concept Review:** Scoping database accounts strictly to required tables/operations limits blast radius if any query flaw slips through.

</details>

**Q14.** Why can **NoSQL databases** (such as document stores) still suffer injection flaws?
- A) They secretly run Telnet internally
- B) Passing raw untrusted JSON query operator objects directly into database lookups can alter query logic
- C) They cannot use TLS
- D) They ignore RAM limits

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 014</b></summary>

**Concept Review:** Non-relational APIs remain vulnerable whenever untrusted operator structures flow straight into query objects.

</details>

**Q15.** What is the default TCP port for **MySQL / MariaDB**?
- A) `1433`
- B) `3306`
- C) `5432`
- D) `1521`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 015</b></summary>

**Concept Review:** MySQL/MariaDB listens by default on TCP `3306` and should remain isolated from public networks.

</details>

**Q16.** What is the default TCP port for **PostgreSQL**?
- A) `1433`
- B) `3306`
- C) `5432`
- D) `1521`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 016</b></summary>

**Concept Review:** PostgreSQL listens by default on TCP `5432`, enforcing parameterized queries and least-privilege roles.

</details>

**Q17.** What is the default TCP port for **Microsoft SQL Server (MSSQL)**?
- A) `1433`
- B) `3306`
- C) `5432`
- D) `1521`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 017</b></summary>

**Concept Review:** Microsoft SQL Server defaults to TCP `1433` and requires private network placement plus disabled unnecessary features.

</details>

**Q18.** What is the default TCP port for **Oracle Database** listener?
- A) `1433`
- B) `3306`
- C) `5432`
- D) `1521`

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 018</b></summary>

**Concept Review:** Oracle database listeners default to TCP `1521` and must sit behind strict network segmentation.

</details>

**Q19.** Why should production web applications **suppress raw database error messages** externally?
- A) Raw errors leak database engine type, versions, table structures, and column hints useful for reconnaissance
- B) Raw errors disable cookies
- C) Suppressed errors replace prepared statements
- D) Databases stop logging internally

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 019</b></summary>

**Concept Review:** Suppressing detailed database errors removes easy schema/version reconnaissance clues while keeping internal diagnostics logged privately.

</details>

**Q20.** Which monitoring layer inspects database traffic directly to spot anomalous query shapes and unauthorized bulk reads?
- A) Database Activity Monitoring (DAM)
- B) Wireless access point beacons
- C) DHCP relay agents
- D) Display screen savers

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 020</b></summary>

**Concept Review:** Database Activity Monitoring observes query patterns directly to flag abnormal access volume or unexpected structural changes.

</details>

---

## Part B — 5 Scenario-Based Questions

**Q21.** A login handler at `192.0.2.25` constructs its lookup query by concatenating the submitted username straight into a SQL command string. What code change eliminates the vulnerability permanently?
- A) Switch to parameterized prepared statements binding the username as a typed data literal
- B) Add a client-side alert warning users not to type punctuation
- C) Change HTTP error codes to `200 OK`
- D) Increase database connection pool size

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 021</b></summary>

**Concept Review:** Binding untrusted login values via prepared statements fixes concatenation root cause structurally rather than masking symptoms.

</details>

**Q22.** A development team adds a dynamic table-sort dropdown (`sort=price`). Since column names cannot be bound as literal values, what safe coding pattern protects the query?
- A) Concatenate the dropdown text straight into `ORDER BY`
- B) Map allowed sort strings through an immutable server-side allowlist before building the clause
- C) Base64-encode the column name in JavaScript
- D) Remove indexes on the table

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 022</b></summary>

**Concept Review:** Immutable server-side allowlists safely validate dynamic SQL identifiers that bound parameters cannot represent.

</details>

**Q23.** During an authorized audit of an internal reporting tool (`198.51.100.18`), a profile name saves cleanly on signup, then later breaks an admin billing summary report with a SQL syntax error. What class of flaw is occurring?
- A) Second-order (stored) SQL injection
- B) Wireless Evil Twin attack
- C) Layer 2 MAC flooding
- D) HTTP cache header drift

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 023</b></summary>

**Concept Review:** Delayed triggering inside a separate reporting job defines second-order SQL injection.

</details>

**Q24.** A web application already uses parameterized queries, yet security leadership asks for defense-in-depth protections around the database tier (`203.0.113.14`). Which set complements prepared statements best?
- A) Least-privilege DB account, private subnet isolation, egress blocking, error suppression, and DAM/WAF monitoring
- B) Exposing database ports publicly for easier administration
- C) Connecting with the superuser account for speed
- D) Removing all database audit logs

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 024</b></summary>

**Concept Review:** Combining least privilege, isolation, egress controls, suppressed errors, and DAM/WAF creates layered database resilience.

</details>

**Q25.** Automated dynamic testing flags zero SQL syntax errors on a search form, yet responses consistently take several seconds longer only under specific conditional checks. Which testing classification matches?
- A) Time-based blind SQLi
- B) Out-of-band UDP amplification
- C) Error-based in-band SQLi
- D) Clickjacking

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 025</b></summary>

**Concept Review:** Latency changes without visible errors or content shifts characterize time-based inferential SQLi.

</details>

---

## Part C — 5 Concept-Differentiation Questions

**Q26.** How does **in-band SQLi** differ from **blind (inferential) SQLi**?
- A) In-band returns data/errors visibly within the same response; blind returns no direct data, forcing true/false or timing inference
- B) Blind SQLi requires physical access to the server room
- C) In-band affects only NoSQL databases
- D) Both expose full table dumps immediately on screen

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 026</b></summary>

**Concept Review:** Direct same-channel output defines in-band SQLi; indirect true/false or timing deduction defines blind SQLi.

</details>

**Q27.** How does **boolean-based blind** differ from **time-based blind** SQLi?
- A) Boolean-based reads subtle content differences (true vs. false pages); time-based measures deliberate response delays
- B) Time-based prints raw stack traces
- C) Boolean-based uses DNS callbacks
- D) Both require identical visible error text

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 027</b></summary>

**Concept Review:** Content change differentiates boolean blind checks from delay-based timing inference.

</details>

**Q28.** How does **prepared statement binding** differ from **input blocklisting**?
- A) Prepared statements separate code and data structurally in the DB protocol; blocklists merely filter text patterns that variants can bypass
- B) Blocklists fix SQLi permanently while prepared statements are optional
- C) Both operate strictly inside the user's web browser
- D) Prepared statements replace all authentication

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 028</b></summary>

**Concept Review:** Structural protocol separation beats fragile text-pattern filtering consistently across languages and encodings.

</details>

**Q29.** How does **first-order SQLi** differ from **second-order SQLi**?
- A) First-order triggers immediately in the same request; second-order stores input first and executes unsafely in a later query context
- B) Second-order requires two database engines
- C) First-order never involves HTTP
- D) Both always trigger on signup pages only

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 029</b></summary>

**Concept Review:** Immediate single-request impact marks first-order injection; deferred trigger from stored input marks second-order injection.

</details>

**Q30.** How does **classic SQL injection** differ from **NoSQL operator injection**?
- A) SQLi abuses relational query string parsing; NoSQL injection abuses structured JSON/operator queries passed without validation
- B) NoSQL databases are completely immune to all input manipulation
- C) SQLi affects only mobile apps
- D) Both require ICMP echo packets

<details>
<summary><b>🔍 View Answer Key &amp; Concept Review for Question 030</b></summary>

**Concept Review:** Both exploit untrusted input influencing query semantics—via concatenated SQL text versus unvalidated NoSQL operator objects.

</details>

---

## Complete Answer Key and Detailed Explanations

> **Inline Reviews Enabled:** Click the collapsible **`🔍 View Answer Key & Concept Review for Question XXX`** toggle directly beneath each question above (`Q1`–`Q30`) to inspect its concise underlying security mechanism.

---

<div align="center">

**[⬅️ Module 14 Exam](../Module%2014/PRACTICE_EXAM.md) • [📖 Module Notes](./README.md) • [⭐ Important Qs](./IMPORTANT_AND_COMMON_QUESTIONS.md) • [➡️ Module 16 Exam](../Module%2016/PRACTICE_EXAM.md)**

</div>
