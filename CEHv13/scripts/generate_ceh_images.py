"""Brand-new visual asset generator for the Cyber-Blog CEH v13 curriculum.

Design System: Obsidian Editorial (deep slate-navy #070B14 with phase accents)
- Master / Hero: Electric Indigo (#6366F1), Cyan-Teal (#22D3EE), Solar Gold (#F59E0B)
- Phase 1 (M01-M05): Arctic Teal (#06B6D4) / Sky (#38BDF8)
- Phase 2 (M06-M12): Crimson-Coral (#F43F5E) / Warm Amber (#FB923C)
- Phase 3 (M13-M18): Solar Amber (#F59E0B) / Electric Violet (#A855F7)
- Phase 4 (M19-M20): Emerald Mint (#10B981) / Periwinkle (#818CF8)

Generates (zero duplicate copies):
  images/hero/cehv13_hero_banner.jpg          (1600x900)
  images/hero/cehv13_modules_showcase.gif     (960x540, 22 frames)
  images/diagrams/cehv13_exam_blueprint.png   (2400x1350)
  images/diagrams/cehv13_master_roadmap.png   (3840x2500)
  images/diagrams/cehv13_curriculum_flow.png  (2400x1260)
  images/diagrams/cehv13_ai_matrix.png        (2400x1400)
  images/phases/phase_{1..4}_overview.png     (2400x1350)
  images/banners/module_{01..20}_banner.jpg   (1400x600)
  images/cards/module_{01..20}_card.png       (1400x880)
"""

from __future__ import annotations

import io
import math
import os
import sys
from typing import Iterable

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
IMAGES_DIR = os.path.join(BASE_DIR, "images")
BG_DIR = os.path.join(IMAGES_DIR, "backgrounds")
HERO_DIR = os.path.join(IMAGES_DIR, "hero")
DIAGRAMS_DIR = os.path.join(IMAGES_DIR, "diagrams")
PHASES_DIR = os.path.join(IMAGES_DIR, "phases")
BANNERS_DIR = os.path.join(IMAGES_DIR, "banners")
CARDS_DIR = os.path.join(IMAGES_DIR, "cards")

for _d in (BG_DIR, HERO_DIR, DIAGRAMS_DIR, PHASES_DIR, BANNERS_DIR, CARDS_DIR):
    os.makedirs(_d, exist_ok=True)

# ---------------------------------------------------------------------------
# Typography (pure Windows Segoe UI / Consolas - verified safe glyphs only)
# ---------------------------------------------------------------------------
FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"
FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_SEMI = r"C:\Windows\Fonts\seguisb.ttf"
FONT_MONO = r"C:\Windows\Fonts\consola.ttf"
FONT_MONO_BOLD = r"C:\Windows\Fonts\consolab.ttf"

if not os.path.exists(FONT_SEMI):
    FONT_SEMI = FONT_BOLD
if not os.path.exists(FONT_REG):
    FONT_REG = r"C:\Windows\Fonts\arial.ttf"
    FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"
    FONT_SEMI = FONT_BOLD
if not os.path.exists(FONT_MONO):
    FONT_MONO = FONT_REG
    FONT_MONO_BOLD = FONT_BOLD

_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def font(size: int, weight: str = "regular", mono: bool = False) -> ImageFont.FreeTypeFont:
    key = (f"{'m' if mono else 's'}:{weight}", size)
    if key in _FONT_CACHE:
        return _FONT_CACHE[key]
    if mono:
        path = FONT_MONO_BOLD if weight == "bold" else FONT_MONO
    else:
        path = FONT_BOLD if weight == "bold" else (FONT_SEMI if weight == "semi" else FONT_REG)
    f = ImageFont.truetype(path, size)
    _FONT_CACHE[key] = f
    return f


# ---------------------------------------------------------------------------
# Palette & Data Model
# ---------------------------------------------------------------------------
BG_OBSIDIAN = "#070B14"
CARD_DARK = "#0D1322"
CARD_ALT = "#111A2E"
BORDER_SUBTLE = "#1E293B"
TEXT_WHITE = "#F8FAFC"
TEXT_MUTED = "#94A3B8"
TEXT_DIM = "#64748B"

PHASES = {
    1: {
        "name": "PHASE 1",
        "title": "Foundations & Recon",
        "subtitle": "Legal Rules, OSINT, Scanning, Enumeration & Vulnerability Analysis",
        "range": "Modules 01 - 05",
        "accent": "#06B6D4",
        "accent2": "#38BDF8",
        "bg_tint": "#06101C",
        "bg_file": "phase_1_bg.jpg",
    },
    2: {
        "name": "PHASE 2",
        "title": "Network & Host Hacking",
        "subtitle": "System Access, Malware, Sniffing, Social Eng, DoS, Sessions & Evasion",
        "range": "Modules 06 - 12",
        "accent": "#F43F5E",
        "accent2": "#FB923C",
        "bg_tint": "#120A10",
        "bg_file": "phase_2_bg.jpg",
    },
    3: {
        "name": "PHASE 3",
        "title": "Web, Wireless & Modern Tech",
        "subtitle": "Web Servers, Apps, SQLi, Wi-Fi, Mobile Platforms & IoT/OT Systems",
        "range": "Modules 13 - 18",
        "accent": "#F59E0B",
        "accent2": "#A855F7",
        "bg_tint": "#100B1C",
        "bg_file": "phase_3_bg.jpg",
    },
    4: {
        "name": "PHASE 4",
        "title": "Cloud & Cryptography",
        "subtitle": "Cloud Infrastructure, Containers, Serverless, PKI & Encryption",
        "range": "Modules 19 - 20",
        "accent": "#10B981",
        "accent2": "#818CF8",
        "bg_tint": "#061312",
        "bg_file": "phase_4_bg.jpg",
    },
}

BLUEPRINT_DOMAINS = [
    ("D1: InfoSec & Ethical Hacking Overview", 6, 7, "M01", "#38BDF8"),
    ("D2: Reconnaissance Techniques", 17, 21, "M02 - M04", "#06B6D4"),
    ("D3: System Hacking Phases & Attacks", 15, 19, "M05 - M07", "#F43F5E"),
    ("D4: Network & Perimeter Hacking", 24, 30, "M08 - M12", "#FB923C"),
    ("D5: Web Application Hacking", 14, 18, "M13 - M15", "#F59E0B"),
    ("D6: Wireless Network Hacking", 5, 6, "M16", "#A855F7"),
    ("D7: Mobile, IoT & OT Hacking", 10, 12, "M17 - M18", "#EC4899"),
    ("D8: Cloud Computing", 5, 6, "M19", "#10B981"),
    ("D9: Cryptography", 5, 6, "M20", "#818CF8"),
]

PRACTICAL_DOMAINS = [
    ("Network & Perimeter", 25, 5, "#FB923C"),
    ("Reconnaissance", 15, 3, "#06B6D4"),
    ("System Hacking", 15, 3, "#F43F5E"),
    ("Web App Hacking", 15, 3, "#F59E0B"),
    ("Mobile, IoT & OT", 10, 2, "#EC4899"),
    ("InfoSec Overview", 5, 1, "#38BDF8"),
    ("Wireless Networks", 5, 1, "#A855F7"),
    ("Cloud Computing", 5, 1, "#10B981"),
    ("Cryptography", 5, 1, "#818CF8"),
]

