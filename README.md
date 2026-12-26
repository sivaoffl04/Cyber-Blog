<div align="center">

![CYBER-BLOG | Security Engineering, Offensive Operations & SOC Threat Hunting](./assets/images/cyber_blog_main_banner.jpg)

# 🛡️ CYBER-BLOG 🛡️
### Offensive Operations • Defensive Engineering • Threat Hunting • DevSecOps • Mobile Security

[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20Android-0078D4?style=for-the-badge&logo=linux)](https://github.com/sivaoffl04/Cyber-Blog)
[![MITRE](https://img.shields.io/badge/Framework-MITRE%20ATT%26CK-orange?style=for-the-badge&logo=target)](https://attack.mitre.org/)
[![NIST](https://img.shields.io/badge/Standard-NIST%20SP%20800--61-blue?style=for-the-badge&logo=shield)](https://csrc.nist.gov/)
[![CIS](https://img.shields.io/badge/Benchmark-CIS%20GitHub%20v1.0-005571?style=for-the-badge&logo=github)](https://www.cisecurity.org/)
[![OWASP](https://img.shields.io/badge/Mobile-OWASP%20MASVS-red?style=for-the-badge&logo=owasp)](https://mas.owasp.org/)
[![Status](https://img.shields.io/badge/Status-Actively%20Maintained-success?style=for-the-badge&logo=git)](https://github.com/sivaoffl04/Cyber-Blog)

<p align="center">
  <b>A comprehensive, production-grade cybersecurity knowledge base, hands-on lab walkthroughs, tool masterclasses, DevSecOps hardening guides, and detection engineering playbooks.</b>
</p>

[📚 Tool Masterclasses](#tool-masterclasses) • [🎓 CEH v13 Masterclass](./CEHv13/README.md) • [🔬 Security Research](./Research/README.md) • [🔎 OSINT Masterclass](#open-source-intelligence-osint--threat-reconnaissance) • [🔒 GitHub Security & DevSecOps](#github-security--devsecops-masterclass) • [🎯 Hands-on Lab Solutions](#hands-on-lab-walkthroughs-ine--attackdefense) • [🍪 Case Studies](./Case%20Study/README.md) • [👥 Security Teams](#security-team-operations) • [🛡️ SOC & Incident Response](#soc-detection-engineering--incident-response) • [📱 Mobile Pentesting](#android-application-penetration-testing) • [🤝 Contribute](./CONTRIBUTING.md)

</div>

---

# 📖 About This Repository

Welcome to **Cyber-Blog**! 👋

This repository is my central cybersecurity research blog and operational knowledge base. Rather than high-level summaries or basic command cheat sheets, every guide in this repository is built as an **in-depth, production-ready masterclass**—grounded in low-level protocol mechanics, source code analysis, realistic attack tradecraft, detection engineering (Sigma rules), CI/CD pipeline hardening, and enterprise defense playbooks.

Whether you are preparing for certifications (**CEH v13, eJPT, eCPPT, OSCP, BAP, CRTP, eCDFP, CySA+**), conducting authorized penetration testing engagements, or defending an enterprise SOC and cloud infrastructure, this repository provides deep, actionable knowledge.

---

# 🗺️ Repository Architecture & Ecosystem

```mermaid

flowchart TD
    Hub["🛡️ CYBER-BLOG ROOT"]
    
    Hub --> Tools["🧰 Tools Masterclasses\n(tools/)"]
    Hub --> Osint["🔎 OSINT & Recon\n(OSINT/)"]
    Hub --> GhSec["🔒 GitHub Security\n(GitHub_Security/)"]
    Hub --> CaseStudies["🍪 Case Studies\n(Case Study/)"]
    Hub --> SecTeams["👥 Security Teams\n(Security_Team/)"]
    Hub --> SOC["🛡️ SOC & Blue Team\n(SOC/)"]
    Hub --> Mobile["📱 Mobile Security\n(Android_pentest/)"]
    Hub --> Labs["🎯 Hands-on Labs\n(INE lab/)"]
    Hub --> CEH["🎓 CEH v13 Master Track\n(CEHv13/)"]
    Hub --> Research["🔬 Security Research\n(Research/)"]

    Research --> R1["Drone Hacking & UAV Security\n(Fundamentals → Pro)"]
    CaseStudies --> CS1["Genesis Market: Operation Cookie Monster"]
    CaseStudies --> CSS["Case Study Solutions & Reports\n(Case Study Solutions/)"]
    CEH --> CEHExam["Exam Pattern & 50 Practice Qs\n(Blueprint v5.0 / 312-50)"]
    CEH --> CEHP1["Phase 1: Modules 01-05\n(Foundations & Recon)"]
    CEH --> CEHP2["Phase 2: Modules 06-12\n(Network & Host Hacking)"]
    CEH --> CEHP3["Phase 3: Modules 13-18\n(Web, Wireless & IoT/OT)"]
    CEH --> CEHP4["Phase 4: Modules 19-20\n(Cloud & Cryptography)"]

    Tools --> T1["Nmap Complete Course"]
    Tools --> T2["John the Ripper Course"]
    Tools --> T3["Hashcat Complete Course"]
    Tools --> T4["Aircrack-ng Wi-Fi Course"]
    Tools --> T5["Kerberos Deep Dive & Lab Guide"]
    Tools --> T6["Metasploit Exploit Framework Guide"]


    Osint --> O1["OSINT Operational Framework & Playbook"]
    Osint --> O2["Infrastructure, Shodan & Censys"]
    Osint --> O3["GEOINT, EXIF & Video Forensics"]
    Osint --> O4["CTI, MISP, Dark Web & Blockchain"]

    GhSec --> G1["Real-World Incidents (Uber, Toyota, Codecov)"]
    GhSec --> G2["Secret Prevention (Gitleaks, Push Protection)"]
    GhSec --> G3["Pipeline Hardening (OIDC, SHA Pinning, CodeQL)"]

    SecTeams --> ST1["🔴 Red Team Operations"]
    SecTeams --> ST2["🔵 Blue Team Operations"]
    SecTeams --> ST3["🟣 Purple Team Methodology"]
    SecTeams --> ST4["⚖️ Red vs Blue Mindsets"]

    SOC --> S1["EDR, SIEM, SOAR & YARA Workflow"]
    SOC --> S2["NIST SP 800-61 Incident Response"]

    Mobile --> M1["Part 1: APK Reverse Engineering & MobSF"]
    Mobile --> M2["Part 2: Lab Setup, ADB & Rooting"]

    Labs --> L1["Kibana Event Logs I (Atomic Red Team)"]
    Labs --> L2["Kibana Event Logs II (UserHunter AD)"]
    Labs --> L3["Kibana Event Logs III (IIS Webshell & AppCmd)"]
    Labs --> L4["Log Anomaly Detection Basics (Web Telemetry)"]
    Labs --> L5["Compromised Credentials (Host Forensics)"]
    Labs --> L6["Malicious User Behaviour Analysis (Insider Threat)"]
    Labs --> L7["Apache Error Log Analysis (CID 140)"]
    Labs --> L8["Apache Access Log Analysis (CID 103)"]
    Labs --> L9["False Positive Validation (Wazuh & TheHive)"]
    Labs --> L10["Account Creation & PrivEsc (Wazuh & TheHive)"]
    Labs --> L11["PCAP Analysis With Zeek (Malware Forensics)"]
    Labs --> L12["Attack Emulation on ELK (HELK & Atomic Red Team)"]
    Labs --> L13["Kibana DNS Log Analysis (SecRepo CID 1191)"]
    Labs --> L14["ELK SSH Log Analysis (Multi-Server CID 1138)"]
    Labs --> L15["Threat Detection with Wazuh & Sysmon"]

    style Hub fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style Tools fill:#1e293b,stroke:#06b6d4,color:#fff
    style Osint fill:#1e293b,stroke:#00e5ff,stroke-width:2px,color:#fff
    style GhSec fill:#1e293b,stroke:#10b981,stroke-width:2px,color:#fff
    style SecTeams fill:#1e293b,stroke:#a855f7,color:#fff
    style SOC fill:#1e293b,stroke:#0ea5e9,color:#fff
    style Mobile fill:#1e293b,stroke:#f59e0b,color:#fff
    style Labs fill:#1e293b,stroke:#ef4444,color:#fff
    style CEH fill:#1e293b,stroke:#0078D4,stroke-width:2px,color:#fff
    style Research fill:#1e293b,stroke:#14b8a6,stroke-width:2px,color:#fff
```

---

# 📑 Complete Knowledge Base Index

| Category | Module / Topic | Core Technologies | Level | Direct Link |
| :--- | :--- | :--- | :---: | :---: |
| 🎓 **CEH v13** | **Master Curriculum Hub (All 20 Modules)** | ANSI 17024, 4-Phase Architecture, AI-Powered Hacking, 30 PDFs | All Levels | [Explore Hub](./CEHv13/README.md) |
| 🎓 **CEH v13** | **Exam Pattern, Blueprint v5.0 & 50 Practice Qs** | 312-50 (125 MCQs / 4h), Practical (20 / 6h), 9 Domains, Cheat Sheet | Exam Prep | [Open Guide](./CEHv13/CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md) |
| 🎓 **CEH v13** | **Modules 01–05: Foundations & Recon** | Ethical Hacking, OSINT, Scanning, Enumeration, Vuln Analysis | Phase 1 | [M01](./CEHv13/Module%2001/README.md) · [M02](./CEHv13/Module%2002/README.md) · [M03](./CEHv13/Module%2003/README.md) · [M04](./CEHv13/Module%2004/README.md) · [M05](./CEHv13/Module%2005/README.md) |
| 🎓 **CEH v13** | **Modules 06–12: Network & Host Hacking** | System Hacking, Malware, Sniffing, Social Eng, DoS, Sessions, IDS | Phase 2 | [M06](./CEHv13/Module%2006/README.md) · [M07](./CEHv13/Module%2007/README.md) · [M08](./CEHv13/Module%2008/README.md) · [M09](./CEHv13/Module%2009/README.md) · [M10](./CEHv13/Module%2010/README.md) · [M11](./CEHv13/Module%2011/README.md) · [M12](./CEHv13/Module%2012/README.md) |
| 🎓 **CEH v13** | **Modules 13–18: Web, Wireless & IoT/OT** | Web Servers/Apps, SQLi, Wi-Fi/WPA3, Mobile, IoT & SCADA/ICS | Phase 3 | [M13](./CEHv13/Module%2013/README.md) · [M14](./CEHv13/Module%2014/README.md) · [M15](./CEHv13/Module%2015/README.md) · [M16](./CEHv13/Module%2016/README.md) · [M17](./CEHv13/Module%2017/README.md) · [M18](./CEHv13/Module%2018/README.md) |
| 🎓 **CEH v13** | **Modules 19–20: Cloud & Cryptography** | IAM, Buckets, Docker/K8s, AES/RSA/ECC, Hashing, PKI & TLS 1.3 | Phase 4 | [M19](./CEHv13/Module%2019/README.md) · [M20](./CEHv13/Module%2020/README.md) |
| 🍪 **Case Study** | **Genesis Market: Operation Cookie Monster** | Identity-as-a-Service, Infostealers (RedLine/Vidar), Session Cookie Hijacking, EA Breach, Splunk, Python Triage | Advanced | [Explore](./Case%20Study/Genesis%20Market/README.md) |
| 🔬 **Solutions** | **Case Study Solutions & Forensic Reports** | Genesis Market, MGM Resorts, STUXNET Root-Cause & Remediation Blueprints | Advanced | [Explore](./Case%20Study%20Solutions/README.md) |
| 🔬 **Research** | **Drone Hacking & UAV Security Suite** | Fundamentals Report, 2019–2026 CVE & CISA Catalog (PX4, ArduPilot, DJI, Parrot, DDS), Authorized Security Tools Catalog | Fundamentals → Pro | [Module](./Research/Drone_Hacking/README.md) · [Report](./Research/Drone_Hacking/01_Fundamentals/Fundamentals_of_Drone_Hacking_and_UAV_Security.md) · [CVEs](./Research/Drone_Hacking/02_CVEs/Drone_CVE_and_Advisory_Catalog.md) · [Tools](./Research/Drone_Hacking/03_Tools/Drone_Security_Tools_Catalog.md) |
| 🔒 **Git & GitHub** | **How to Use Git & GitHub Securely** | Essential Commands, Git 4-Zones, Ed25519 SSH, `gh` CLI, Signed Commits | All Levels | [Explore](./GitHub_Security/How_to_Use_GitHub_Securely_Complete_Guide.md) |
| 🔒 **DevSecOps** | **GitHub Security & Hardening Masterclass** | Breach Case Studies (Uber/Toyota), Secret Scanning, Gitleaks, OIDC, Actions | All Levels | [Explore](./GitHub_Security/GitHub_Security_and_Hardening_Masterclass.md) |
| 🔎 **OSINT** | **Open Source Intelligence & Threat Reconnaissance** | Complete 20-Domain Framework: Shodan, Censys, Subfinder, Holehe, GEOINT, Dark Web, Crypto | Professional | [Explore](./OSINT/Over%20all%20OSINT/README.md) |
| 🧰 **Tools** | **Nmap Masterclass** | TCP/UDP Sockets, Raw Packets, NSE (Lua), Firewall Evasion | All Levels | [Explore](./tools/Nmap/README.md) |
| 🧰 **Tools** | **John the Ripper Masterclass** | Hash Cracking, Rule Mutation, Incremental, `*2john` Converters | All Levels | [Explore](./tools/John%20the%20ripper/README.md) |
| 🧰 **Tools** | **Hashcat Masterclass** | GPU Acceleration, Attack Modes (0,1,3,6,7), Cryptanalysis | All Levels | [Explore](./tools/Hashcat/README.md) |
| 🧰 **Tools** | **Aircrack-ng Wi-Fi Security** | 802.11 Frames, EAPOL 4-Way Handshake, WPA2/WPA3, PMF | All Levels | [Explore](./tools/Aircrack-ng/README.md) |
| 🧰 **Tools** | **Kerberos Identity Security** | RFC 4120, AS/TGS/AP Exchanges, SPNs, Kerberoasting (T1558.003), AS-REP Roasting, Rubeus, Event 4769 | All Levels | [Explore](./tools/Kerberos/README.md) |
| 🧰 **Tools** | **Metasploit Framework** | Modular Exploits, Aux Scanners, Meterpreter, msfvenom, SIEM EID 1/3 | All Levels | [Explore](./tools/Metasploit/README.md) |

| 🎯 **Labs** | **Kibana: Event Logs I (CID 1182)** | Sysmon EID 1, Atomic Red Team, LOLBAS, `schtasks`, `sdelete` | Hands-on | [Explore](./INE%20lab/Kibana%20Windows%20Event%20Logs%20I/README.md) |
| 🎯 **Labs** | **Kibana: Event Logs II (CID 1185)** | Sysmon EID 3, Active Directory, `Invoke-UserHunter`, LDAP/SMB | Hands-on | [Explore](./INE%20lab/Kibana%20Windows%20Event%20Logs%20II/README.md) |
| 🎯 **Labs** | **Kibana: Event Logs III (CID 1186)** | Sysmon EID 1, IIS Webshell, In-Memory XOR Decryption, `appcmd` | Hands-on | [Explore](./INE%20lab/Kibana%20Windows%20Event%20Logs%20III/README.md) |
| 🎯 **Labs** | **Kibana: DNS Log Analysis (CID 1191)** | SecRepo MACCDC 2012, Zeek DNS, AXFR Zone Transfer, Covert TXT, NXDOMAIN Storm | Hands-on | [Explore](./INE%20lab/Kibana%20DNS%20log%20analysis/README.md) |
| 🎯 **Labs** | **ELK: SSH Logs (CID 1138)** | OpenSSH Telemetry, Brute-Force Spray, Auth Failure, Timelion Spike, Pubkey Auth | Hands-on | [Explore](./INE%20lab/ELK%20SSH%20Logs/README.md) |
| 🎯 **Labs** | **Log Anomaly Detection (CID 141)** | Web Server Access Logs, Cardinality Profiling, RFC Violations, Outliers | Hands-on | [Explore](./INE%20lab/Log%20Anomaly%20Detection%20Basics/README.md) |
| 🎯 **Labs** | **Compromised Credentials** | Windows Security EID 4625/4624, Sysmon EID 3, SMB Password Spray | Hands-on | [Explore](./INE%20lab/Compromised%20Credentials/README.md) |
| 🎯 **Labs** | **Malicious User Behaviour** | Linux Credential Audit, ClamAV Malware Scan, Rogue Netcat Sockets | Hands-on | [Explore](./INE%20lab/Malicious%20User%20Behaviour%20Analysis/README.md) |
| 🎯 **Labs** | **Apache Error Log Analysis** | Web Server Error Telemetry, LFI Traversal, Basic Auth Spraying, 404s | Hands-on | [Explore](./INE%20lab/Apache%20Error%20Log%20Analysis%20Basics/README.md) |
| 🎯 **Labs** | **Apache Access Log Analysis** | Web Server Access Telemetry, Top Clients, User-Agents, CMS Brute Force | Hands-on | [Explore](./INE%20lab/Apache%20Log%20Analysis%20Basics/README.md) |
| 🎯 **Labs** | **False Positive Validation** | Wazuh v4.x, TheHive, Alert Triage, TLP/PAP, Case Escalation | Hands-on | [Explore](./INE%20lab/False%20Positive%20Validation%20Trusted%20Admin%20Brute-Force%20Detection/README.md) |
| 🎯 **Labs** | **Account Creation & PrivEsc** | Wazuh v4.x, TheHive, Sudoers, Multi-Stage Triage, L2 Escalation | Hands-on | [Explore](./INE%20lab/Account%20Creation%20&%20Privilege%20Escalation%20Attempt%20Detection/README.md) |
| 🎯 **Labs** | **PCAP Analysis With Zeek** | Zeek/Bro Engine, jq, Bumblebee C2, Cobalt Strike, Emotet Phishing | Hands-on | [Explore](./INE%20lab/PCAP%20Analysis%20With%20Zeek/README.md) |
| 🎯 **Labs** | **Attack Emulation & Detection on ELK** | HELK Platform, Invoke-AtomicTest, Winlogbeat→Kafka→ES, Kibana Discover | Hands-on | [Explore](./INE%20lab/Effectively%20Using%20the%20ELK%20Stack/README.md) |
| 🎯 **Labs** | **Detecting Abnormal Network Connections** | Wazuh SIEM v4.x, Sysmon EID 3, CDB List Port Whitelist, PTH & Reverse Shell | Hands-on | [Explore](./INE%20lab/Detecting%20Abnormal%20Network%20Connections%20With%20Wazuh/README.md) |
| 🎯 **Labs** | **SOC-1: Unusual PowerShell Execution** | ELK Stack, TheHive, 6-Layer Obfuscation Deobfuscation, Cobalt Strike C2 | Hands-on | [Explore](./INE%20lab/SOC-1%20Analyzing%20Unusual%20PowerShell%20Execution/README.md) |
| 🎯 **Labs** | **Detecting Mimikatz Threat with Wazuh** | Wazuh Manager, Sysmon EID 1/8/10, LSASS Memory Dumping, Level 12 Rules | Hands-on | [Explore](./INE%20lab/Detecting%20Mimikatz%20Threat%20Using%20Sysmon%20and%20Wazuh/README.md) |
| 🎯 **Labs** | **Detecting PsExec with Wazuh** | Wazuh SIEM, Sysmon Registry EID 12/13, Named Pipes EID 17/18, Lateral Movement | Hands-on | [Explore](./INE%20lab/Detecting%20PsExec%20with%20Wazuh/README.md) |
| 🎯 **Labs** | **Malware Fundamentals (LockBit 2.0)** | Static PE Triage, HxD, BinText, PE-Tree, VirusTotal, GPO Abuse, Libsodium | Hands-on | [Explore](./INE%20lab/Malware%20Fundamentals/README.md) |
| 🎯 **Labs** | **Threat Detection with Wazuh & Sysmon** | Wazuh Manager, Sysmon EID 1/8/10, Pass-The-Hash PsExec, Injection, Backdoor | Hands-on | [Explore](./INE%20lab/Threat%20Detection%20with%20Wazuh%20Sysmon/README.md) |
| 👥 **Teams** | **🔴 Red Team Operations** | C2 Infrastructure, Evasion, Lateral Movement, AD Exploitation | Intermediate | [Explore](./Security_Team/Red_Team/README.md) |
| 👥 **Teams** | **🔵 Blue Team Operations** | Threat Hunting, EDR Telemetry, SIEM Correlation, Hardening | Intermediate | [Explore](./Security_Team/Blue_Team/README.md) |
| 👥 **Teams** | **🟣 Purple Team Methodology** | Adversary Emulation, Telemetry Validation, Sigma Rules | Intermediate | [Explore](./Security_Team/Purple_Team/README.md) |
| 👥 **Teams** | **⚖️ Red vs Blue Team Dynamics** | Asymmetric Defense, Mental Models, Feedback Loops | Fundamental | [Explore](./Security_Team/Red_Team_vs_Blue_Team/README.md) |
| 🛡️ **SOC** | **Modern SOC Workflow** | CrowdStrike EDR, Splunk SIEM, Cortex XSOAR, YARA | Intermediate | [Explore](./SOC/EDR_SIEM_SOAR_YARA/README.md) |
| 🛡️ **SOC** | **NIST SP 800-61 Incident Response** | NIST CSF 2.0 Aligned, Containment, Eradication, RCA | Intermediate | [Explore](./SOC/NIST%20800-61/README.md) |
| 📱 **Mobile** | **Android Pentest Part 1** | APK Decompilation, DEX/Smali, JADX-GUI, MobSF, Manifest Audits | Beginner → Int | [Explore](./Android_pentest/Introduction,%20APK%20Analysis,%20JADX%20&%20MobSF/README.md) |
| 📱 **Mobile** | **Android Pentest Part 2** | Android Studio, ADB Commands, Magisk Rooting, Sandboxing | Beginner → Int | [Explore](./Android_pentest/Android%20Studio,%20ADB,%20Root%20&%20Non-Root%20Lab%20Setup/README.md) |
| 📱 **Mobile** | **Android Pentest Part 3** | Installing DIVA, Traffic Interception & Solving All 13 Challenges | Intermediate | [Explore](./Android_pentest/Android%20Pentesting%20Part%203%20Installing%20DIVA,%20Capturing%20Traffic%20and%20Solving%20All%2013%20Challenges/README.md) |
| 📱 **Mobile** | **Android Pentest Part 4** | System CA Injection, Frida Dynamic Hooks, SSL Pinning Bypass | Advanced | [Explore](./Android_pentest/Android%20Pentesting%20Part%204%20System%20Certificates,%20Rooted%20Interception%20and%20Bypassing%20SSL%20Pinning%20with%20Frida/README.md) |

---

# 🔒 GitHub Security & DevSecOps Masterclass

[👉 **Part 1: How to Use Git & GitHub Securely (CLI, Workflow & Commands)**](./GitHub_Security/How_to_Use_GitHub_Securely_Complete_Guide.md) • [👉 **Part 2: DevSecOps Hardening & Real-World Breaches**](./GitHub_Security/GitHub_Security_and_Hardening_Masterclass.md)

Modern organizations deploy code at unprecedented speeds, making source code repositories and CI/CD pipelines prime Tier-0 attack targets. This comprehensive curriculum covers both everyday secure usage and enterprise defense-in-depth hardening:

* **Real-World Case Studies Dissected:**
  - **Uber AWS Credential Leak (2016):** Attackers scraped hardcoded AWS IAM keys from private GitHub code commits, exfiltrating the PII of 57 million users and 600,000 drivers.
  - **Toyota 5-Year Exposed Access Key (2022):** A contractor uploaded server access keys to a public GitHub repository, remaining undetected for nearly 5 years and exposing 296,000 customers.
  - **Codecov Supply Chain Attack (2021):** Tampered bash uploaders in CI/CD pipelines silently harvested customer environment variables, GitHub tokens, and private keys.
  - **CircleCI Session Hijacking (2023):** Info-stealing malware on a developer laptop bypassed 2FA via session cookie theft, decrypting customer GitHub OAuth tokens.
* **The 5-Layer Defense Blueprint:**
  1. **IAM:** Mandatory FIDO2/WebAuthn MFA, deprecating Classic PATs in favor of Fine-Grained PATs with 30-90 day expiration.
  2. **Secret Prevention:** Local client-side **Gitleaks** pre-commit hooks, server-side **GitHub Push Protection**, and **OpenID Connect (OIDC)** passwordless cloud authentication.
  3. **Branch Protection Rulesets:** Mandatory 2-reviewer pull requests, `CODEOWNERS` signoff, and cryptographically signed commits (GPG/SSH).
  4. **CI/CD Hardening:** Workflow `permissions: read-all`, pinning actions to immutable commit SHAs, and eliminating script injection.
  5. **Supply Chain Defense:** Dependabot automated CVE patching, CodeQL SAST scanning, and Software Bill of Materials (SBOM) generation.

---

# 🔎 Open Source Intelligence (OSINT) & Threat Reconnaissance

[👉 **Explore OSINT Operational Framework**](./OSINT/Over%20all%20OSINT/README.md) • [📖 **Complete Investigation Guide**](./OSINT/Over%20all%20OSINT/OSINT_Complete_Framework_and_Investigation_Guide.md)

Open Source Intelligence is far more than simple search engine queries. This enterprise-grade operational playbook covers end-to-end reconnaissance tradecraft, pivot mechanics, toolchain automation, and blue team mitigation strategies:

* **Core Operational Capabilities:**
  - **Identity & SOCMINT:** Multi-platform username hunting with **Sherlock** and **Maigret**, email profile identification via **Holehe** and **Epieos**, and telecom routing with **PhoneInfoga**.
  - **Attack Surface & Infrastructure:** Passive subdomain discovery via **OWASP Amass**, **Subfinder**, and Certificate Transparency logs (`crt.sh`), paired with port and vulnerability auditing on **Shodan** and **Censys**.
  - **GEOINT & Media Forensics:** Camera hardware and GPS extraction using **ExifTool**, image manipulation verification via **FotoForensics** (Error Level Analysis), solar angle and shadow chronolocation using **SunCalc**, and video keyframe extraction via **InVID**.
  - **Dark Web, Breach & Cryptocurrency:** Monitoring ransomware leak showcases on **Ransomwatch**, querying breached credentials on **DeHashed** and **HIBP**, and tracing Bitcoin/Ethereum fund flows via **Mempool**, **Etherscan**, and **Arkham Intelligence**.
  - **Visual Link Analysis & CTI:** Multi-hop entity mapping using **Maltego** and **Neo4j**, sharing threat intelligence via **MISP** and **STIX 2.1**, and producing executive intelligence dossiers aligned with NIST SP 800-61.

---

# 🧰 Tool Masterclasses

Each tool course is structured as an end-to-end masterclass featuring packet diagrams, hardware breakdowns, animated command executions, and defensive telemetry detection:

### [1. Nmap — Complete Network Discovery, Packet Analysis & Security Auditing Guide](./tools/Nmap/README.md) • [Companion Guide](./tools/Nmap/Nmap_Network_Discovery_and_Vulnerability_Auditing_Guide.md)
* **Official Project Portal:** [nmap.org](https://nmap.org/) • **Open-Source GitHub:** [nmap/nmap](https://github.com/nmap/nmap)
* **Under The Hood:** Full TCP Connect (`-sT`) vs. SYN Half-Open Stealth (`-sS`) three-way handshake mechanics.
* **Scanning Heuristics:** Comprehensive examination of all 6 RFC-defined port states (`open`, `closed`, `filtered`, `unfiltered`, `open|filtered`, `closed|filtered`).
* **Advanced NSE & Evasion:** Writing custom Lua scripts, packet fragmentation (`-f`), MTU manipulation, decoy IP generation (`-D`), timing template tuning (`-T0` to `-T5`), and Zenmap GUI network topology visualization.

### [2. John the Ripper — Enterprise Password Cryptanalysis, Hash Auditing & Defensive Hardening Guide](./tools/John%20the%20ripper/README.md) • [Companion Guide](./tools/John%20the%20ripper/John_the_Ripper_Password_Cryptanalysis_and_Security_Guide.md)
* **Official Project Portal:** [openwall.com/john](https://www.openwall.com/john/) • **Open-Source GitHub:** [openwall/john](https://github.com/openwall/john)
* **Cracking Modes:** Single Crack heuristic mode, Wordlist mode with custom regex mutation rules, and Incremental brute-force mode.
* **The `*2john` Toolchain:** Deep dive into format conversion utilities (`ssh2john`, `zip2john`, `keepass2john`, `bitlocker2john`, `rar2john`).
* **Session Management:** Restoring interrupted multi-day cracking sessions, managing `.pot` caches, and CPU SIMD acceleration.

### [3. Hashcat — Advanced GPU Cryptanalysis, Rule Engineering & Credential Auditing Guide](./tools/Hashcat/README.md) • [Companion Guide](./tools/Hashcat/Hashcat_Advanced_GPU_Cracking_and_Cryptanalysis_Guide.md)
* **Official Project Portal:** [hashcat.net](https://hashcat.net/hashcat/) • **Open-Source GitHub:** [hashcat/hashcat](https://github.com/hashcat/hashcat)
* **GPU Compute Architecture:** Massively parallel cryptanalysis leveraging NVIDIA CUDA Tensor Cores and AMD ROCm OpenCL kernels.
* **Attack Modes Dissected:** Straight (`-a 0`), Combination (`-a 1`), Pure Mask Brute-Force (`-a 3`), Hybrid Wordlist+Mask (`-a 6`), and Hybrid Mask+Wordlist (`-a 7`).
* **Cryptographic Algorithms:** Auditing NTLM, Kerberos 5 TGS (Kerberoasting), WPA/WPA2 PMKID, and slow memory-hard hashes (bcrypt, scrypt, Argon2).

### [4. Aircrack-ng — Wireless Security Architecture, 802.11 Protocol Cryptanalysis & Defense Guide](./tools/Aircrack-ng/README.md) • [Companion Guide](./tools/Aircrack-ng/Aircrack-ng_Wireless_Security_and_Protocol_Auditing_Guide.md)
* **Official Project Portal:** [aircrack-ng.org](https://www.aircrack-ng.org/) • **Open-Source GitHub:** [aircrack-ng/aircrack-ng](https://github.com/aircrack-ng/aircrack-ng)
* **802.11 Layer 2 Mechanics:** Management, control, and data frames; RF beacon frames; and active monitor mode sniffing.
* **Handshake Auditing:** EAPOL 4-Way Handshake capture, targeted Layer 2 802.11 deauthentication attacks, and PMKID harvesting.
* **Next-Gen Standards:** WPA3 Simultaneous Authentication of Equals (SAE) Dragonfly handshake and 802.11w Protected Management Frames (PMF) defense.

### [5. Kerberos — Deep Explanation, Tools, Attack Research & Practical Lab Guide](./tools/Kerberos/README.md) • [Companion Guide](./tools/Kerberos/Kerberos_Deep_Explanation_Tools_Attack_Research_and_Lab_Guide.md)
* **Official Protocol & Docs:** [web.mit.edu/kerberos](https://web.mit.edu/kerberos/) • [Microsoft Kerberos Docs](https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview) • **Open-Source GitHub:** [GhostPack/Rubeus](https://github.com/GhostPack/Rubeus) & [fortra/impacket](https://github.com/fortra/impacket)
* **RFC 4120 Protocol Mechanics:** Low-level AS-REQ/REP, TGS-REQ/REP, and AP-REQ handshakes, PAC structures, Pre-Authentication (`PA-ENC-TIMESTAMP`), and mutual authentication.
* **Attack Tradecraft:** Service Principal Name (SPN) harvesting, Kerberoasting (`T1558.003`), AS-REP Roasting (`T1558.004`), Golden/Silver ticket forging, and tooling with Rubeus, Impacket `GetUserSPNs.py`, and Kerbrute.
* **Detection & Hardening:** High-fidelity Windows Event ID 4768/4769/4771 SIEM detection, Splunk SPL queries, Group Managed Service Accounts (gMSA), and AES-256 Kerberos encryption enforcement.

### [6. Metasploit Framework — Technical Tool Architecture & Systems Guide](./tools/Metasploit/README.md) • [Companion Guide](./tools/Metasploit/Metasploit_Framework_Technical_Architecture_and_Security_Tool_Guide.md)
* **Official Project Portal:** [metasploit.com](https://www.metasploit.com/) • **Official Docs:** [docs.metasploit.com](https://docs.metasploit.com/) • **Open-Source GitHub:** [rapid7/metasploit-framework](https://github.com/rapid7/metasploit-framework)
* **Framework Architecture:** Rex low-level protocol primitives, MSF Core engine, MSF Base console API, PostgreSQL workspace integration (`db_nmap`, hosts, services, creds), and 7 module subsystems.
* **Payload Engineering:** Staged vs. Stageless architecture, Meterpreter in-memory Reflective DLL injection & encrypted TLV protocol, `msfvenom` CLI generation, network pivoting, and SOCKS proxies.
* **Multi-Domain Technical Applications:** Tool mechanics across 12 domains (Network, Web, Windows, Linux, Active Directory, Wireless, Cloud, Containers, IoT, Mobile, Exploit Dev, and SOC/EDR operations).
* **SOC Telemetry & Defense:** Windows Sysmon Event IDs (1 process creation, 3 outbound socket, 7 DLL load, 10 LSASS injection), Splunk SPL correlation queries, and enterprise patch governance.





---

# 🎯 Hands-on Lab Walkthroughs (INE / AttackDefense)

Real-world SOC and threat hunting challenges documented with 100% verified flag captures, animated command GIFs, and Sigma detection rules:

| Challenge | Topic & Dataset | Evidence & Flags | Walkthrough |
| :--- | :--- | :---: | :---: |
| **Kibana: Windows Event Logs I**<br>*(CID 1182)* | Red Canary Atomic Red Team test execution emulating adversary LOLBAS actions. Ingested via Sysmon EID 1 into ELK. | 🟢 **5 of 5 Flags**<br>`At0micStrong`, `C:\some\file.txt`, `P@ssw0rd1`, `192.168.1.0/24`, `C:\Windows\Temp\bitsadmin_flag.ps1` | [Read Walkthrough](./INE%20lab/Kibana%20Windows%20Event%20Logs%20I/README.md) |
| **Kibana: Windows Event Logs II**<br>*(CID 1185)* | Active Directory reconnaissance via PowerView's `Invoke-UserHunter`. Ingested via Sysmon EID 3 into ELK. | 🟢 **3 of 3 Flags**<br>`10.59.4.11`, `7`, `10.59.4.12` | [Read Walkthrough](./INE%20lab/Kibana%20Windows%20Event%20Logs%20II/README.md) |
| **Kibana: Windows Event Logs III**<br>*(CID 1186)* | IIS web server compromise via webshell, in-memory UTF-16LE Base64 PowerShell execution, XOR decryption, and `appcmd.exe` credential dumping. | 🟢 **3 of 3 Flags**<br>`DefaultAppPool`, `8d969eef6ecad...`, `C:\Windows\System32\inetsrv\appcmd.exe` | [Read Walkthrough](./INE%20lab/Kibana%20Windows%20Event%20Logs%20III/README.md) |
| **Log Anomaly Detection Basics**<br>*(CID 141)* | Web access log forensics over 1M+ records (`logs.txt`). Multi-variate cardinality, temporal semantics, lexical prefix, and statistical bounds. | 🟢 **5 of 5 Anomalies**<br>`HEADER`, `33JAN2013`, `20XYZ2019`, `8119`, `crachy` | [Read Walkthrough](./INE%20lab/Log%20Anomaly%20Detection%20Basics/README.md) |
| **Compromised Credentials**<br>*(Incident Response)* | Windows host incident response. Triaging 3,651 failed logons (EID 4625), isolating attacker IP `13.214.192.125`, confirming Admin compromise (EID 4624), and attributing SMB service (Sysmon EID 3). | 🟢 **Breach Confirmed**<br>`Administrator`, `13.214.192.125`, `SMB / Port 445`, `3,651 fails` | [Read Walkthrough](./INE%20lab/Compromised%20Credentials/README.md) |
| **Malicious User Behaviour**<br>*(Insider Threat)* | Linux employee security audit across 5 users. Cracking weak password (`12345`), detecting trojan malware (`Unix.Ircbot`), and attributing rogue open port (`4444`) to `usr1`. | 🟢 **3 of 3 Tasks**<br>`usr1`, `12345`, `Unix.Ircbot`, `Port 4444 (nc)` | [Read Walkthrough](./INE%20lab/Malicious%20User%20Behaviour%20Analysis/README.md) |
| **Apache Error Log Analysis**<br>*(CID 140)* | Web server error log forensics (`error.log`). Path bruteforcing (229k requests), Basic Auth spraying (75 users), LFI traversal (15 attacks), and error taxonomy. | 🟢 **7 of 7 Questions**<br>`229,112`, `75 users`, `15 LFI`, `7 error types` | [Read Walkthrough](./INE%20lab/Apache%20Error%20Log%20Analysis%20Basics/README.md) |
| **Apache Access Log Analysis**<br>*(CID 103)* | Web server access forensics (`apache_access.log`). Traffic quantification (10k logs), top client IPs, User-Agent profiling, and Joomla admin credential stuffing. | 🟢 **7 of 7 Questions**<br>`10000`, `91.141.1.150`, `Top 5 UAs`, `Joomla spray` | [Read Walkthrough](./INE%20lab/Apache%20Log%20Analysis%20Basics/README.md) |
| **False Positive Validation**<br>*(SOC Incident)* | Wazuh SIEM v4.x & TheHive incident handling. Triaging SSH brute-force alert (T1110) on 7th Dec 2025, validating admin host `10.0.0.11`, assigning `Severity: LOW`, attaching observables, and escalating to SOC L2. | 🟢 **Validated & Escalated**<br>`10.0.0.11`, `Low`, `TLP:CLEAR`, `soc2@syntrix.com` | [Read Walkthrough](./INE%20lab/False%20Positive%20Validation%20Trusted%20Admin%20Brute-Force%20Detection/README.md) |
| **Account Creation & PrivEsc**<br>*(SOC Incident)* | Wazuh SIEM v4.x & TheHive incident handling. Triaging rogue user `eviluser` (T1136 @ 07:41), SSH login from `10.0.0.11` (T1021/T1078 @ 07:59), and sudoers modification attempt (T1548.003 @ 08:00). Classifying as True Positive (`Severity: HIGH`), registering 4 observables, and escalating to SOC L2. | 🟢 **Verified & Escalated**<br>`eviluser`, `10.0.0.11`, `/etc/sudoers`, `High / TLP:AMBER` | [Read Walkthrough](./INE%20lab/Account%20Creation%20&%20Privilege%20Escalation%20Attempt%20Detection/README.md) |
| **PCAP Analysis With Zeek**<br>*(Network Forensics)* | Bro/Zeek network monitoring and malware dissection. Extracting JSON logs via `jq`, isolating Cobalt Strike C2 (`ceyuvigi.com` / `23.108.57.213`), Bumblebee RAT (`139.177.146.137`), and tracing Emotet Word doc dropper and executable payload (`6169583.exe`). | 🟢 **15 of 15 Solved**<br>`Cobalt Strike`, `Bumblebee`, `Emotet`, `429,056 bytes` | [Read Walkthrough](./INE%20lab/PCAP%20Analysis%20With%20Zeek/README.md) |
| **Attack Emulation & Detection on ELK**<br>*(HELK Threat Hunting)* | Full red-to-blue emulation on HELK platform. Configuring Winlogbeat → Kafka → Elasticsearch pipeline, executing 3 Atomic Red Team simulations (`T1218.010` Regsvr32, `T1518.001` Sysmon Discovery, `T1053.005` Scheduled Task), and detecting all attacks in Kibana Discover. | 🟢 **3 of 3 Detected**<br>`Regsvr32`, `fltmc 385201`, `spawn task`, `HELK/hunting` | [Read Walkthrough](./INE%20lab/Effectively%20Using%20the%20ELK%20Stack/README.md) |
| **Detecting Abnormal Network Connections**<br>*(Wazuh SIEM Detection)* | Host-based anomaly detection against unauthorized outbound C2 and lateral movement using CDB list port whitelisting. Authoring rule `115001` (Level 10) on Sysmon EID 3, alerting on PTH (4444) and PowerShell reverse shells (1234). | 🟢 **Real-Time Alerts**<br>`Rule 115001`, `CDB Whitelist`, `Port 4444`, `Port 1234` | [Read Walkthrough](./INE%20lab/Detecting%20Abnormal%20Network%20Connections%20With%20Wazuh/README.md) |
| **SOC-1: Unusual PowerShell Execution**<br>*(Incident Response)* | Tier 1 SOC investigation of multi-stage obfuscated PowerShell payload spawned from Word (`WINWORD.EXE`). Deobfuscating 6 encoding layers, extracting Cobalt Strike download cradle, and escalating case `CAS-2025-11-PS01` in TheHive. | 🟢 **Escalated to L2**<br>`CAS-2025-11-PS01`, `198.51.100.25`, `TLP:AMBER` | [Read Walkthrough](./INE%20lab/SOC-1%20Analyzing%20Unusual%20PowerShell%20Execution/README.md) |
| **Detecting Mimikatz Threat with Wazuh**<br>*(Credential Theft)* | End-to-end simulation and detection of in-memory LSASS credential dumping using Mimikatz (`sekurlsa::logonpasswords`). Authoring high-severity Wazuh Rules `100000`, `100001`, and `100002` (Level 12) for Sysmon EID 1, 8, and 10. | 🟢 **Level 12 Alerts**<br>`Rules 100000-100002`, `Sysmon EID 1/8/10`, `lsass.exe` | [Read Walkthrough](./INE%20lab/Detecting%20Mimikatz%20Threat%20Using%20Sysmon%20and%20Wazuh/README.md) |
| **Detecting PsExec with Wazuh**<br>*(Lateral Movement)* | Forensic detection of PsExec lateral movement and privilege escalation. Authoring Wazuh Rules `160010` (EulaAccepted), `160011` (PSEXESVC install), `160012` (service delete), and `160013` (named pipes `\PSEXESVC-stdin/stdout/stderr`). | 🟢 **Rules Verified**<br>`Rules 160010-160013`, `T1112`, `T1543.003`, `T1570` | [Read Walkthrough](./INE%20lab/Detecting%20PsExec%20with%20Wazuh/README.md) |
| **Malware Fundamentals (LockBit 2.0)**<br>*(Static Malware Analysis)* | Comprehensive static triage and PE dissection of LockBit 2.0 ransomware (`0545f842...`). Inspecting DOS/Rich headers in HxD, extracting 14 categories of strings in BinText, verifying unpacked status in PE-Tree, and uncovering GPO abuse. | 🟢 **100% Identified**<br>`LockBit 2.0`, `Libsodium`, `GPO Abuse`, `0545f842...` | [Read Walkthrough](./INE%20lab/Malware%20Fundamentals/README.md) |
| **ELK: SSH Logs**<br>*(CID 1138)* | Multi-server OpenSSH daemon telemetry (`ssh-log*`). Dissecting password & public key brute-force attacks across 3 hosts, non-standard port 3603, Timelion spike analysis, and Patient Zero isolation. | 🟢 **10 of 10 Flags**<br>`3 attackers`, `192.148.107.6`, `Port 3603`, `administrator`, `ssh-server-3` | [Read Walkthrough](./INE%20lab/ELK%20SSH%20Logs/README.md) |
| **Kibana: Squid Log Analysis**<br>*(CID 1190)* | Open Squid proxy exploitation and pivoting (`squid-logs*`). Tracking Nmap `http-open-proxy`, internal subnet port scanning (11 ports), 3 live hosts, Nikto web scanning, FTP exfiltration (`billy`), and proxy credential cracking (`admin`). | 🟢 **10 of 10 Flags**<br>`192.161.225.4`, `11 ports`, `3 live hosts`, `billy`, `admin`, `28s` | [Read Walkthrough](./INE%20lab/Kibana%20Squid%20Log%20Analysis/README.md) |
| **MongoDB: Basics**<br>*(CID 230)* | NoSQL database cluster reconnaissance on MongoDB 4.x (`localhost:27017`). Enumerating databases, extracting CTF flags, querying user emails, filtering US Census zip records with `$gt`, `$and`, `$or`, regex, and aggregation pipelines. | 🟢 **12 of 12 Questions**<br>`7 dbs`, `fl4g_f0r_m0ng0_db`, `Heather email`, `5785 pop>15k`, `ADDY`, `8462.79` | [Read Walkthrough](./INE%20lab/MongoDB%20Basics/README.md) |
| **Threat Detection with Elasticsearch & Kibana**<br>*(Red-to-Blue Lab)* | End-to-end detection engineering on HELK (Kafka `10.0.21.29:9092`), Windows Server 2019, Sysmon, and Winlogbeat. Emulating Rejetto HFS 2.3 RCE, Meterpreter VBS persistence, and Mimikatz LSASS dumps, with full Kibana correlation. | 🟢 **8 of 8 Tasks**<br>`Kafka Ingestion`, `Rejetto HFS RCE`, `Meterpreter VBS`, `Mimikatz Dump`, `Sysmon Dashboard` | [Read Walkthrough](./INE%20lab/Threat%20Detection%20With%20Elasticsearch%20And%20Kibana/README.md) |
| **Threat Detection with Wazuh & Sysmon**<br>*(Red-to-Blue SIEM)* | Enterprise Wazuh SIEM v4.x (`10.0.26.67`) & Sysmon on Windows Server 2019 (`10.0.18.168`). Custom Mimikatz rules (100000-100002), Sysmon group rule 220000, Kali Metasploit PsExec PTH, process migration to `explorer.exe`, and backdoor account creation (`wazuh-hacker`). | 🟢 **7 of 7 Tasks**<br>`Wazuh Agent MSI`, `Sysmon Export XML`, `EventChannel ossec.conf`, `Rules 100000-100002/220000`, `PsExec PTH`, `explorer.exe Injection`, `wazuh-hacker` | [Read Walkthrough](./INE%20lab/Threat%20Detection%20with%20Wazuh%20Sysmon/README.md) |

---

# 👥 Security Team Operations

* [🔴 **Red Team Operations:**](./Security_Team/Red_Team/README.md) Adversary emulation, initial access vector generation, Command and Control (C2) architecture, process injection, Active Directory dominance, and defense evasion.
* [🔵 **Blue Team Operations:**](./Security_Team/Blue_Team/README.md) Security operations, continuous telemetry collection, EDR sensor deployment, baseline anomaly detection, threat hunting hypotheses, and proactive enterprise hardening.
* [🟣 **Purple Team Methodology:**](./Security_Team/Purple_Team/README.md) Bringing red and blue teams together into an active feedback loop using Atomic Red Team emulation, coverage mapping against the MITRE ATT&CK matrix, and automated rule validation.
* [⚖️ **Red vs. Blue Team Mindsets:**](./Security_Team/Red_Team_vs_Blue_Team/README.md) The operational and philosophical divergence between attackers ("thinking in graphs") and defenders ("thinking in lists"), and how to unite them.

---

# 🛡️ SOC Detection Engineering & Incident Response

* [**Modern SOC Architecture (EDR, SIEM, SOAR & YARA):**](./SOC/EDR_SIEM_SOAR_YARA/README.md) Building an interconnected SOC pipeline where CrowdStrike Falcon EDR catches endpoint anomalies, Splunk correlates enterprise logs, Cortex XSOAR executes automated containment playbooks, and YARA hunts for lingering file artifacts.
* [**NIST SP 800-61 Incident Response Playbook:**](./SOC/NIST%20800-61/README.md) Enterprise incident response lifecycle aligned with NIST CSF 2.0. Covers incident handling state machines, severity calculation matrices, forensic timeline reconstruction (4Ws), containment tactics, eradication, and lessons-learned reporting.

---

# 📱 Android Application Penetration Testing

* [**Part 1: Introduction, APK Analysis, JADX & MobSF:**](./Android_pentest/Introduction,%20APK%20Analysis,%20JADX%20&%20MobSF/README.md) Unpacking APK packages, Dalvik Executable (DEX) bytecode, Smali disassembly and patching, v1–v4 cryptographic signature schemes, decompiling with JADX-GUI, automated static analysis using Mobile Security Framework (MobSF), and hunting for vulnerable exported Android components.
* [**Part 2: Lab Setup, ADB Commands & Rooting:**](./Android_pentest/Android%20Studio,%20ADB,%20Root%20&%20Non-Root%20Lab%20Setup/README.md) Cross-platform Windows Host + Kali Linux VM network bridge, configuring Android Studio Virtual Devices (AVD) with WHPX acceleration, mastering Android Debug Bridge (`adb shell`, `pm`, `am`, `dumpsys`, `logcat`), Zygote and Magisk systemless root architecture, and dual-target testing strategy (Production Non-Root vs Elevated Root).
* [**Part 3: Installing DIVA, Capturing Traffic & Solving All 13 Challenges:**](./Android_pentest/Android%20Pentesting%20Part%203%20Installing%20DIVA,%20Capturing%20Traffic%20and%20Solving%20All%2013%20Challenges/README.md) Deploying DIVA (Damn Insecure and Vulnerable App) on modern AVDs, routing traffic through Burp Suite on Kali, injecting custom Burp CAs, and solving all 13 vulnerability challenges: insecure logging, hardcoded keys, insecure storage (Prefs, SQLite, Cache, SDCard), SQL injection, WebView path traversal, exported activity hijacking, intent parameter spoofing, content provider data leaks, native ELF reversing (`libdivajni.so`), and native buffer overflows.
* [**Part 4: System Certificates, Rooted Interception & Bypassing SSL Pinning with Frida:**](./Android_pentest/Android%20Pentesting%20Part%204%20System%20Certificates,%20Rooted%20Interception%20and%20Bypassing%20SSL%20Pinning%20with%20Frida/README.md) Navigating the Android 7.0+ (API 24+) to Android 14+ (API 34) trust boundary shift, writable-system AVDs with dm-verity disabled, Android 14 APEX Conscrypt tmpfs overlay injection, spotting TLS pinning failures, deploying `frida-server` matching device ABIs, automated bypasses using Objection (`android sslpinning disable`), custom multi-target Frida scripts (`universal_ssl_pinning_bypass.js`), and overcoming edge cases (Flutter BoringSSL native hooks, Cronet, and anti-Frida evasion).

---

# 🎯 MITRE ATT&CK Coverage Matrix

| ATT&CK Tactic | Technique ID | Technique Name | Covered in Module |
| **Reconnaissance** | **T1596** | Search Open Technical Databases (Shodan/Censys/crt.sh) | [OSINT Masterclass](./OSINT/Over%20all%20OSINT/README.md) |
| **Reconnaissance** | **T1589** | Gather Victim Identity Information (Sherlock/Holehe) | [OSINT Masterclass](./OSINT/Over%20all%20OSINT/README.md) |
| **Reconnaissance** | **T1590** | Gather Victim Network Information (DNS/Amass) | [OSINT Masterclass](./OSINT/Over%20all%20OSINT/README.md) |
| **Reconnaissance** | **T1591** | Gather Victim Org Information (SEC EDGAR/OpenCorp) | [OSINT Masterclass](./OSINT/Over%20all%20OSINT/README.md) |
| **Reconnaissance** | **T1593** | Search Open Websites/Domains (Google Dorks/Wayback) | [OSINT Masterclass](./OSINT/Over%20all%20OSINT/README.md) |
| **Reconnaissance** | **T1595** | Active Scanning | [Nmap Masterclass](./tools/Nmap/README.md) |
| **Initial Access** | **T1566.001** | Spearphishing Attachment (Emotet Word Doc) | [PCAP Analysis With Zeek](./INE%20lab/PCAP%20Analysis%20With%20Zeek/README.md) |
| **Execution** | **T1059.001** | PowerShell Scripting | [Kibana Event Logs III](./INE%20lab/Kibana%20Windows%20Event%20Logs%20III/README.md) |
| **Execution** | **T1059.005** | Visual Basic / Macro Execution | [PCAP Analysis With Zeek](./INE%20lab/PCAP%20Analysis%20With%20Zeek/README.md) |
| **Persistence** | **T1053.005** | Scheduled Task / Job | [Kibana Event Logs I](./INE%20lab/Kibana%20Windows%20Event%20Logs%20I/README.md) & [ELK Attack Emulation](./INE%20lab/Effectively%20Using%20the%20ELK%20Stack/README.md) |
| **Persistence** | **T1505.003** | Web Shell Execution | [Kibana Event Logs III](./INE%20lab/Kibana%20Windows%20Event%20Logs%20III/README.md) |
| **Persistence** | **T1136** | Create Account (`eviluser`) | [Account Creation & PrivEsc](./INE%20lab/Account%20Creation%20&%20Privilege%20Escalation%20Attempt%20Detection/README.md) |
| **Privilege Escalation** | **T1548.003** | Abuse Elevation via Sudo (`/etc/sudoers`) | [Account Creation & PrivEsc](./INE%20lab/Account%20Creation%20&%20Privilege%20Escalation%20Attempt%20Detection/README.md) |
| **Defense Evasion** | **T1070.004** | File Deletion (`sdelete`) | [Kibana Event Logs I](./INE%20lab/Kibana%20Windows%20Event%20Logs%20I/README.md) |
| **Defense Evasion** | **T1027** | Obfuscated Files or Information | [Kibana Event Logs III](./INE%20lab/Kibana%20Windows%20Event%20Logs%20III/README.md) |
| **Defense Evasion** | **T1218.010** | Signed Binary Proxy Execution: Regsvr32 | [ELK Attack Emulation](./INE%20lab/Effectively%20Using%20the%20ELK%20Stack/README.md) |
| **Credential Access** | **T1110** | Brute Force Password Guessing | [John the Ripper](./tools/John%20the%20ripper/README.md) & [Hashcat](./tools/Hashcat/README.md) & [Compromised Credentials](./INE%20lab/Compromised%20Credentials/README.md) |
| **Credential Access** | **T1110.003** | Password Spraying (SMB `Administrator`) | [Compromised Credentials](./INE%20lab/Compromised%20Credentials/README.md) |
| **Credential Access** | **T1558.003** | Steal or Forge Kerberos Tickets: Kerberoasting | [Kerberos Masterclass](./tools/Kerberos/README.md) & [Hashcat](./tools/Hashcat/README.md) |
| **Credential Access** | **T1558.004** | Steal or Forge Kerberos Tickets: AS-REP Roasting | [Kerberos Masterclass](./tools/Kerberos/README.md) |
| **Credential Access** | **T1552.001** | Credentials in Files / Git Trees | [GitHub Security Masterclass](./GitHub_Security/README.md) |
| **Credential Access** | **T1003** | OS Credential Dumping (`appcmd`) | [Kibana Event Logs III](./INE%20lab/Kibana%20Windows%20Event%20Logs%20III/README.md) |

| **Discovery** | **T1087** | Account Discovery (`UserHunter`) | [Kibana Event Logs II](./INE%20lab/Kibana%20Windows%20Event%20Logs%20II/README.md) |
| **Discovery** | **T1018** | Remote System Discovery (Ping / Net) | [Kibana Event Logs I](./INE%20lab/Kibana%20Windows%20Event%20Logs%20I/README.md) & [II](./INE%20lab/Kibana%20Windows%20Event%20Logs%20II/README.md) |
| **Discovery** | **T1518.001** | Security Software Discovery (Sysmon `fltmc`) | [ELK Attack Emulation](./INE%20lab/Effectively%20Using%20the%20ELK%20Stack/README.md) |
| **Lateral Movement** | **T1021.002** | SMB/Windows Admin Shares | [Kibana Event Logs I](./INE%20lab/Kibana%20Windows%20Event%20Logs%20I/README.md) |
| **Lateral Movement** | **T1021.004** | SSH Remote Service Login | [False Positive Validation](./INE%20lab/False%20Positive%20Validation%20Trusted%20Admin%20Brute-Force%20Detection/README.md) & [Account Creation & PrivEsc](./INE%20lab/Account%20Creation%20&%20Privilege%20Escalation%20Attempt%20Detection/README.md) |
| **Collection** | **T1083** | File & Directory Discovery (LFI/Traversal) | [Apache Error Log Analysis](./INE%20lab/Apache%20Error%20Log%20Analysis%20Basics/README.md) |
| **Command & Control** | **T1071.001** | Web Protocols C2 (Cobalt Strike / Bumblebee) | [PCAP Analysis With Zeek](./INE%20lab/PCAP%20Analysis%20With%20Zeek/README.md) |
| **Command & Control** | **T1105** | Ingress Tool Transfer (`bitsadmin`) | [Kibana Event Logs I](./INE%20lab/Kibana%20Windows%20Event%20Logs%20I/README.md) |
| **Supply Chain** | **T1195.001** | Compromise Dependencies (Actions/Packages) | [GitHub Security Masterclass](./GitHub_Security/README.md) |
| **Supply Chain** | **T1195.002** | Compromise Software Supply Chain (Pipeline) | [GitHub Security Masterclass](./GitHub_Security/README.md) |
| **Impact** | **T1204.002** | User Execution: Malicious File (Malware Install) | [Malicious User Behaviour](./INE%20lab/Malicious%20User%20Behaviour%20Analysis/README.md) |
| **Impact** | **T1571** | Non-Standard Port (Netcat Port 4444) | [Malicious User Behaviour](./INE%20lab/Malicious%20User%20Behaviour%20Analysis/README.md) |

---

# ⚖️ Ethical Conduct & Legal Disclaimer

All information, scripts, commands, and methodologies published in this repository are developed strictly for **educational purposes, defensive research, and authorized security assessments**.

Executing offensive actions against target systems without explicit, prior, written consent from the resource owner is illegal under the Computer Fraud and Abuse Act (CFAA), Section 43/66 of the Information Technology Act, and equivalent international cybersecurity legislations. The author assumes no liability for misuse of the techniques described herein.

---

<div align="center">

**Crafted with ❤️ by Siva | Continuously Updated with New Research, Tools, DevSecOps & Labs**

⭐ **Star this repository if you find it valuable for your cybersecurity journey!** ⭐

</div>
