# CEH v13 — Module 09: Social Engineering — Important & Common Questions

[Module 09 Guide](./README.md) • [Practice Exam](./PRACTICE_EXAM.md) • [CEH v13 Hub](../README.md) • [Master Exam Pattern](../CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md)

---

## Blueprint v5.0 Honest Framing

- **Domain:** **Domain 4 — Network and Perimeter Hacking**
- **Official Weight:** **`30 / 125 questions (24.0% / 24%)`** — **HIGH #1 Priority** *(largest domain on the `312-50` exam, shared across Modules 08–12)*
- **Scope Note:** Official EC-Council questions are confidential. Items below reflect publicly mapped Blueprint v5.0 concepts, original exam-style wording, and high-yield defensive distinctions.

---

## High-Yield Facts Table

| Concept | Core Mechanism / Exam Anchor | Primary Control |
| :--- | :--- | :--- |
| **Cialdini's 6 Principles** | Authority, Scarcity/Urgency, Social Proof, Reciprocity, Liking, Consistency | Pause, verify out-of-band, dual approval |
| **Phishing → Spear → Whaling** | Bulk generic → role-tailored → C-suite targeted | DMARC `p=reject`, FIDO2 MFA, training |
| **Clone Phishing** | Real prior email copied with swapped link/attachment | Thread check, sandboxing, callback |
| **BEC (Business Email Compromise)** | Spoofed/hijacked exec or vendor inbox; often zero malware/links | Known-number callback + dual sign-off |
| **Vishing / Smishing / Quishing** | Voice/VoIP, SMS text, QR code image bypasses mail scanners | Hang up & call back, QR decoding, mobile defense |
| **Pretexting / Baiting / Quid Pro Quo** | Fake storyline / enticing item (USB) / favor-for-access trade | ID checks, disable USB autorun, policy |
| **Watering Hole / Honey Trap** | Compromised niche site / personal romance lure | Browser isolation, insider awareness |
| **Tailgating vs. Piggybacking** | Without consent vs. with conscious consent | Interlocking mantrap + one-badge rule |
| **Insider Threats** | Malicious (intentional), Negligent (error), Compromised (hijacked ID) | Least privilege, DLP, FIDO2, UEBA |
| **AI Deepfakes** | Voice clones, fake video meetings, LLM-crafted lures | Pre-shared passphrase + out-of-band callback |
| **SPF / DKIM / DMARC / BIMI** | IP auth / signature integrity / alignment + policy / verified logo | `p=reject` (required `quarantine`/`reject` for BIMI) |
| **FIDO2 / WebAuthn** | Hardware/passkey signature bound to legitimate domain origin | Blocks AiTM proxies & OTP relay |

---

## 12 Important & Commonly Tested Questions

**1. What are Robert Cialdini's 6 principles of influence, and how do exams signal them?**
Authority (executive/legal orders), Scarcity/Urgency (tight deadline or loss threat), Social Proof ("everyone else already did it"), Reciprocity (returning a favor), Liking (friendly rapport), and Consistency (honoring a prior small commitment).

**2. How do bulk phishing, spear phishing, whaling, and clone phishing differ?**
Bulk phishing blasts generic lures widely; spear phishing tailors research to one group/person; whaling targets C-suite executives; clone phishing duplicates a legitimate prior message with a swapped payload.

**3. Why can Business Email Compromise (BEC) bypass malware scanners?**
BEC typically relies on social pretexting over plain text—impersonating an executive or vendor to reroute wires—without malicious links or executable attachments.

**4. What differentiates vishing, smishing, and quishing?**
Vishing uses spoofed voice or VoIP calls, smishing uses SMS/text lures, and quishing hides URLs inside QR code images that evade desktop text scanners and often open on unmanaged phones.

**5. How do pretexting, baiting, and quid pro quo work?**
Pretexting fabricates a credible scenario to extract data, baiting exploits curiosity via an enticing drop (such as a labeled USB drive), and quid pro quo trades a fake favor or service for access.

**6. What distinguishes a watering hole attack from a honey trap?**
A watering hole compromises a legitimate website frequently visited by a target group, whereas a honey trap builds a fake romantic or personal relationship to gain leverage or secrets.

**7. What is the single exam distinction between tailgating and piggybacking?**
Consent: tailgating enters behind an authorized person without their knowledge; piggybacking enters with their willing permission. An interlocking mantrap defeats both.

**8. How are malicious, negligent, and compromised insiders separated?**
Malicious insiders act with hostile intent, negligent insiders make honest mistakes, and compromised insiders have valid accounts controlled externally via stolen credentials or session tokens.

**9. How do AI deepfakes change social engineering risk, and what defeats them?**
Voice cloning and synthetic video make impersonation realistic at scale; Caller ID and trivia questions fail. Disconnecting and performing an out-of-band callback to a pre-registered directory number neutralizes the deception.

**10. What specific role does each record in SPF, DKIM, DMARC, and BIMI play?**
SPF authorizes sending IPs for the envelope domain, DKIM cryptographically verifies header/body integrity, DMARC aligns the visible `From:` domain and sets enforcement (`p=none`/`quarantine`/`reject`), and BIMI displays a verified logo only when DMARC is enforced.

**11. Why is FIDO2/WebAuthn preferred over SMS OTP and push MFA?**
FIDO2/WebAuthn ties cryptographic signatures directly to the legitimate site origin, stopping Adversary-in-the-Middle (AiTM) proxies, SIM swaps, and push fatigue automatically.

**12. Why does a zero-blame reporting culture matter during phishing incidents?**
Punishing honest mistakes delays disclosure, widening exposure; non-punitive one-click reporting shrinks detection and containment time.

---

## Top 5 Common Exam Traps

1. **Swapping tailgating and piggybacking:** Holding a door willingly out of politeness is **piggybacking**, not tailgating.
2. **Choosing `p=none` or BIMI alone for spoofing prevention:** Only **DMARC `p=reject`** drops unaligned spoofed messages; BIMI requires enforced DMARC first.
3. **Picking SMS OTP as "phishing-resistant MFA":** Real-time AiTM proxies capture OTPs and TOTP codes; **FIDO2/WebAuthn** is the phishing-resistant standard.
4. **Trusting Caller ID or security questions against deepfakes:** Both fail under spoofing and OSINT; always pick **out-of-band callback verification**.
5. **Mislabeling accidental mistakes as malicious insiders:** Misdirected PII emails by loyal staff indicate a **negligent insider** (remediated via DLP and training).

---

## Must-Memorize Quick Checklist

- [ ] Recall all 6 Cialdini triggers plus the urgency cue
- [ ] Differentiate Phishing, Spear, Whaling, Clone, BEC
- [ ] Differentiate Vishing, Smishing, Quishing
- [ ] Remember **Consent** = Piggybacking vs. **No consent** = Tailgating → **Mantrap**
- [ ] Separate Malicious, Negligent, and Compromised insiders
- [ ] Know SPF / DKIM / DMARC (`p=reject`) / BIMI dependency order
- [ ] Pick **FIDO2/WebAuthn** for phishing-resistant MFA
- [ ] Pick **out-of-band callback** + **dual approval** against BEC and AI deepfakes

---

<div align="center">

[Module 09 Guide](./README.md) | [Practice Exam](./PRACTICE_EXAM.md) | [Prev: Module 08 Important Qs](../Module%2008/IMPORTANT_AND_COMMON_QUESTIONS.md) | [Next: Module 10 Important Qs](../Module%2010/IMPORTANT_AND_COMMON_QUESTIONS.md)

</div>