MODULES = [
    {
        "num": 1, "phase": 1, "domain": "Domain 1 (6% | ~7 Qs)",
        "title": "Introduction to Ethical Hacking",
        "short": "Intro to Ethical Hacking",
        "simple": "Think of a licensed locksmith hired with written permission to test bank vaults before criminals try.",
        "topics": ["CIA Triad, AAA & Non-Repudiation", "Kill Chains & Diamond Model", "Risk Formula, CVE & CVSS", "CTI Lifecycle & AI-Powered Testing"],
        "tools": ["MITRE ATT&CK", "CVSS v3/v4", "MISP / STIX", "ShellGPT / AI", "PentestGPT", "NIST CSF 2.0"],
        "defense": "Written scope (RoE), Defense-in-Depth layers, continuous monitoring, and compliance governance.",
        "exam_tip": "Memorize Threat vs Vulnerability vs Risk, plus White/Black/Gray/Red/Blue/Purple team roles.",
    },
    {
        "num": 2, "phase": 1, "domain": "Domain 2 (17% | ~21 Qs)",
        "title": "Footprinting and Reconnaissance",
        "short": "Footprinting & Recon",
        "simple": "Reading a building's public blueprints, job ads, and maps before ever walking near the front door.",
        "topics": ["Passive vs Active OSINT", "WHOIS, DNS & Subdomain Mapping", "Google Dorking & Metadata", "Email Headers & Website Mirroring"],
        "tools": ["theHarvester", "Shodan", "Amass", "Maltego", "WHOIS / dig", "Recon-ng"],
        "defense": "Minimize public metadata, enforce split-horizon DNS, enable WHOIS privacy, and run OSINT audits.",
        "exam_tip": "Know DNS record types (A, AAAA, MX, NS, TXT, PTR, SOA, SRV) and exact Google Dork operators.",
    },
    {
        "num": 3, "phase": 1, "domain": "Domain 2 (17% | ~21 Qs)",
        "title": "Scanning Networks",
        "short": "Scanning Networks",
        "simple": "Knocking politely or stealthily on digital doors to see which rooms are open and what software answers.",
        "topics": ["ICMP/ARP Host Discovery", "TCP 3-Way Handshake & Flags", "SYN, Connect, FIN, XMAS & Idle", "OS Fingerprinting & Banner Grabbing"],
        "tools": ["Nmap", "Hping3", "Masscan", "Angry IP", "Wireshark", "Netcat"],
        "defense": "Egress/ingress filtering, disable unused ports, deploy IDS/IPS rate limits, and tune TCP stacks.",
        "exam_tip": "Master TCP flag responses for every scan type against open vs closed ports (RFC 793).",
    },
    {
        "num": 4, "phase": 1, "domain": "Domain 2 (17% | ~21 Qs)",
        "title": "Enumeration",
        "short": "Enumeration",
        "simple": "Opening a direct phone line to an active service to ask for usernames, shared folders, and internal maps.",
        "topics": ["NetBIOS (137-139) & SMB (445)", "SNMP (161/162) & MIB Trees", "LDAP (389/636) & Active Directory", "NTP, NFS, SMTP (VRFY) & DNS AXFR"],
        "tools": ["enum4linux", "smbclient", "snmpwalk", "ldapsearch", "rpcclient", "nbtscan"],
        "defense": "Restrict null sessions, upgrade to SNMPv3 authPriv, block AXFR zone transfers, and disable VRFY.",
        "exam_tip": "Memorize port numbers (135, 139, 161, 389, 445, 2049, 25, 53) and their matching enum protocols.",
    },
    {
        "num": 5, "phase": 1, "domain": "Domain 3 (15% | ~19 Qs)",
        "title": "Vulnerability Analysis",
        "short": "Vulnerability Analysis",
        "simple": "Running a safety inspector's checklist against every open door and comparing findings to a known defect catalog.",
        "topics": ["Assessment Lifecycle & Scopes", "Active vs Passive & Cred Scans", "CVE, CWE, NVD & CVSS Scoring", "False Positives vs False Negatives"],
        "tools": ["Nessus", "OpenVAS", "Qualys", "Nikto", "Lynis", "Trivy"],
        "defense": "Risk-based patching SLA, authenticated baseline scans, SBOM tracking, and compensating controls.",
        "exam_tip": "Understand CVSS Base/Temporal/Environmental metrics and why credentialed scans cut false negatives.",
    },
    {
        "num": 6, "phase": 2, "domain": "Domain 3 (15% | ~19 Qs)",
        "title": "System Hacking",
        "short": "System Hacking",
        "simple": "Turning a weak lock or misconfiguration into full admin control, staying hidden, and covering tracks.",
        "topics": ["Password Cracking & Kerberoasting", "Buffer Overflows & Exploitation", "Windows/Linux PrivEsc & Pivoting", "Steganography & Log Clearing"],
        "tools": ["Metasploit", "Hashcat", "John", "Mimikatz", "Hydra", "LinPEAS"],
        "defense": "MFA, Argon2id hashing, least privilege, Credential Guard, LAPS, WORM logging, and EDR telemetry.",
        "exam_tip": "Order of CEH phases: Gaining Access -> Escalating Privs -> Maintaining Access -> Clearing Logs.",
    },
    {
        "num": 7, "phase": 2, "domain": "Domain 3 (15% | ~19 Qs)",
        "title": "Malware Threats",
        "short": "Malware Threats",
        "simple": "Hostile software disguised as gifts, self-spreading worms, file-locking ransomware, and stealth rootkits.",
        "topics": ["Trojans, Viruses, Worms & RATs", "Ransomware, Fileless & Rootkits", "Crypters, Packers & Obfuscation", "Static vs Dynamic Analysis"],
        "tools": ["Ghidra", "PEstudio", "ProcMon", "Cuckoo", "YARA", "VirusTotal"],
        "defense": "Application allowlisting, behavior-based EDR, offline immutable backups, and network isolation.",
        "exam_tip": "Virus needs host + user trigger; Worm self-propagates; Trojan disguises; Rootkit hides presence.",
    },
    {
        "num": 8, "phase": 2, "domain": "Domain 4 (24% | ~30 Qs)",
        "title": "Sniffing",
        "short": "Sniffing",
        "simple": "Sitting quietly on a shared hallway wire—or tricking traffic to detour past you—to overhear unencrypted data.",
        "topics": ["Passive vs Active Sniffing", "MAC Flooding & CAM Overflow", "ARP Poisoning & MitM Detours", "DHCP Starvation & DNS Spoofing"],
        "tools": ["Wireshark", "tcpdump", "Ettercap", "Bettercap", "tshark", "Zeek"],
        "defense": "TLS 1.3/SSH everywhere, Port Security, Dynamic ARP Inspection (DAI), and DHCP Snooping.",
        "exam_tip": "Know switch port defenses: DHCP Snooping builds the binding table required by DAI!",
    },
    {
        "num": 9, "phase": 2, "domain": "Domain 4 (24% | ~30 Qs)",
        "title": "Social Engineering",
        "short": "Social Engineering",
        "simple": "Hacking human trust with urgency, authority, or fake identities instead of attacking software directly.",
        "topics": ["Phishing, Spear, Whaling, Vishing", "Pretexting, Baiting & Quid Pro Quo", "Tailgating, Piggybacking & Dumps", "Deepfakes & AI-Crafted Lures"],
        "tools": ["GoPhish", "SET", "OSINT Feeds", "SPF/DKIM/DMARC", "Call Verify", "Security Keys"],
        "defense": "FIDO2 phishing-resistant MFA, callback verification, DMARC reject policy, and zero-blame drills.",
        "exam_tip": "Tailgating = unauthorized follow without consent; Piggybacking = authorized employee lets them in.",
    },
    {
        "num": 10, "phase": 2, "domain": "Domain 4 (24% | ~30 Qs)",
        "title": "Denial-of-Service",
        "short": "Denial-of-Service",
        "simple": "Flooding a shop's phone line or doorway with fake customers so real buyers cannot get inside.",
        "topics": ["Volumetric, Protocol & App-Layer", "SYN Flood, Smurf & Fraggle", "DNS/NTP/Memcached Amplification", "Slowloris, Botnets & DRDoS"],
        "tools": ["CDN / Scrub", "Anycast DNS", "WAF Rate Limit", "Flow Telemetry", "SYN Cookies", "BGP Blackhole"],
        "defense": "Anycast DDoS scrubbing, SYN cookies, egress BCP 38 anti-spoofing, and L7 challenge-response.",
        "exam_tip": "Match attack to OSI layer: Smurf/UDP flood (Volumetric), SYN (L4), Slowloris/HTTP GET (L7).",
    },
    {
        "num": 11, "phase": 2, "domain": "Domain 4 (24% | ~30 Qs)",
        "title": "Session Hijacking",
        "short": "Session Hijacking",
        "simple": "Swiping someone's stamped concert wristband right after they passed the ticket check at the gate.",
        "topics": ["Session Token Theft & Fixation", "Predictable Tokens & Replay", "TCP Sequence Spoofing & RST", "MitB, XSS Cookie Theft & CRIME"],
        "tools": ["Burp Suite", "OWASP ZAP", "Cookie Flags", "TLS 1.3", "CSP Headers", "Wireshark"],
        "defense": "HttpOnly + Secure + SameSite cookies, rotate session ID on login, bind sessions, and enforce HSTS.",
        "exam_tip": "Hijacking steals an existing active session; Spoofing impersonates identity from the start.",
    },
    {
        "num": 12, "phase": 2, "domain": "Domain 4 (24% | ~30 Qs)",
        "title": "Evading IDS, Firewalls & Honeypots",
        "short": "Evading IDS & Firewalls",
        "simple": "Breaking a message into tiny pieces, wearing disguises, or spotting traps so alarm bells stay silent.",
        "topics": ["Packet Fragmentation & MTU", "Decoys, Timing & Source Port", "Protocol Tunneling & Encryption", "Firewall Types & Honeypot Signs"],
        "tools": ["Snort / Suricata", "pfSense / NGFW", "Zeek", "TLS Inspect", "Honeyd", "Canarytokens"],
        "defense": "Stateful packet reassembly, behavioral NDR, deep TLS inspection, egress allowlisting, and honeytokens.",
        "exam_tip": "IDS detects & alerts (passive tap); IPS sits inline & blocks; Honeypot decoys attackers to study TTPs.",
    },
    {
        "num": 13, "phase": 3, "domain": "Domain 5 (14% | ~18 Qs)",
        "title": "Hacking Web Servers",
        "short": "Hacking Web Servers",
        "simple": "Targeting the building hosting the website—old server software, open admin doors, or sloppy permissions.",
        "topics": ["Apache, Nginx & IIS Architecture", "Directory Traversal & WebDAV", "Default Files & Misconfigs", "HTTP Request Smuggling & Patches"],
        "tools": ["Nikto", "Gobuster", "Nmap NSE", "Burp Suite", "OpenSSL", "CIS Benchmarks"],
        "defense": "Disable directory listing & WebDAV, strip server banners, harden TLS, and isolate app workers.",
        "exam_tip": "Know web server vs web app flaw: outdated IIS/Apache config = Server; XSS/IDOR logic bug = App.",
    },
    {
        "num": 14, "phase": 3, "domain": "Domain 5 (14% | ~18 Qs)",
        "title": "Hacking Web Applications",
        "short": "Hacking Web Apps",
        "simple": "Exploiting logic bugs inside the site itself so browsers steal cookies, forge actions, or leak other users' data.",
        "topics": ["OWASP Top 10 Core Risks", "Stored, Reflected & DOM XSS", "CSRF & SSRF (Cloud Metadata)", "IDOR, LFI/RFI & Auth Bypass"],
        "tools": ["Burp Intruder", "OWASP ZAP", "Feroxbuster", "Nuclei", "Postman", "Semgrep"],
        "defense": "Context-aware output encoding, anti-CSRF tokens, IMDSv2, strict RBAC, CSP, and WAF rules.",
        "exam_tip": "Know the 4 Burp Intruder modes: Sniper, Battering Ram, Pitchfork, and Cluster Bomb.",
    },
    {
        "num": 15, "phase": 3, "domain": "Domain 5 (14% | ~18 Qs)",
        "title": "SQL Injection",
        "short": "SQL Injection",
        "simple": "Tricking a database form into treating user typing like an administrator command instead of plain text.",
        "topics": ["In-Band: Error & UNION Concepts", "Blind: Boolean & Time-Based", "Out-of-Band & Second-Order SQLi", "DB Hardening & Query Auditing"],
        "tools": ["ORM Frameworks", "Prepared Stmts", "SQLMap (Auth)", "SAST / DAST", "DB Firewall", "Least Priv DB"],
        "defense": "Parameterized queries (bound params) everywhere, input allowlisting, least-privilege DB accounts, WAF.",
        "exam_tip": "Input validation helps, but PARAMETERIZED QUERIES are always the primary exam fix for SQLi!",
    },
    {
        "num": 16, "phase": 3, "domain": "Domain 6 (5% | ~6 Qs)",
        "title": "Hacking Wireless Networks",
        "short": "Hacking Wireless",
        "simple": "Breaking invisible radio links—eavesdropping weak locks, spoofing fake hotspots, or cracking weak passphrases.",
        "topics": ["802.11 Standards & Frame Types", "WEP, WPA2 4-Way & WPA3 SAE", "Evil Twin, Rogue AP & Deauth", "Bluetooth & RF Jamming Basics"],
        "tools": ["Aircrack-ng", "Wireshark", "Kismet", "Wifite", "802.1X RADIUS", "WIDS / WIPS"],
        "defense": "WPA3-Enterprise (802.1X/EAP-TLS), mandatory 802.11w PMF, rogue AP sweeps, and guest VLAN isolation.",
        "exam_tip": "WEP fails from 24-bit IV reuse; WPA3 SAE uses Dragonfly to stop offline dictionary cracking.",
    },
    {
        "num": 17, "phase": 3, "domain": "Domain 7 (10% | ~12 Qs)",
        "title": "Hacking Mobile Platforms",
        "short": "Hacking Mobile",
        "simple": "Inspecting phones and apps for leaked secrets, weak TLS pinning, risky permissions, and tampered binaries.",
        "topics": ["OWASP Mobile Top 10 Risks", "Android APK, DEX & Sandboxing", "iOS Keychain, Jailbreak & Plists", "MDM, Rooting & MITM Controls"],
        "tools": ["MobSF", "JADX-GUI", "ADB", "Frida", "Burp Suite", "AppAttest"],
        "defense": "Android Keystore / iOS Secure Enclave, certificate pinning, Play Integrity, and MDM compliance.",
        "exam_tip": "Understand Android vs iOS app isolation, rooting vs jailbreaking, and MDM remote wipe / containerization.",
    },
    {
        "num": 18, "phase": 3, "domain": "Domain 7 (10% | ~12 Qs)",
        "title": "IoT and OT Hacking",
        "short": "IoT & OT Hacking",
        "simple": "Securing smart gadgets and factory machines where a cyber bug can move physical motors, valves, or power grids.",
        "topics": ["IoT Protocols: MQTT, CoAP, Zigbee", "Hardware: UART, JTAG, SPI & Flash", "OT/ICS: SCADA, PLC, HMI & Purdue", "Modbus, DNP3 & Safety Impacts"],
        "tools": ["Binwalk", "SDR / GQRX", "Shodan ICS", "Wireshark", "Zeek ICS", "Data Diodes"],
        "defense": "Purdue Model segmentation, unidirectional data diodes, signed firmware, and no default credentials.",
        "exam_tip": "IT prioritizes Confidentiality first (CIA); OT/ICS prioritizes Availability & Safety first (AIC).",
    },
    {
        "num": 19, "phase": 4, "domain": "Domain 8 (5% | ~6 Qs)",
        "title": "Cloud Computing",
        "short": "Cloud Computing",
        "simple": "Protecting rented computers, storage buckets, and containers where one wrong permission exposes the whole company.",
        "topics": ["IaaS, PaaS, SaaS & Shared Resp", "IAM Misconfigs & Public Buckets", "Docker & Kubernetes Security", "Serverless, APIs & Multi-Cloud"],
        "tools": ["ScoutSuite", "Prowler", "Pacu (Lab)", "Trivy", "OPA / Kyverno", "CSPM / CNAPP"],
        "defense": "Zero-trust IAM least privilege, IMDSv2, encryption + KMS, CSPM guardrails, and signed containers.",
        "exam_tip": "Shared Responsibility: provider secures OF the cloud; customer always owns IAM, data & OS (in IaaS).",
    },
    {
        "num": 20, "phase": 4, "domain": "Domain 9 (5% | ~6 Qs)",
        "title": "Cryptography",
        "short": "Cryptography",
        "simple": "Turning readable secrets into scrambled math, proving who sent them, and verifying nobody changed a single bit.",
        "topics": ["Symmetric: AES, ChaCha20 & Modes", "Asymmetric: RSA, ECC & Diffie-Hellman", "Hashing: SHA-256, SHA-3 & Argon2", "PKI, X.509 Certs, TLS & PQC"],
        "tools": ["OpenSSL", "GPG / PGP", "Certbot", "Hashcat", "HSM / KMS", "Let's Encrypt"],
        "defense": "AES-256-GCM, TLS 1.3, Ed25519/ECDSA, salted Argon2id, HSTS, cert rotation, and PQC planning.",
        "exam_tip": "Encrypt with receiver's PUBLIC key (confidentiality); Sign with sender's PRIVATE key (integrity/auth).",
    },
]


# ---------------------------------------------------------------------------
# Drawing Primitives
# ---------------------------------------------------------------------------
def hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def hex_rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    r, g, b = hex_rgb(h)
    return (r, g, b, a)


def blend_hex(fg_hex: str, bg_hex: str, fg_alpha: float) -> tuple[int, int, int, int]:
    """Opaque RGB(A) color obtained by compositing fg over bg (prevents transparent PNG holes)."""
    fr, fg, fb = hex_rgb(fg_hex)
    br, bg, bb = hex_rgb(bg_hex)
    r = int(round(fr * fg_alpha + br * (1.0 - fg_alpha)))
    g = int(round(fg * fg_alpha + bg * (1.0 - fg_alpha)))
    b = int(round(fb * fg_alpha + bb * (1.0 - fg_alpha)))
    return (r, g, b, 255)


def wrap_text(text: str, fnt: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur: list[str] = []
    for w in words:
        trial = " ".join(cur + [w])
        bb = fnt.getbbox(trial)
        if (bb[2] - bb[0]) <= max_w or not cur:
            cur.append(w)
        else:
            lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines


def text_size(text: str, fnt: ImageFont.FreeTypeFont) -> tuple[int, int]:
    bb = fnt.getbbox(text)
    return bb[2] - bb[0], bb[3] - bb[1]


def draw_pill(
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    label: str,
    bg: str | tuple[int, int, int, int],
    fg: str = "#FFFFFF",
    outline: str | tuple[int, int, int, int] | None = None,
    size: int = 16,
    pad_x: int = 14,
    pad_y: int = 7,
    radius: int = 8,
    weight: str = "bold",
    mono: bool = False,
) -> tuple[int, int]:
    f = font(size, weight=weight, mono=mono)
    bb = f.getbbox(label)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    bw, bh = tw + pad_x * 2, th + pad_y * 2
    bg_v = hex_rgba(bg) if isinstance(bg, str) else bg
    fg_v = hex_rgba(fg) if isinstance(fg, str) else fg
    ol_v = (hex_rgba(outline) if isinstance(outline, str) else outline) if outline else None
    draw.rounded_rectangle([x, y, x + bw, y + bh], radius=radius, fill=bg_v, outline=ol_v, width=2 if ol_v else 0)
    draw.text((x + pad_x - bb[0], y + pad_y - bb[1]), label, font=f, fill=fg_v)
    return x + bw, y + bh


def load_bg(filename: str, w: int, h: int, tint_hex: str, overlay_alpha: int = 195, brightness: float = 0.65) -> Image.Image:
    path = os.path.join(BG_DIR, filename)
    if os.path.exists(path):
        im = Image.open(path).convert("RGB")
        # Cover resize (preserve aspect ratio)
        sw, sh = im.size
        scale = max(w / sw, h / sh)
        nw, nh = int(sw * scale), int(sh * scale)
        im = im.resize((nw, nh), Image.Resampling.LANCZOS)
        left = (nw - w) // 2
        top = (nh - h) // 2
        im = im.crop((left, top, left + w, top + h))
        im = ImageEnhance.Brightness(im).enhance(brightness)
        im = ImageEnhance.Contrast(im).enhance(1.08)
        base = im.convert("RGBA")
    else:
        base = Image.new("RGBA", (w, h), hex_rgba(tint_hex))
    # Subtle dark tint overlay so text is razor-sharp
    ov = Image.new("RGBA", (w, h), hex_rgba(tint_hex, overlay_alpha))
    return Image.alpha_composite(base, ov)


def draw_grid_bg(w: int, h: int, base_hex: str = BG_OBSIDIAN, step: int = 60, line_alpha: int = 18) -> Image.Image:
    img = Image.new("RGBA", (w, h), hex_rgba(base_hex))
    grid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, w, step):
        gd.line([(x, 0), (x, h)], fill=(148, 163, 184, line_alpha), width=1)
    for y in range(0, h, step):
        gd.line([(0, y), (w, y)], fill=(148, 163, 184, line_alpha), width=1)
    return Image.alpha_composite(img, grid)


def draw_glow_orb(img: Image.Image, cx: int, cy: int, radius: int, color_hex: str, alpha: int = 60) -> None:
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=hex_rgba(color_hex, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(radius // 2))
    img.alpha_composite(layer)


def draw_shield_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int, fill_hex: str, inner_hex: str = "#070B14") -> None:
    pts = [
        (cx, cy - r),
        (cx + int(r * 0.82), cy - int(r * 0.58)),
        (cx + int(r * 0.68), cy + int(r * 0.25)),
        (cx, cy + r),
        (cx - int(r * 0.68), cy + int(r * 0.25)),
        (cx - int(r * 0.82), cy - int(r * 0.58)),
    ]
    draw.polygon(pts, fill=hex_rgba(fill_hex))
    in_r = int(r * 0.72)
    ipts = [
        (cx, cy - in_r),
        (cx + int(in_r * 0.82), cy - int(in_r * 0.58)),
        (cx + int(in_r * 0.68), cy + int(in_r * 0.25)),
        (cx, cy + in_r),
        (cx - int(in_r * 0.68), cy + int(in_r * 0.25)),
        (cx - int(in_r * 0.82), cy - int(in_r * 0.58)),
    ]
    draw.polygon(ipts, fill=hex_rgba(inner_hex))
    # Checkmark inside shield
    ck = [
        (cx - int(r * 0.30), cy + int(r * 0.02)),
        (cx - int(r * 0.06), cy + int(r * 0.28)),
        (cx + int(r * 0.34), cy - int(r * 0.22)),
    ]
    draw.line(ck, fill=hex_rgba(fill_hex), width=max(3, r // 7), joint="curve")


def draw_bullet_diamond(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color: str) -> None:
    pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    draw.polygon(pts, fill=hex_rgba(color))


def draw_right_arrow(draw: ImageDraw.ImageDraw, x1: int, y: int, x2: int, color: str, width: int = 3, head: int = 9) -> None:
    draw.line([(x1, y), (x2 - head // 2, y)], fill=hex_rgba(color), width=width)
    draw.polygon([(x2, y), (x2 - head, y - head + 2), (x2 - head, y + head - 2)], fill=hex_rgba(color))


# ---------------------------------------------------------------------------
# 1. Master Hero Banner (1600x900)
# ---------------------------------------------------------------------------
def build_hero_banner() -> None:
    W, H = 1600, 900
    base = load_bg("hero_bg.jpg", W, H, "#070B14", overlay_alpha=115, brightness=0.88)
    # Left gradient scrim for spotless typography legibility
    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for x in range(W):
        if x < 680:
            a = 225
        elif x < 1260:
            t = (x - 680) / 580
            a = int(225 * (1 - t) + 45 * t)
        else:
            a = 45
        sd.line([(x, 0), (x, H)], fill=(7, 11, 20, a))
    # Subtle bottom bar gradient
    for y in range(H - 120, H):
        a = int(190 * (y - (H - 120)) / 120)
        sd.line([(0, y), (W, y)], fill=(7, 11, 20, a))
    base = Image.alpha_composite(base, scrim)
    d = ImageDraw.Draw(base, "RGBA")

    # Accent top line
    d.rectangle([0, 0, W, 6], fill=hex_rgba("#6366F1"))
    d.rectangle([0, 0, W // 3, 6], fill=hex_rgba("#22D3EE"))
    d.rectangle([W * 2 // 3, 0, W, 6], fill=hex_rgba("#F59E0B"))

    # Brand mark + kicker
    draw_shield_icon(d, 102, 138, 28, "#22D3EE", "#070B14")
    d.text((146, 117), "CYBER-BLOG  /  COMPLETE STUDY ARCHIVE", font=font(20, "bold"), fill=hex_rgba("#38BDF8"))

    # Top badges
    bx, _ = draw_pill(d, 76, 198, "EC-COUNCIL 312-50", hex_rgba("#6366F1", 230), "#FFFFFF", size=16, pad_x=16, pad_y=8)
    bx, _ = draw_pill(d, bx + 14, 198, "BLUEPRINT v5.0", hex_rgba("#0F172A", 220), "#22D3EE", outline="#22D3EE", size=16, pad_x=16, pad_y=8)
    draw_pill(d, bx + 14, 198, "AI-POWERED", hex_rgba("#F59E0B", 230), "#070B14", size=16, pad_x=16, pad_y=8)

    # Main Title
    d.text((74, 268), "Certified Ethical", font=font(78, "bold"), fill=hex_rgba(TEXT_WHITE))
    d.text((74, 356), "Hacker", font=font(78, "bold"), fill=hex_rgba(TEXT_WHITE))
    tw_h, _ = text_size("Hacker ", font(78, "bold"))
    d.text((74 + tw_h, 356), "v13", font=font(78, "bold"), fill=hex_rgba("#22D3EE"))

    # Subtitle
    sub = "20 Complete Modules  •  Plain-English Explanations  •  Exam Pattern & Practice Questions  •  Official PDF Decks & Lab Architectures"
    for idx, line in enumerate(wrap_text(sub, font(25, "regular"), 820)):
        d.text((76, 476 + idx * 38), line, font=font(25, "regular"), fill=hex_rgba("#CBD5E1"))

    # 4 Clean Stat Tiles
    stats = [
        ("20", "MODULES", "#22D3EE"),
        ("9", "EXAM DOMAINS", "#6366F1"),
        ("125", "312-50 MCQs", "#F43F5E"),
        ("60+", "PRACTICE Qs", "#10B981"),
    ]
    sx = 76
    for val, lbl, col in stats:
        d.rounded_rectangle([sx, 616, sx + 178, 728], radius=14, fill=hex_rgba("#0D1322", 225), outline=hex_rgba(col, 175), width=2)
        d.text((sx + 22, 632), val, font=font(42, "bold"), fill=hex_rgba(col))
        d.text((sx + 22, 688), lbl, font=font(14, "bold"), fill=hex_rgba("#94A3B8"))
        sx += 196

    # Footer bar
    d.line([(76, 800), (W - 76, 800)], fill=hex_rgba("#334155", 160), width=1)
    d.text((76, 822), "4 Operational Phases:   Recon  ->  Network & Host Hacking  ->  Web, Wireless & IoT/OT  ->  Cloud & Cryptography", font=font(19, "semi"), fill=hex_rgba("#E2E8F0"))
    d.text((W - 355, 824), "github.com/sivaoffl04/Cyber-Blog", font=font(17, "regular", mono=True), fill=hex_rgba("#38BDF8"))

    out = os.path.join(HERO_DIR, "cehv13_hero_banner.jpg")
    base.convert("RGB").save(out, "JPEG", quality=93)
    print(f"[OK] {out}")


# ---------------------------------------------------------------------------
# 2. Exam Blueprint & Pattern Infographic (2400x1350) - BRAND NEW
# ---------------------------------------------------------------------------
def build_exam_blueprint() -> None:
    W, H = 2400, 1350
    img = draw_grid_bg(W, H, BG_OBSIDIAN, step=64, line_alpha=15)
    draw_glow_orb(img, 360, 220, 420, "#6366F1", 40)
    draw_glow_orb(img, 2060, 1100, 460, "#06B6D4", 35)
    d = ImageDraw.Draw(img, "RGBA")

    # Top accent bar
    d.rectangle([0, 0, W, 8], fill=hex_rgba("#6366F1"))
    d.rectangle([0, 0, 800, 8], fill=hex_rgba("#22D3EE"))
    d.rectangle([1600, 0, W, 8], fill=hex_rgba("#F59E0B"))

    # Header
    draw_shield_icon(d, 108, 92, 32, "#22D3EE")
    d.text((158, 56), "CEH v13 OFFICIAL EXAM BLUEPRINT v5.0 & PATTERN", font=font(44, "bold"), fill=hex_rgba(TEXT_WHITE))
    d.text((158, 114), "EC-Council Exam 312-50 (Knowledge)  •  CEH Practical (Hands-On Range)  •  CEH Master Pathway", font=font(23, "regular"), fill=hex_rgba(TEXT_MUTED))
    draw_pill(d, W - 360, 68, "BLUEPRINT v5.0 ALIGNED", hex_rgba("#0F172A"), "#22D3EE", outline="#22D3EE", size=17, pad_x=18, pad_y=10)

    # Top KPI Strip (2 Exam Tracks)
    kpis = [
        ("KNOWLEDGE EXAM (312-50)", "125 MCQs  |  4 Hours (240 min)", "Passing Cut Score: ~60% - 85% (varies by exam form)", "#6366F1"),
        ("CEH PRACTICAL EXAM", "20 Live Challenges  |  6 Hours", "Passing Score: 70%  (minimum 14 / 20 solved)", "#10B981"),
        ("CEH MASTER CREDENTIAL", "Theory + Practical Combined", "Open-note hands-on range using Kali & real tooling", "#F59E0B"),
    ]
    kx = 80
    kw = 724
    for title, main, sub, col in kpis:
        d.rounded_rectangle([kx, 180, kx + kw, 316], radius=16, fill=hex_rgba(CARD_DARK), outline=hex_rgba(col, 180), width=2)
        d.rectangle([kx + 20, 180, kx + 180, 186], fill=hex_rgba(col))
        d.text((kx + 28, 200), title, font=font(17, "bold"), fill=hex_rgba(col))
        d.text((kx + 28, 232), main, font=font(28, "bold"), fill=hex_rgba(TEXT_WHITE))
        d.text((kx + 28, 276), sub, font=font(18, "regular"), fill=hex_rgba(TEXT_MUTED))
        kx += kw + 34

    # Left Panel: 9 Domains Horizontal Bar Chart (312-50)
    lx, ly, lw, lh = 80, 356, 1340, 860
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=18, fill=hex_rgba(CARD_DARK), outline=hex_rgba(BORDER_SUBTLE), width=2)
    d.text((lx + 36, ly + 30), "312-50 KNOWLEDGE EXAM — 9 OFFICIAL DOMAINS (125 QUESTIONS)", font=font(24, "bold"), fill=hex_rgba(TEXT_WHITE))
    d.text((lx + 36, ly + 64), "Nominal weights sum to ~101% due to EC-Council rounding; question counts sum to exactly 125.", font=font(18, "regular"), fill=hex_rgba(TEXT_MUTED))

    by = ly + 118
    bar_x = lx + 465
    max_bar_w = 640
    for dname, pct, qs, mods, col in BLUEPRINT_DOMAINS:
        d.text((lx + 36, by + 6), dname, font=font(20, "semi"), fill=hex_rgba("#E2E8F0"))
        # Track background
        d.rounded_rectangle([bar_x, by + 6, bar_x + max_bar_w, by + 40], radius=10, fill=hex_rgba("#1E293B"))
        fill_w = max(28, int(max_bar_w * (pct / 26.0)))
        d.rounded_rectangle([bar_x, by + 6, bar_x + fill_w, by + 40], radius=10, fill=hex_rgba(col))
        d.text((bar_x + 14, by + 9), f"{pct}%", font=font(19, "bold"), fill=hex_rgba("#070B14" if col in ("#F59E0B", "#06B6D4", "#38BDF8", "#10B981", "#FB923C") else "#FFFFFF"))
        # Right labels: Q count + module badge
        d.text((bar_x + max_bar_w + 22, by + 7), f"{qs:2d} Qs", font=font(20, "bold", mono=True), fill=hex_rgba(col))
        draw_pill(d, bar_x + max_bar_w + 106, by + 5, mods, hex_rgba("#0F172A"), col, outline=hex_rgba(col, 150), size=14, pad_x=10, pad_y=4)
        by += 78

    # Top-3 Priority Callout inside left panel
    d.rounded_rectangle([lx + 36, ly + lh - 68, lx + lw - 36, ly + lh - 20], radius=10, fill=hex_rgba("#1E1B4B", 180), outline=hex_rgba("#6366F1", 150), width=1)
    d.text((lx + 58, ly + lh - 56), "HIGH-YIELD STUDY RULE:  Domains 2 + 3 + 4 + 5 (Modules 02 - 15) equal 70% of the entire 312-50 exam (~88 of 125 questions)!", font=font(18, "bold"), fill=hex_rgba("#E0E7FF"))

    # Right Panel: CEH Practical 20-Challenge Breakdown
    rx, ry, rw, rh = 1456, 356, 864, 540
    d.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=18, fill=hex_rgba(CARD_DARK), outline=hex_rgba(BORDER_SUBTLE), width=2)
    d.text((rx + 36, ry + 30), "CEH PRACTICAL — 20 LIVE CHALLENGES", font=font(24, "bold"), fill=hex_rgba(TEXT_WHITE))
    d.text((rx + 36, ry + 64), "Hands-on domain weighting (pass >= 14 / 20 solved)", font=font(18, "regular"), fill=hex_rgba(TEXT_MUTED))

    py = ry + 114
    pbar_x = rx + 266
    pmax_w = 410
    for pname, ppct, pchal, pcol in PRACTICAL_DOMAINS:
        d.text((rx + 36, py + 2), pname, font=font(18, "semi"), fill=hex_rgba("#E2E8F0"))
        d.rounded_rectangle([pbar_x, py + 4, pbar_x + pmax_w, py + 28], radius=8, fill=hex_rgba("#1E293B"))
        fw = max(24, int(pmax_w * (ppct / 27.0)))
        d.rounded_rectangle([pbar_x, py + 4, pbar_x + fw, py + 28], radius=8, fill=hex_rgba(pcol))
        d.text((pbar_x + pmax_w + 18, py + 2), f"{ppct:2d}% ({pchal})", font=font(17, "bold", mono=True), fill=hex_rgba(pcol))
        py += 44

    # Right Bottom Panel: AI Integration + Strategy
    ax, ay, aw, ah = 1456, 926, 864, 290
    d.rounded_rectangle([ax, ay, ax + aw, ay + ah], radius=18, fill=hex_rgba("#0B1628"), outline=hex_rgba("#22D3EE", 160), width=2)
    d.text((ax + 36, ay + 26), "CEH v13 EXAM DAY PLAYBOOK & AI FOCUS", font=font(22, "bold"), fill=hex_rgba("#22D3EE"))
    tips = [
        "AI is embedded across Recon, Scanning, Malware, Social Eng & Cloud (not isolated).",
        "Expect scenario questions: pick the BEST next step, port, flag, or PRIMARY fix.",
        "Watch classic traps: IDS vs IPS, Virus vs Worm, Tailgating vs Piggybacking.",
        "Pace target: ~90 seconds/question -> finish 125 MCQs in 3 hrs + 1 hr review.",
    ]
    ty = ay + 74
    for tip in tips:
        draw_bullet_diamond(d, ax + 46, ty + 13, 6, "#F59E0B")
        d.text((ax + 66, ty), tip, font=font(18, "regular"), fill=hex_rgba("#E2E8F0"))
        ty += 48

    # Footer
    d.text((80, H - 64), "Source: EC-Council CEH Exam Blueprint v5.0 (312-50 & CEH Practical)  |  Study Guide: CEHv13/CEH_EXAM_PATTERN_AND_PRACTICE_QUESTIONS.md", font=font(18, "regular"), fill=hex_rgba(TEXT_DIM))

    out = os.path.join(DIAGRAMS_DIR, "cehv13_exam_blueprint.png")
    img.convert("RGB").save(out, "PNG", optimize=True)
    print(f"[OK] {out}")


# ---------------------------------------------------------------------------
# 3. Master 20-Module Roadmap (3840x2500)
# ---------------------------------------------------------------------------
def build_master_roadmap() -> None:
    W, H = 3840, 2500
    img = draw_grid_bg(W, H, BG_OBSIDIAN, step=80, line_alpha=14)
    draw_glow_orb(img, 500, 300, 620, "#06B6D4", 30)
    draw_glow_orb(img, 3340, 2100, 620, "#10B981", 30)
    d = ImageDraw.Draw(img, "RGBA")

    # Top bar
    d.rectangle([0, 0, W, 12], fill=hex_rgba("#6366F1"))
    d.rectangle([0, 0, 960, 12], fill=hex_rgba("#06B6D4"))
    d.rectangle([960, 0, 1920, 12], fill=hex_rgba("#F43F5E"))
    d.rectangle([1920, 0, 2880, 12], fill=hex_rgba("#F59E0B"))
    d.rectangle([2880, 0, W, 12], fill=hex_rgba("#10B981"))

    draw_shield_icon(d, 152, 130, 44, "#22D3EE")
    d.text((226, 78), "CEH v13 COMPLETE 20-MODULE ARCHITECTURE ROADMAP", font=font(64, "bold"), fill=hex_rgba(TEXT_WHITE))
    d.text((226, 160), "Four Operational Phases  •  Mapped to Exam Blueprint v5.0 (312-50)  •  AI-Powered Ethical Hacking & Defensive Engineering", font=font(30, "regular"), fill=hex_rgba(TEXT_MUTED))

    # 4 Column Phase Layout
    col_x0 = 110
    col_gap = 44
    col_w = (W - col_x0 * 2 - col_gap * 3) // 4  # ~872
    top_y = 250

    phase_short_sub = {
        1: "Legal Rules, OSINT, Scanning & Vuln Analysis",
        2: "Access, Malware, Sniffing, DoS, Sessions & IDS",
        3: "Web, SQLi, Wi-Fi, Mobile & IoT/OT Systems",
        4: "Cloud Infrastructure, Containers & Crypto",
    }

    phase_cols = [
        (1, [1, 2, 3, 4, 5]),
        (2, [6, 7, 8, 9, 10, 11, 12]),
        (3, [13, 14, 15, 16, 17, 18]),
        (4, [19, 20]),
    ]

    mod_map = {m["num"]: m for m in MODULES}

    for idx, (pnum, mnums) in enumerate(phase_cols):
        p = PHASES[pnum]
        cx = col_x0 + idx * (col_w + col_gap)
        ac = p["accent"]

        # Column Container
        d.rounded_rectangle([cx, top_y, cx + col_w, H - 150], radius=24, fill=hex_rgba("#0A101D", 238), outline=hex_rgba(ac, 155), width=3)

        # Column Header (opaque jewel-toned blend so PNG looks deep dark on BOTH light & dark GitHub!)
        hdr_bg = blend_hex(ac, "#0A101D", 0.20)
        d.rounded_rectangle([cx, top_y, cx + col_w, top_y + 150], radius=24, fill=hdr_bg)
        d.rectangle([cx, top_y + 124, cx + col_w, top_y + 150], fill=hdr_bg)
        d.line([(cx, top_y + 150), (cx + col_w, top_y + 150)], fill=hex_rgba(ac, 200), width=3)
        draw_pill(d, cx + 28, top_y + 22, f"{p['name']}  •  {p['range']}", ac, "#070B14" if pnum != 2 else "#FFFFFF", size=20, pad_x=16, pad_y=6)
        d.text((cx + 28, top_y + 72), p["title"], font=font(35, "bold"), fill=hex_rgba(TEXT_WHITE))
        d.text((cx + 28, top_y + 116), phase_short_sub[pnum], font=font(18, "regular"), fill=hex_rgba("#E2E8F0"))

        # Arrow connecting phase headers
        if idx < 3:
            draw_right_arrow(d, cx + col_w + 4, top_y + 75, cx + col_w + col_gap - 4, PHASES[pnum + 1]["accent"], width=5, head=14)

        # Module Cards inside column
        cy = top_y + 174
        avail_h = (H - 174) - cy
        n = len(mnums)
        if pnum == 4:
            card_h = 330
            gap = 26
        elif n == 7:
            gap = 16
            card_h = (avail_h - gap * (n - 1)) // n
        else:
            gap = 20
            card_h = min(328, (avail_h - gap * (n - 1)) // n)

        for mn in mnums:
            m = mod_map[mn]
            d.rounded_rectangle([cx + 24, cy, cx + col_w - 24, cy + card_h], radius=16, fill=hex_rgba(CARD_ALT), outline=hex_rgba(BORDER_SUBTLE), width=2)
            d.rounded_rectangle([cx + 24, cy, cx + 34, cy + card_h], radius=6, fill=hex_rgba(ac))

            # Module badge + domain pill
            draw_pill(d, cx + 52, cy + 16, f"M{mn:02d}", ac, "#070B14" if pnum != 2 else "#FFFFFF", size=19, pad_x=13, pad_y=5, mono=True)
            draw_pill(d, cx + 140, cy + 18, m["domain"], hex_rgba("#070B14"), ac, outline=hex_rgba(ac, 145), size=15, pad_x=12, pad_y=4)

            # Title
            d.text((cx + 52, cy + 60), m["short"], font=font(29, "bold"), fill=hex_rgba(TEXT_WHITE))

            # Topic bullets: strictly 3 on tight 7-card column, 4 elsewhere
            max_t = 3 if card_h < 285 else 4
            ty = cy + 106
            line_step = 30 if card_h < 285 else 34
            for t in m["topics"][:max_t]:
                draw_bullet_diamond(d, cx + 62, ty + 12, 5, p["accent2"])
                d.text((cx + 78, ty), t, font=font(19 if card_h < 285 else 20, "regular"), fill=hex_rgba("#CBD5E1"))
                ty += line_step

            # Tool chips along bottom (guaranteed clear gap below bullets)
            tx = cx + 52
            chip_y = cy + card_h - 46
            for tool in m["tools"][:3]:
                nx, _ = draw_pill(d, tx, chip_y, tool, hex_rgba("#0F172A"), "#E2E8F0", outline="#334155", size=15, pad_x=12, pad_y=5, weight="semi", mono=True)
                if nx > cx + col_w - 40:
                    break
                tx = nx + 10

            cy += card_h + gap

        # Fill bottom space in Phase 4 with Exam Readiness & Master Study Loop cards
        if pnum == 4:
            box_y = cy + 16
            # Exam Summary card
            d.rounded_rectangle([cx + 24, box_y, cx + col_w - 24, box_y + 420], radius=16, fill=hex_rgba("#0F172A"), outline=hex_rgba("#6366F1", 180), width=2)
            d.text((cx + 54, box_y + 26), "EXAM 312-50 QUICK FACTS", font=font(26, "bold"), fill=hex_rgba("#818CF8"))
            facts = [
                "Format: 125 Multiple-Choice Questions",
                "Time: 4 Hours (240 Minutes)",
                "Pass Score: 60% - 85% (psychometric)",
                "Blueprint: Official v5.0 (9 Domains)",
                "Practical: 20 Challenges / 6 Hours",
                "Practical Pass: 70% (14 / 20 solved)",
                "Combined Title: CEH Master",
                "Repo Quizzes: 60 Module + 50 Mock Qs",
            ]
            fy = box_y + 82
            for fc in facts:
                draw_bullet_diamond(d, cx + 64, fy + 14, 6, "#22D3EE")
                d.text((cx + 84, fy), fc, font=font(22, "regular"), fill=hex_rgba("#E2E8F0"))
                fy += 40

            # AI Thread card
            ai_y = box_y + 454
            d.rounded_rectangle([cx + 24, ai_y, cx + col_w - 24, H - 180], radius=16, fill=hex_rgba("#082F49", 180), outline=hex_rgba("#22D3EE", 180), width=2)
            d.text((cx + 54, ai_y + 28), "CEH v13 AI-POWERED THREAD", font=font(26, "bold"), fill=hex_rgba("#22D3EE"))
            ai_items = [
                "AI Recon: Faster OSINT correlation & mapping",
                "AI Scanning: Smart fingerprinting & prioritization",
                "AI Exploits: Code review & PoC reasoning",
                "AI Social Eng: Deepfake & LLM phishing lures",
                "AI Defense: UEBA, NDR & alert triage",
                "Securing AI: Prompt injection & data poisoning",
            ]
            ay2 = ai_y + 84
            for ai_t in ai_items:
                draw_bullet_diamond(d, cx + 64, ay2 + 14, 6, "#F59E0B")
                for ln in wrap_text(ai_t, font(21, "regular"), col_w - 140):
                    d.text((cx + 84, ay2), ln, font=font(21, "regular"), fill=hex_rgba("#E2E8F0"))
                    ay2 += 34
                ay2 += 12

            # Core Study Loop
            d.text((cx + 54, H - 292), "RECOMMENDED STUDY LOOP", font=font(22, "bold"), fill=hex_rgba("#10B981"))
            steps = ["1. Read", "2. Visual", "3. PDF", "4. Quiz", "5. Lab"]
            sx2 = cx + 54
            for si, st in enumerate(steps):
                nx2, _ = draw_pill(d, sx2, H - 246, st, hex_rgba("#10B981", 40), "#6EE7B7", outline="#10B981", size=19, pad_x=16, pad_y=8)
                if si < len(steps) - 1:
                    draw_right_arrow(d, nx2 + 6, H - 227, nx2 + 30, "#10B981", width=3, head=9)
                sx2 = nx2 + 36

    # Bottom footer
    d.text((110, H - 94), "Cyber-Blog CEH v13 Master Curriculum  |  All 20 Modules Organized  •  30 Reference PDFs  •  Original Practice Questions  •  Defensive Engineering Focus", font=font(24, "regular"), fill=hex_rgba(TEXT_DIM))

    out = os.path.join(DIAGRAMS_DIR, "cehv13_master_roadmap.png")
    img.convert("RGB").save(out, "PNG", optimize=True)
    print(f"[OK] {out}")


# ---------------------------------------------------------------------------
# 4. Curriculum Flow Diagram (2400x1260)
# ---------------------------------------------------------------------------
def build_curriculum_flow() -> None:
    W, H = 2400, 1260
    img = draw_grid_bg(W, H, BG_OBSIDIAN, step=60, line_alpha=15)
    draw_glow_orb(img, 1200, 620, 560, "#6366F1", 32)
    d = ImageDraw.Draw(img, "RGBA")

    d.rectangle([0, 0, W, 8], fill=hex_rgba("#22D3EE"))
    draw_shield_icon(d, 108, 92, 32, "#6366F1")
    d.text((158, 56), "CEH v13 ETHICAL HACKING LIFECYCLE & CURRICULUM MAP", font=font(42, "bold"), fill=hex_rgba(TEXT_WHITE))
    d.text((158, 112), "How every module connects inside a real authorized penetration test — from scoping to remediation", font=font(23, "regular"), fill=hex_rgba(TEXT_MUTED))

    stages = [
        ("STAGE 1", "Scope & Discover", "M01 - M04", "#06B6D4", ["Signed RoE & Legal Auth", "Passive & Active OSINT", "Host, Port & OS Discovery", "SMB/SNMP/LDAP Enum"]),
        ("STAGE 2", "Assess & Prioritize", "M05", "#38BDF8", ["Credentialed Scans", "CVE & CWE Mapping", "CVSS v3/v4 Risk Scoring", "False-Positive Triage"]),
        ("STAGE 3", "Exploit & Access", "M06 - M09", "#F43F5E", ["Password & PrivEsc", "Malware Mechanics", "Sniffing & ARP MitM", "Social Eng & Phishing"]),
        ("STAGE 4", "Disrupt & Evade", "M10 - M12", "#FB923C", ["DoS / DDoS Vectors", "Session Hijacking", "IDS / IPS / Firewall", "Honeypots & Decoys"]),
        ("STAGE 5", "Modern Targets", "M13 - M18", "#F59E0B", ["Web Servers & Apps", "SQL Injection Defense", "Wi-Fi & WPA3 SAE", "Mobile, IoT & OT/ICS"]),
        ("STAGE 6", "Cloud, Crypto & Fix", "M19 - M20", "#10B981", ["IAM & Container Sec", "Serverless & APIs", "AES / RSA / PKI / TLS", "Report & Verify Fixes"]),
    ]

    sx0 = 84
    gap = 28
    cw = (W - sx0 * 2 - gap * 5) // 6  # ~348
    cy = 220
    ch = 530

    for i, (stag, title, mods, col, items) in enumerate(stages):
        x = sx0 + i * (cw + gap)
        d.rounded_rectangle([x, cy, x + cw, cy + ch], radius=18, fill=hex_rgba(CARD_DARK), outline=hex_rgba(col, 190), width=2)
        d.rounded_rectangle([x, cy, x + cw, cy + 12], radius=6, fill=hex_rgba(col))
        draw_pill(d, x + 22, cy + 32, stag, col, "#070B14" if col != "#F43F5E" else "#FFFFFF", size=15, pad_x=12, pad_y=5)
        draw_pill(d, x + cw - 128, cy + 32, mods, hex_rgba("#0F172A"), col, outline=hex_rgba(col, 150), size=14, pad_x=10, pad_y=5, mono=True)
        d.text((x + 22, cy + 88), title, font=font(27, "bold"), fill=hex_rgba(TEXT_WHITE))
        d.line([(x + 22, cy + 136), (x + cw - 22, cy + 136)], fill=hex_rgba(BORDER_SUBTLE), width=2)

        iy = cy + 168
        for it in items:
            draw_bullet_diamond(d, x + 32, iy + 13, 6, col)
            for ln in wrap_text(it, font(20, "regular"), cw - 68):
                d.text((x + 48, iy), ln, font=font(20, "regular"), fill=hex_rgba("#CBD5E1"))
                iy += 28
            iy += 28

        # Arrow to next
        if i < 5:
            draw_right_arrow(d, x + cw + 2, cy + ch // 2, x + cw + gap - 2, col, width=4, head=11)

    # Bottom Continuous Defense Feedback Loop Band
    ly = 820
    d.rounded_rectangle([84, ly, W - 84, ly + 310], radius=20, fill=hex_rgba("#0A1624"), outline=hex_rgba("#22D3EE", 150), width=2)
    d.text((126, ly + 28), "DEFENSIVE ENGINEERING & SOC FEEDBACK LOOP (CONTINUOUS RETEST)", font=font(25, "bold"), fill=hex_rgba("#22D3EE"))

    layers = [
        ("1. PREVENT", "Hardening, MFA, Patching,\nParameterized SQL, Least Priv", "#06B6D4"),
        ("2. DETECT", "SIEM, EDR, NDR, Sysmon,\nDAI, IDS/IPS, WAF Telemetry", "#6366F1"),
        ("3. RESPOND", "NIST SP 800-61 Triage,\nContain, Eradicate & Recover", "#F43F5E"),
        ("4. VERIFY", "Executive Report, Retest,\nPurple Team & AI Audits", "#10B981"),
    ]
    lx2 = 126
    lw2 = 500
    lgap = 46
    for i, (lt, ld, lcol) in enumerate(layers):
        d.rounded_rectangle([lx2, ly + 88, lx2 + lw2, ly + 258], radius=14, fill=hex_rgba(CARD_ALT), outline=hex_rgba(lcol, 165), width=2)
        d.text((lx2 + 26, ly + 112), lt, font=font(24, "bold"), fill=hex_rgba(lcol))
        for j, ln in enumerate(ld.split("\n")):
            d.text((lx2 + 26, ly + 158 + j * 34), ln, font=font(21, "regular"), fill=hex_rgba("#E2E8F0"))
        if i < 3:
            draw_right_arrow(d, lx2 + lw2 + 6, ly + 172, lx2 + lw2 + lgap - 6, lcol, width=4, head=12)
        lx2 += lw2 + lgap

    d.text((84, H - 64), "Key Exam Insight:  Every attack module in CEH v13 pairs offensive tradecraft with exact engineering countermeasures and detection signals.", font=font(19, "regular"), fill=hex_rgba(TEXT_DIM))

    out = os.path.join(DIAGRAMS_DIR, "cehv13_curriculum_flow.png")
    img.convert("RGB").save(out, "PNG", optimize=True)
    print(f"[OK] {out}")


# ---------------------------------------------------------------------------
# 5. AI-Powered Ethical Hacking Matrix (2400x1400)
# ---------------------------------------------------------------------------
def build_ai_matrix() -> None:
    W, H = 2400, 1400
    img = draw_grid_bg(W, H, BG_OBSIDIAN, step=64, line_alpha=15)
    draw_glow_orb(img, 1200, 740, 480, "#6366F1", 45)
    d = ImageDraw.Draw(img, "RGBA")

    d.rectangle([0, 0, W, 8], fill=hex_rgba("#6366F1"))
    d.rectangle([0, 0, 1200, 8], fill=hex_rgba("#22D3EE"))
    draw_shield_icon(d, 108, 92, 32, "#22D3EE")
    d.text((158, 56), "CEH v13 — AI-POWERED ETHICAL HACKING MATRIX", font=font(44, "bold"), fill=hex_rgba(TEXT_WHITE))
    d.text((158, 114), "How Artificial Intelligence transforms offense, defense, automation, and new attack surfaces across Blueprint v5.0", font=font(23, "regular"), fill=hex_rgba(TEXT_MUTED))

    quads = [
        (80, 198, "#06B6D4", "01  •  AI-ASSISTED RECON & SCANNING", "Modules 02 - 05  |  Faster Discovery", [
            "Aggregate public OSINT, subdomains & breach signals rapidly.",
            "Predict high-value attack surfaces & prioritize CVSS risk.",
            "Auto-correlate service banners against known CVEs.",
            "Generate custom reporting summaries for stakeholders.",
        ]),
        (1224, 198, "#F43F5E", "02  •  AI IN OFFENSIVE TRADECRAFT", "Modules 06 - 12  |  Smart Operations", [
            "Pattern-aware password cracking & credential risk analysis.",
            "LLM-crafted phishing pretexts, vishing & deepfake lures.",
            "Polymorphic evasion techniques testing behavioral EDR.",
            "Assisted code review to uncover subtle logic flaws.",
        ]),
        (80, 766, "#10B981", "03  •  AI-POWERED BLUE TEAM DEFENSE", "SOC, NDR & Automated Triage", [
            "UEBA baselines spot anomalous logins & lateral movement.",
            "ML-assisted malware triage flags zero-day behaviors.",
            "Automated SIEM alert clustering cuts analyst fatigue.",
            "AI playbooks accelerate containment & incident notes.",
        ]),
        (1224, 766, "#F59E0B", "04  •  ATTACKING & SECURING AI SYSTEMS", "OWASP LLM Top 10 Concepts", [
            "Prompt injection & jailbreaks overriding system guardrails.",
            "Training data poisoning & backdoored model weights.",
            "Model inversion, extraction & sensitive data leakage.",
            "Defend via input filters, sandboxing, RBAC & red teaming.",
        ]),
    ]

    qw, qh = 1096, 526
    for qx, qy, qcol, qtitle, qsub, qitems in quads:
        d.rounded_rectangle([qx, qy, qx + qw, qy + qh], radius=22, fill=hex_rgba(CARD_DARK), outline=hex_rgba(qcol, 190), width=3)
        q_hdr_bg = blend_hex(qcol, CARD_DARK, 0.22)
        d.rounded_rectangle([qx, qy, qx + qw, qy + 104], radius=22, fill=q_hdr_bg)
        d.rectangle([qx, qy + 78, qx + qw, qy + 104], fill=q_hdr_bg)
        d.line([(qx, qy + 104), (qx + qw, qy + 104)], fill=hex_rgba(qcol, 150), width=2)
        d.text((qx + 38, qy + 24), qtitle, font=font(27, "bold"), fill=hex_rgba(qcol))
        d.text((qx + 38, qy + 64), qsub, font=font(19, "semi"), fill=hex_rgba("#CBD5E1"))

        iy = qy + 144
        for item in qitems:
            draw_bullet_diamond(d, qx + 48, iy + 14, 7, qcol)
            for ln in wrap_text(item, font(23, "regular"), qw - 110):
                d.text((qx + 72, iy), ln, font=font(23, "regular"), fill=hex_rgba("#E2E8F0"))
                iy += 34
            iy += 48

    # Center Diamond Hub
    cx, cy = W // 2, 745
    pts = [(cx, cy - 86), (cx + 128, cy), (cx, cy + 86), (cx - 128, cy)]
    d.polygon(pts, fill=hex_rgba("#0F172A"), outline=hex_rgba("#6366F1"), width=4)
    w1, _ = text_size("CEH v13", font(24, "bold"))
    w2, _ = text_size("AI CORE", font(22, "bold"))
    d.text((cx - w1 // 2, cy - 28), "CEH v13", font=font(24, "bold"), fill=hex_rgba("#FFFFFF"))
    d.text((cx - w2 // 2, cy + 4), "AI CORE", font=font(22, "bold"), fill=hex_rgba("#22D3EE"))

    d.text((80, H - 64), "Key Exam Reminder: AI augments ethical hacking decisions, but legal authorization, human judgment & verification always come first.", font=font(19, "regular"), fill=hex_rgba(TEXT_DIM))

    out = os.path.join(DIAGRAMS_DIR, "cehv13_ai_matrix.png")
    img.convert("RGB").save(out, "PNG", optimize=True)
    print(f"[OK] {out}")


# ---------------------------------------------------------------------------
# 6. Four Phase Overview Infographics (2400x1350)
# ---------------------------------------------------------------------------
def build_phase_overviews() -> None:
    W, H = 2400, 1350
    mod_map = {m["num"]: m for m in MODULES}
    phase_modules = {
        1: [1, 2, 3, 4, 5],
        2: [6, 7, 8, 9, 10, 11, 12],
        3: [13, 14, 15, 16, 17, 18],
        4: [19, 20],
    }

    for pnum in (1, 2, 3, 4):
        p = PHASES[pnum]
        ac, ac2 = p["accent"], p["accent2"]
        img = load_bg(p["bg_file"], W, H, p["bg_tint"], overlay_alpha=182, brightness=0.72)
        d = ImageDraw.Draw(img, "RGBA")

        d.rectangle([0, 0, W, 10], fill=hex_rgba(ac))
        draw_pill(d, 80, 56, f"{p['name']}  •  {p['range']}", ac, "#070B14" if pnum != 2 else "#FFFFFF", size=20, pad_x=18, pad_y=8)
        d.text((80, 116), p["title"], font=font(56, "bold"), fill=hex_rgba(TEXT_WHITE))
        d.text((80, 188), p["subtitle"], font=font(25, "regular"), fill=hex_rgba("#CBD5E1"))

        mnums = phase_modules[pnum]
        n = len(mnums)

        # Clean responsive grid
        if n <= 2:
            cols, rows = 2, 1
        elif n <= 5:
            cols, rows = 3, 2
        elif n == 6:
            cols, rows = 3, 2
        else:  # 7
            cols, rows = 4, 2

        gx, gy = 80, 268
        gap_x, gap_y = 32, 32
        cw = (W - gx * 2 - gap_x * (cols - 1)) // cols
        ch = (H - gy - 110 - gap_y * (rows - 1)) // rows

        for idx, mn in enumerate(mnums):
            m = mod_map[mn]
            r = idx // cols
            c = idx % cols
            x = gx + c * (cw + gap_x)
            y = gy + r * (ch + gap_y)
            # For 5 modules in 3x2, center last 2 wider or keep balanced
            if n == 5 and r == 1:
                wide_cw = (W - gx * 2 - gap_x) // 2
                x = gx + c * (wide_cw + gap_x)
                cur_w = wide_cw
            elif n == 7 and r == 1:
                wide_cw = (W - gx * 2 - gap_x * 2) // 3
                x = gx + c * (wide_cw + gap_x)
                cur_w = wide_cw
            else:
                cur_w = cw

            d.rounded_rectangle([x, y, x + cur_w, y + ch], radius=20, fill=hex_rgba("#0A101D", 232), outline=hex_rgba(ac, 165), width=2)
            d.rounded_rectangle([x, y, x + cur_w, y + 8], radius=4, fill=hex_rgba(ac))

            draw_pill(d, x + 28, y + 26, f"MODULE {mn:02d}", ac, "#070B14" if pnum != 2 else "#FFFFFF", size=16, pad_x=14, pad_y=5, mono=True)
            draw_pill(d, x + 172, y + 26, m["domain"].split("|")[0].strip() + ")", hex_rgba("#0F172A"), ac2, outline=hex_rgba(ac2, 130), size=14, pad_x=12, pad_y=5) if "|" in m["domain"] else None

            t_font = font(30 if cur_w > 600 else 26, "bold")
            ty = y + 76
            for ln in wrap_text(m["title"], t_font, cur_w - 56)[:2]:
                d.text((x + 28, ty), ln, font=t_font, fill=hex_rgba(TEXT_WHITE))
                ty += 38 if cur_w > 600 else 34

            # Simple takeaway
            sf = font(18, "regular")
            ty += 8
            for ln in wrap_text(m["simple"], sf, cur_w - 56)[:2]:
                d.text((x + 28, ty), ln, font=sf, fill=hex_rgba("#94A3B8"))
                ty += 26

            d.line([(x + 28, ty + 10), (x + cur_w - 28, ty + 10)], fill=hex_rgba(BORDER_SUBTLE), width=1)
            ty += 24
            for t in m["topics"][:4]:
                if ty + 30 > y + ch - 78:
                    break
                draw_bullet_diamond(d, x + 36, ty + 12, 5, ac2)
                d.text((x + 52, ty), t, font=font(18 if cur_w > 600 else 16, "regular"), fill=hex_rgba("#E2E8F0"))
                ty += 30

            # Bottom 2-column tools strip
            tx = x + 28
            chip_y = y + ch - 58
            for tool in m["tools"][: (4 if cur_w > 700 else 3)]:
                nx, _ = draw_pill(d, tx, chip_y, tool, hex_rgba("#0F172A"), "#E2E8F0", outline="#334155", size=14, pad_x=10, pad_y=5, weight="semi", mono=True)
                if nx > x + cur_w - 30:
                    break
                tx = nx + 8

            # Extra deep-dive note for Phase 4 spacious cards
            if pnum == 4:
                ey = y + ch - 252
                d.rounded_rectangle([x + 28, ey, x + cur_w - 28, ey + 162], radius=14, fill=blend_hex("#0F172A", "#0A101D", 0.90), outline=hex_rgba(ac2, 160), width=2)
                d.text((x + 48, ey + 16), "DEFENSIVE PRIORITY", font=font(16, "bold"), fill=hex_rgba(ac2))
                for k, ln in enumerate(wrap_text(m["defense"], font(20, "regular"), cur_w - 104)[:2]):
                    d.text((x + 48, ey + 44 + k * 27), ln, font=font(20, "regular"), fill=hex_rgba("#E2E8F0"))
                for k, ln in enumerate(wrap_text("EXAM TIP: " + m["exam_tip"], font(16, "semi"), cur_w - 104)[:2]):
                    d.text((x + 48, ey + 104 + k * 22), ln, font=font(16, "semi"), fill=hex_rgba("#FCD34D"))

        d.text((80, H - 66), f"Cyber-Blog CEH v13  •  {p['name']}: {p['title']} ({p['range']})  •  Official Exam Blueprint v5.0", font=font(19, "regular"), fill=hex_rgba(TEXT_DIM))

        out = os.path.join(PHASES_DIR, f"phase_{pnum}_overview.png")
        img.convert("RGB").save(out, "PNG", optimize=True)
        print(f"[OK] {out}")


# ---------------------------------------------------------------------------
# 7. Twenty Module Banners (1400x600 JPEG)
# ---------------------------------------------------------------------------
def build_module_banners() -> None:
    W, H = 1400, 600
    for m in MODULES:
        p = PHASES[m["phase"]]
        ac, ac2 = p["accent"], p["accent2"]
        img = load_bg(p["bg_file"], W, H, p["bg_tint"], overlay_alpha=155, brightness=0.82)
        scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(scrim)
        for x in range(W):
            t = min(1.0, max(0.0, (x - 420) / 780))
            a = int(230 * (1 - t) + 75 * t)
            sd.line([(x, 0), (x, H)], fill=(7, 11, 20, a))
        img = Image.alpha_composite(img, scrim)
        d = ImageDraw.Draw(img, "RGBA")

        # Left vertical bar + top thin accent
        d.rectangle([0, 0, 12, H], fill=hex_rgba(ac))
        d.rectangle([0, 0, W, 6], fill=hex_rgba(ac))

        # Big watermarked module number right side
        big_n = f"{m['num']:02d}"
        bf = font(260, "bold")
        bw, bh = text_size(big_n, bf)
        d.text((W - bw - 56, H // 2 - bh // 2 - 20), big_n, font=bf, fill=hex_rgba(ac, 52))

        # Top pills
        bx, _ = draw_pill(d, 64, 58, f"MODULE {m['num']:02d} OF 20", ac, "#070B14" if m["phase"] != 2 else "#FFFFFF", size=17, pad_x=16, pad_y=8, mono=True)
        bx, _ = draw_pill(d, bx + 14, 58, f"{p['name']}: {p['title'].upper()}", hex_rgba("#0F172A", 225), ac2, outline=hex_rgba(ac2, 170), size=16, pad_x=16, pad_y=8)
        draw_pill(d, bx + 14, 58, m["domain"], hex_rgba("#0F172A", 225), "#FCD34D", outline=hex_rgba("#F59E0B", 160), size=16, pad_x=16, pad_y=8)

        # Title
        tf = font(58 if len(m["title"]) <= 28 else 50, "bold")
        ty = 136
        for ln in wrap_text(m["title"], tf, 960)[:2]:
            d.text((64, ty), ln, font=tf, fill=hex_rgba(TEXT_WHITE))
            ty += 66 if len(m["title"]) <= 28 else 58

        # Simple intuition line
        ty += 16
        for ln in wrap_text(m["simple"], font(23, "regular"), 890)[:2]:
            d.text((64, ty), ln, font=font(23, "regular"), fill=hex_rgba("#CBD5E1"))
            ty += 33

        # Topic pills bottom row
        px = 64
        py = 446
        for topic in m["topics"][:3]:
            nx, _ = draw_pill(d, px, py, topic, hex_rgba("#0D1322", 230), "#E2E8F0", outline=hex_rgba(ac, 140), size=15, pad_x=14, pad_y=7, weight="semi")
            if nx > W - 60:
                break
            px = nx + 12

        # Footer strip
        d.line([(64, 520), (W - 64, 520)], fill=hex_rgba("#334155", 170), width=1)
        draw_shield_icon(d, 78, 552, 16, ac)
        d.text((104, 539), "CEH v13 (312-50)  •  Study Notes  •  Exam Traps  •  Practice Quiz  •  PDF Reference", font=font(18, "semi"), fill=hex_rgba("#94A3B8"))
        d.text((W - 310, 540), "Cyber-Blog  /  CEHv13", font=font(17, "regular", mono=True), fill=hex_rgba(ac2))

        out = os.path.join(BANNERS_DIR, f"module_{m['num']:02d}_banner.jpg")
        img.convert("RGB").save(out, "JPEG", quality=92)
    print("[OK] Generated 20 module banners")


# ---------------------------------------------------------------------------
# 8. Twenty Module Cheat-Sheet Cards (1400x880 PNG)
# ---------------------------------------------------------------------------
def build_module_cards() -> None:
    W, H = 1400, 880
    for m in MODULES:
        p = PHASES[m["phase"]]
        ac, ac2 = p["accent"], p["accent2"]
        img = draw_grid_bg(W, H, BG_OBSIDIAN, step=48, line_alpha=15)
        draw_glow_orb(img, W - 180, 120, 320, ac, 38)
        d = ImageDraw.Draw(img, "RGBA")

        # Frame
        d.rounded_rectangle([18, 18, W - 18, H - 18], radius=22, fill=hex_rgba("#090E1B", 230), outline=hex_rgba(ac, 150), width=3)
        d.rounded_rectangle([18, 18, W - 18, 28], radius=6, fill=hex_rgba(ac))

        # Top header
        bx, _ = draw_pill(d, 56, 56, f"M{m['num']:02d}", ac, "#070B14" if m["phase"] != 2 else "#FFFFFF", size=22, pad_x=18, pad_y=8, mono=True)
        bx, _ = draw_pill(d, bx + 14, 58, f"{p['name']} • {p['title']}", hex_rgba("#0F172A"), ac2, outline=hex_rgba(ac2, 160), size=16, pad_x=14, pad_y=7)
        draw_pill(d, W - 310, 58, m["domain"], hex_rgba("#0F172A"), "#FCD34D", outline=hex_rgba("#F59E0B", 160), size=16, pad_x=14, pad_y=7)

        d.text((56, 120), m["title"], font=font(46 if len(m["title"]) <= 30 else 40, "bold"), fill=hex_rgba(TEXT_WHITE))

        # Plain English Callout
        d.rounded_rectangle([56, 198, W - 56, 304], radius=14, fill=hex_rgba("#0F172A"), outline=hex_rgba(ac, 140), width=2)
        d.rectangle([56, 198, 64, 304], fill=hex_rgba(ac))
        d.text((86, 214), "IN SIMPLE WORDS", font=font(15, "bold"), fill=hex_rgba(ac))
        for k, ln in enumerate(wrap_text(m["simple"], font(23, "regular"), W - 180)[:2]):
            d.text((86, 240 + k * 30), ln, font=font(23, "regular"), fill=hex_rgba("#E2E8F0"))

        # Left Panel: Core Exam Topics
        lx, ly, lw, lh = 56, 336, 670, 316
        d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=16, fill=hex_rgba(CARD_DARK), outline=hex_rgba(BORDER_SUBTLE), width=2)
        d.text((lx + 28, ly + 22), "CORE EXAM TOPICS", font=font(19, "bold"), fill=hex_rgba(ac2))
        ty = ly + 68
        for t in m["topics"]:
            draw_bullet_diamond(d, lx + 38, ty + 14, 6, ac)
            d.text((lx + 58, ty), t, font=font(22, "semi"), fill=hex_rgba(TEXT_WHITE))
            ty += 58

        # Right Panel: Key Tools & Standards (2-column grid)
        rx, ry, rw, rh = 758, 336, 586, 316
        d.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=16, fill=hex_rgba(CARD_DARK), outline=hex_rgba(BORDER_SUBTLE), width=2)
        d.text((rx + 28, ry + 22), "TOOLS, PROTOCOLS & STANDARDS", font=font(19, "bold"), fill=hex_rgba("#10B981"))
        col_w2 = (rw - 76) // 2
        for idx, tool in enumerate(m["tools"][:6]):
            col_i = idx % 2
            row_i = idx // 2
            tx = rx + 28 + col_i * (col_w2 + 20)
            ty2 = ry + 72 + row_i * 76
            d.rounded_rectangle([tx, ty2, tx + col_w2, ty2 + 56], radius=10, fill=hex_rgba("#111A2E"), outline=hex_rgba("#334155"), width=1)
            d.text((tx + 18, ty2 + 16), tool, font=font(19, "bold", mono=True), fill=hex_rgba("#E2E8F0"))

        # Bottom Left: Defense Engineering (opaque deep emerald fill)
        bx1, by1, bw1, bh1 = 56, 680, 626, 126
        d.rounded_rectangle([bx1, by1, bx1 + bw1, by1 + bh1], radius=14, fill=blend_hex("#065F46", "#070B14", 0.42), outline=blend_hex("#10B981", "#070B14", 0.80), width=2)
        d.text((bx1 + 24, by1 + 16), "DEFENSE & COUNTERMEASURES", font=font(16, "bold"), fill=hex_rgba("#34D399"))
        for k, ln in enumerate(wrap_text(m["defense"], font(19, "regular"), bw1 - 48)[:2]):
            d.text((bx1 + 24, by1 + 46 + k * 28), ln, font=font(19, "regular"), fill=hex_rgba("#ECFDF5"))

        # Bottom Right: High-Yield Exam Tip (opaque deep amber fill)
        bx2, by2, bw2, bh2 = 708, 680, 636, 126
        d.rounded_rectangle([bx2, by2, bx2 + bw2, by2 + bh2], radius=14, fill=blend_hex("#92400E", "#070B14", 0.42), outline=blend_hex("#F59E0B", "#070B14", 0.80), width=2)
        d.text((bx2 + 24, by2 + 16), "HIGH-YIELD EXAM TRAP / TIP", font=font(16, "bold"), fill=hex_rgba("#FBBF24"))
        for k, ln in enumerate(wrap_text(m["exam_tip"], font(19, "regular"), bw2 - 48)[:2]):
            d.text((bx2 + 24, by2 + 46 + k * 28), ln, font=font(19, "regular"), fill=hex_rgba("#FEF3C7"))

        d.text((56, H - 54), "CEH v13 Quick-Revision Card  •  Cyber-Blog Knowledge Base  •  Exam 312-50 & CEH Practical", font=font(16, "regular"), fill=hex_rgba(TEXT_DIM))

        out = os.path.join(CARDS_DIR, f"module_{m['num']:02d}_card.png")
        img.convert("RGB").save(out, "PNG", optimize=True)
    print("[OK] Generated 20 module cards")


# ---------------------------------------------------------------------------
# 9. Animated 22-Frame Showcase GIF (960x540)
# ---------------------------------------------------------------------------
def build_showcase_gif() -> None:
    W, H = 960, 540
    frames: list[Image.Image] = []
    durations: list[int] = []

    # Frame 0: Title Intro Slide
    hero_path = os.path.join(HERO_DIR, "cehv13_hero_banner.jpg")
    intro = Image.open(hero_path).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    frames.append(intro)
    durations.append(2200)

    # Frames 1..20: Every Module Card cleanly framed with progress bar
    for idx, m in enumerate(MODULES):
        p = PHASES[m["phase"]]
        ac = p["accent"]
        cpath = os.path.join(CARDS_DIR, f"module_{m['num']:02d}_card.png")
        card = Image.open(cpath).convert("RGBA").resize((W, H - 14), Image.Resampling.LANCZOS)
        frame = Image.new("RGBA", (W, H), hex_rgba(BG_OBSIDIAN))
        frame.paste(card, (0, 0))
        d = ImageDraw.Draw(frame)
        # Bottom progress track
        d.rectangle([0, H - 14, W, H], fill=hex_rgba("#0F172A"))
        prog_w = int(W * ((idx + 1) / 20.0))
        d.rectangle([0, H - 14, prog_w, H], fill=hex_rgba(ac))
        frames.append(frame.convert("RGB"))
        durations.append(1600)

    # Frame 21: Exam Blueprint Outro Slide
    bp_path = os.path.join(DIAGRAMS_DIR, "cehv13_exam_blueprint.png")
    outro = Image.open(bp_path).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    frames.append(outro)
    durations.append(2800)

    # Quantize consistently for crisp text + small file size
    pal_frames = [fr.quantize(colors=128, method=Image.Quantize.MEDIANCUT) for fr in frames]
    out = os.path.join(HERO_DIR, "cehv13_modules_showcase.gif")
    pal_frames[0].save(
        out,
        save_all=True,
        append_images=pal_frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    sz_mb = os.path.getsize(out) / 1048576
    print(f"[OK] {out} ({sz_mb:.2f} MB, {len(pal_frames)} frames)")


def main() -> None:
    print("Re-creating complete CEH v13 visual suite...")
    build_hero_banner()
    build_exam_blueprint()
    build_master_roadmap()
    build_curriculum_flow()
    build_ai_matrix()
    build_phase_overviews()
    build_module_banners()
    build_module_cards()
    build_showcase_gif()
    print("Done! All CEH v13 visuals rebuilt cleanly.")


if __name__ == "__main__":
    main()
