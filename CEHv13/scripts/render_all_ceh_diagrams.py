"""Convert all Mermaid diagrams inside CEHv13/ into crisp, readable, bright PNG graphics.

Design Philosophy (Clean Editorial — Maximum Font Clarity):
- Soft bright background (#F4F7FA) with clean white elevated cards (#FFFFFF)
- Deep navy-slate ink (#0F172A) -> >15:1 contrast for phones, laptops & print
- 2x supersampled rendering (anti-aliased LANCZOS downsample) for razor-sharp fonts
- Generous padding, auto-sized canvas, opaque white label halos -> ZERO overlaps ever
- Zero literal quotes, zero dark gray Mermaid boxes, zero emoji tofu glyphs
- Smart flat vector icons for sequence-diagram actors (Laptop, Server, Router,
  Attacker, Firewall, Database, Cloud, Shield, Phone, PLC, DNS/Mail)

Replaces every ```mermaid ... ``` block in CEHv13/*.md and CEHv13/Module XX/README.md
with a relative Markdown image embed pointing to CEHv13/images/concepts/<name>.png.
"""

from __future__ import annotations

import io
import math
import os
import re
import sys
from collections import defaultdict, deque
from PIL import Image, ImageDraw, ImageFont

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # CEHv13/
OUT_DIR = os.path.join(BASE_DIR, "images", "concepts")
os.makedirs(OUT_DIR, exist_ok=True)

# 2x supersampling for silky crisp anti-aliased lines & text
S = 2

# Fonts (Windows Segoe UI = ultra-clean legible humanist sans)
F_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
F_SEMI = r"C:\Windows\Fonts\seguisb.ttf"
F_REG = r"C:\Windows\Fonts\segoeui.ttf"
if not os.path.exists(F_SEMI):
    F_SEMI = F_BOLD

_FC: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def fnt(sz: int, kind: str = "semi") -> ImageFont.FreeTypeFont:
    px = max(12, int(sz * S))
    k = (kind, px)
    if k not in _FC:
        p = F_BOLD if kind == "bold" else (F_SEMI if kind == "semi" else F_REG)
        _FC[k] = ImageFont.truetype(p, px)
    return _FC[k]


def rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


# Clean Accessible Palette (high contrast on bright #F4F7FA canvas)
BG = (244, 247, 250)       # #F4F7FA
WHITE = (255, 255, 255)
INK = (15, 23, 42)         # #0F172A primary text
MUTED = (71, 85, 105)      # #475569 secondary text
BORDER = (203, 213, 225)   # #CBD5E1
SHADOW = (222, 229, 237)
LINE_CLR = (71, 85, 105)

# Color cycle for depth layers & actors: (accent_hex, pastel_bg_hex)
PALETTE = [
    ("#0284C7", "#E0F2FE"),  # Sky Blue
    ("#4F46E5", "#E0E7FF"),  # Indigo
    ("#059669", "#D1FAE5"),  # Emerald
    ("#D97706", "#FEF3C7"),  # Amber
    ("#7C3AED", "#EDE9FE"),  # Violet
    ("#DC2626", "#FEE2E2"),  # Coral Red
    ("#0D9488", "#CCFBF1"),  # Teal
]

PHASE_ACCENT = {
    "M01": "#0284C7", "M02": "#0284C7", "M03": "#0284C7", "M04": "#0284C7", "M05": "#0284C7",
    "M06": "#DC2626", "M07": "#DC2626", "M08": "#DC2626", "M09": "#DC2626", "M10": "#DC2626", "M11": "#DC2626", "M12": "#DC2626",
    "M13": "#D97706", "M14": "#D97706", "M15": "#D97706", "M16": "#7C3AED", "M17": "#7C3AED", "M18": "#7C3AED",
    "M19": "#059669", "M20": "#059669",
    "MASTER": "#4F46E5", "EXAM": "#4F46E5",
}


# ---------------------------------------------------------------------------
# Text sanitization (ZERO tofu boxes, ZERO literal quotes!)
# ---------------------------------------------------------------------------
_REPL = {
    "\u2192": "->", "\u2190": "<-", "\u2194": "<->", "\u27f6": "->", "\u2794": "->",
    "\u21d2": "=>", "\u2014": " - ", "\u2013": "-", "\u2018": "'", "\u2019": "'",
    "\u201c": '"', "\u201d": '"', "\u2022": "|", "\u00d7": "x", "\u2264": "<=",
    "\u2265": ">=", "\u2248": "~", "\u0394": "Delta ", "\u2026": "...", "\u00a0": " ",
    "\u00b7": "|", "\u2713": "[OK]", "\u2714": "[OK]", "\u2717": "[X]", "\u2718": "[X]",
}


def clean_text(s: str) -> str:
    if not s:
        return ""
    s = s.replace("\\n", "\n")
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    for k, v in _REPL.items():
        s = s.replace(k, v)
    # Strip emojis / non-BMP & uncommon symbols safely keeping Latin + printable ASCII
    out = []
    for ch in s:
        cp = ord(ch)
        if ch in ("\n", "\t") or (32 <= cp <= 126) or (160 <= cp <= 255):
            out.append(ch)
    s = "".join(out)
    # Strip wrapping quotes added in Mermaid labels
    lines = []
    for ln in s.splitlines():
        ln = ln.strip()
        if len(ln) >= 2 and ln[0] == '"' and ln[-1] == '"':
            ln = ln[1:-1].strip()
        ln = re.sub(r"  +", " ", ln)
        if ln:
            lines.append(ln)
    return "\n".join(lines)


def tsize(txt: str, f: ImageFont.FreeTypeFont) -> tuple[int, int]:
    bb = f.getbbox(txt)
    return (bb[2] - bb[0], bb[3] - bb[1])


def wrap_lines(txt: str, f: ImageFont.FreeTypeFont, max_w_1x: int) -> list[str]:
    max_px = int(max_w_1x * S)
    result: list[str] = []
    for para in txt.split("\n"):
        words = para.split()
        if not words:
            continue
        cur = []
        for w in words:
            trial = " ".join(cur + [w])
            if tsize(trial, f)[0] <= max_px or not cur:
                cur.append(w)
            else:
                result.append(" ".join(cur))
                cur = [w]
        if cur:
            result.append(" ".join(cur))
    return result or [""]


def draw_shadow_card(d: ImageDraw.ImageDraw, x1: float, y1: float, x2: float, y2: float, fill, outline, r: float = 14, width: float = 2.5) -> None:
    d.rounded_rectangle([(x1 + 3) * S, (y1 + 5) * S, (x2 + 3) * S, (y2 + 5) * S], radius=r * S, fill=SHADOW)
    d.rounded_rectangle([x1 * S, y1 * S, x2 * S, y2 * S], radius=r * S, fill=fill, outline=outline, width=max(1, int(width * S)))


def draw_arrow(d: ImageDraw.ImageDraw, x1: float, y1: float, x2: float, y2: float, col, dashed: bool = False, width: float = 3.0, head: float = 11) -> None:
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 2:
        return
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux
    ex, ey = x2 - ux * (head * 0.7), y2 - uy * (head * 0.7)
    if dashed:
        seg, gap = 11.0, 7.0
        cur = 0.0
        max_l = max(0.0, dist - head * 0.7)
        while cur < max_l:
            nxt = min(max_l, cur + seg)
            d.line([((x1 + ux * cur) * S, (y1 + uy * cur) * S), ((x1 + ux * nxt) * S, (y1 + uy * nxt) * S)], fill=col, width=max(1, int(width * S)))
            cur += seg + gap
    else:
        d.line([(x1 * S, y1 * S), (ex * S, ey * S)], fill=col, width=max(1, int(width * S)))
    tip = (x2 * S, y2 * S)
    b1 = ((x2 - ux * head + px * (head * 0.56)) * S, (y2 - uy * head + py * (head * 0.56)) * S)
    b2 = ((x2 - ux * head - px * (head * 0.56)) * S, (y2 - uy * head - py * (head * 0.56)) * S)
    d.polygon([tip, b1, b2], fill=col)


# ---------------------------------------------------------------------------
# Flat Clean Vector Icons for Actors
# ---------------------------------------------------------------------------
def draw_actor_icon(d: ImageDraw.ImageDraw, cx: float, cy: float, label: str, accent: str, pastel: str) -> None:
    ac, pa = rgb(accent), rgb(pastel)
    low = label.lower()
    d.ellipse([(cx - 26) * S, (cy - 26) * S, (cx + 26) * S, (cy + 26) * S], fill=pa, outline=ac, width=int(2.5 * S))
    if any(k in low for k in ("attack", "hacker", "evil", "zombie", "malware", "rogue", "thief", "threat")):
        d.polygon([(cx * S, (cy - 14) * S), ((cx + 13) * S, (cy + 2) * S), ((cx + 9) * S, (cy + 13) * S), ((cx - 9) * S, (cy + 13) * S), ((cx - 13) * S, (cy + 2) * S)], fill=INK)
        d.rounded_rectangle([(cx - 7) * S, (cy - 3) * S, (cx + 7) * S, (cy + 2) * S], radius=2 * S, fill=rgb("#FCA5A5"))
    elif any(k in low for k in ("router", "gateway", "hop", "switch", "isp", "proxy")):
        d.ellipse([(cx - 15) * S, (cy - 11) * S, (cx + 15) * S, (cy + 11) * S], fill=WHITE, outline=INK, width=int(2 * S))
        d.line([((cx - 9) * S, cy * S), ((cx + 9) * S, cy * S)], fill=INK, width=int(2 * S))
        d.line([(cx * S, (cy - 6) * S), (cx * S, (cy + 6) * S)], fill=INK, width=int(2 * S))
    elif any(k in low for k in ("db", "database", "sql", "store", "cache", "kdc", "ad", "ldap")):
        d.rounded_rectangle([(cx - 14) * S, (cy - 11) * S, (cx + 14) * S, (cy + 12) * S], radius=6 * S, fill=WHITE, outline=INK, width=int(2 * S))
        d.arc([(cx - 14) * S, (cy - 6) * S, (cx + 14) * S, (cy + 4) * S], 0, 180, fill=INK, width=int(2 * S))
        d.ellipse([(cx - 14) * S, (cy - 15) * S, (cx + 14) * S, (cy - 7) * S], fill=WHITE, outline=INK, width=int(2 * S))
    elif any(k in low for k in ("fw", "firewall", "waf", "ids", "ips", "shield", "guard", "defense", "ca", "auth")):
        pts = [(cx * S, (cy - 14) * S), ((cx + 12) * S, (cy - 8) * S), ((cx + 10) * S, (cy + 4) * S), (cx * S, (cy + 14) * S), ((cx - 10) * S, (cy + 4) * S), ((cx - 12) * S, (cy - 8) * S)]
        d.polygon(pts, fill=WHITE, outline=INK)
        d.line(pts + [pts[0]], fill=INK, width=int(2 * S), joint="curve")
    elif any(k in low for k in ("server", "dest", "target", "victim", "host", "web", "app", "api", "service", "imds", "meta", "cloud", "ap")):
        for dy in (-9, 0, 9):
            d.rounded_rectangle([(cx - 14) * S, (cy + dy - 3.5) * S, (cx + 14) * S, (cy + dy + 3.5) * S], radius=2 * S, fill=WHITE, outline=INK, width=int(1.8 * S))
            d.ellipse([(cx - 10) * S, (cy + dy - 1.5) * S, (cx - 7) * S, (cy + dy + 1.5) * S], fill=ac)
    else:
        # Clean laptop/client icon
        d.rounded_rectangle([(cx - 14) * S, (cy - 10) * S, (cx + 14) * S, (cy + 5) * S], radius=2 * S, fill=WHITE, outline=INK, width=int(2 * S))
        d.polygon([((cx - 18) * S, (cy + 7) * S), ((cx + 18) * S, (cy + 7) * S), ((cx + 14) * S, (cy + 12) * S), ((cx - 14) * S, (cy + 12) * S)], fill=INK)


def find_context_title(lines_before: list[str], fallback: str) -> str:
    for line in reversed(lines_before[-15:]):
        m = re.match(r"^#{2,5}\s+(.+)$", line.strip())
        if m:
            return clean_text(m.group(1)).replace("\n", " ")[:78]
    return fallback


def add_header(img: Image.Image, d: ImageDraw.ImageDraw, w: int, tag: str, title: str, accent: str) -> None:
    d.rectangle([0, 0, w * S, 96 * S], fill=WHITE)
    d.rectangle([0, 0, w * S, 7 * S], fill=rgb(accent))
    d.line([(0, 96 * S), (w * S, 96 * S)], fill=BORDER, width=int(1.5 * S))
    # Pill tag
    tf = fnt(13, "bold")
    tw_, th_ = tsize(tag, tf)
    pw = tw_ + 22 * S
    d.rounded_rectangle([36 * S, 16 * S, 36 * S + pw, 42 * S], radius=7 * S, fill=rgb(accent))
    d.text((36 * S + 11 * S, 20 * S), tag, font=tf, fill=WHITE)
    # Main crisp title
    tfont = fnt(28 if len(title) <= 58 else 23, "bold")
    d.text((36 * S, 50 * S), title, font=tfont, fill=INK)


def add_footer(d: ImageDraw.ImageDraw, w: int, h: int, text: str) -> None:
    d.text((36 * S, (h - 32) * S), text, font=fnt(13, "semi"), fill=(100, 116, 139))


# ---------------------------------------------------------------------------
# 1. Sequence Diagram Renderer (ZERO overlaps, numbered lanes!)
# ---------------------------------------------------------------------------
def parse_sequence(code: str):
    actors: list[tuple[str, str]] = []
    seen: dict[str, str] = {}
    events: list[dict] = []

    def add_actor(aid: str, lbl: str | None = None):
        aid = aid.strip()
        if aid not in seen:
            clean_l = clean_text(lbl or aid)
            seen[aid] = clean_l
            actors.append((aid, clean_l))
        elif lbl and seen[aid] == aid:
            cl = clean_text(lbl)
            seen[aid] = cl
            for idx, (a, _) in enumerate(actors):
                if a == aid:
                    actors[idx] = (a, cl)

    for raw in code.splitlines():
        ln = raw.strip()
        if not ln or ln.startswith(("sequenceDiagram", "autonumber", "%%")):
            continue
        mp = re.match(r"^(?:participant|actor)\s+([A-Za-z0-9_.]+)(?:\s+as\s+(.+))?$", ln)
        if mp:
            add_actor(mp.group(1), mp.group(2))
            continue
        mn = re.match(r"^Note\s+(?:over|left of|right of)\s+([^:]+):\s*(.+)$", ln, re.I)
        if mn:
            events.append({"type": "note", "targets": [t.strip() for t in mn.group(1).split(",")], "text": clean_text(mn.group(2))})
            continue
        if re.match(r"^(?:alt|else|opt|loop|par|rect|end)\b", ln, re.I):
            mblk = re.match(r"^(alt|else|opt|loop|par)\s+(.+)$", ln, re.I)
            if mblk:
                events.append({"type": "banner", "text": clean_text(f"{mblk.group(1).upper()}: {mblk.group(2)}")})
            continue
        # Match messages strictly WITHOUT trailing '-' absorbed into actor id!
        mm = re.match(r"^([A-Za-z0-9_.]+)\s*(-->>|->>|-->|->|--x|-x|--\)|-\))\s*[+-]?([A-Za-z0-9_.]+)\s*:\s*(.*)$", ln)
        if mm:
            src, arr, dst, msg = mm.group(1), mm.group(2), mm.group(3), clean_text(mm.group(4))
            add_actor(src)
            add_actor(dst)
            events.append({"type": "msg", "src": src, "dst": dst, "dashed": arr.startswith("--"), "cross": "x" in arr, "text": msg})
    return actors, events


def render_sequence(code: str, tag: str, title: str, accent: str, out_path: str) -> None:
    actors, events = parse_sequence(code)
    if not actors:
        render_fallback_cards(code, tag, title, accent, out_path)
        return

    n = len(actors)
    col_w = 270 if n <= 4 else (240 if n == 5 else 210)
    margin_x = 90
    W = max(1240, margin_x * 2 + n * col_w)
    # Calculate exact actor centers
    xs = {aid: margin_x + col_w * i + col_w // 2 for i, (aid, _) in enumerate(actors)}

    # Dynamic vertical heights
    msg_h = 84
    note_h = 62
    banner_h = 46
    cur_y = 286
    for ev in events:
        if ev["type"] == "msg":
            cur_y += msg_h
        elif ev["type"] == "note":
            cur_y += note_h
        elif ev["type"] == "banner":
            cur_y += banner_h
    H = max(560, cur_y + 72)

    img = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(img)
    add_header(img, d, W, tag, title, accent)

    # Actor cards & lifelines
    actor_colors = {}
    for i, (aid, lbl) in enumerate(actors):
        ac_hex, pa_hex = PALETTE[i % len(PALETTE)]
        if any(k in lbl.lower() for k in ("attack", "hacker", "evil", "rogue", "malwar")):
            ac_hex, pa_hex = "#DC2626", "#FEE2E2"
        elif any(k in lbl.lower() for k in ("server", "dest", "target", "router", "gateway")) and i == n - 1:
            ac_hex, pa_hex = "#059669", "#D1FAE5"
        actor_colors[aid] = ac_hex
        cx = xs[aid]
        cw = min(col_w - 24, 224)
        draw_shadow_card(d, cx - cw // 2, 122, cx + cw // 2, 246, WHITE, rgb(ac_hex), r=14, width=2.5)
        draw_actor_icon(d, cx, 158, lbl, ac_hex, pa_hex)
        lf = fnt(16, "bold")
        wlines = wrap_lines(lbl, lf, cw - 20)[:2]
        ly = 194 if len(wlines) == 2 else 204
        for wl in wlines:
            lw, _ = tsize(wl, lf)
            d.text((cx * S - lw // 2, ly * S), wl, font=lf, fill=INK)
            ly += 20
        # Dashed vertical lifeline
        for yy in range(256, H - 58, 16):
            d.line([(cx * S, yy * S), (cx * S, min(H - 58, yy + 9) * S)], fill=BORDER, width=int(2.5 * S))

    # Draw Events in crystal-clear numbered horizontal bands
    y = 282
    step_no = 0
    for ev in events:
        if ev["type"] == "banner":
            d.rounded_rectangle([54 * S, y * S, (W - 54) * S, (y + 34) * S], radius=8 * S, fill=rgb("#E0E7FF"), outline=rgb("#6366F1"), width=int(1.5 * S))
            d.text((74 * S, (y + 8) * S), ev["text"][:100], font=fnt(15, "bold"), fill=rgb("#312E81"))
            y += banner_h
            continue
        if ev["type"] == "note":
            txs = [xs[t] for t in ev["targets"] if t in xs]
            nx = sum(txs) // len(txs) if txs else W // 2
            nf = fnt(15, "semi")
            nw_txt = min(W - 140, max(240, max(tsize(l, nf)[0] for l in wrap_lines(ev["text"], nf, W - 200)) // S + 36))
            wls = wrap_lines(ev["text"], nf, nw_txt - 24)[:2]
            bx1, bx2 = max(36, nx - nw_txt // 2), min(W - 36, nx + nw_txt // 2)
            d.rounded_rectangle([bx1 * S, y * S, bx2 * S, (y + 48) * S], radius=10 * S, fill=rgb("#FEF3C7"), outline=rgb("#D97706"), width=int(2 * S))
            ty = y + (14 if len(wls) == 1 else 6)
            for wl in wls:
                lw, _ = tsize(wl, nf)
                d.text(((bx1 + bx2) * S // 2 - lw // 2, ty * S), wl, font=nf, fill=INK)
                ty += 18
            y += note_h
            continue

        step_no += 1
        x1, x2 = xs[ev["src"]], xs[ev["dst"]]
        ac_c = rgb("#DC2626" if ev["cross"] else ("#7C3AED" if ev["dashed"] else actor_colors.get(ev["src"], accent)))
        ay = y + 48

        # Soft alternating lane backdrop for effortless reading
        if step_no % 2 == 1:
            d.rounded_rectangle([36 * S, (y + 2) * S, (W - 36) * S, (y + 74) * S], radius=10 * S, fill=rgb("#EDF2F7"))

        # Numbered circle on far left
        d.ellipse([48 * S, (y + 22) * S, 80 * S, (y + 54) * S], fill=ac_c)
        sn = str(step_no)
        sf = fnt(15, "bold")
        snw, snh = tsize(sn, sf)
        d.text((64 * S - snw // 2, (y + 38) * S - snh // 2 - 2 * S), sn, font=sf, fill=WHITE)

        if x1 == x2:
            # Self-loop message
            d.rounded_rectangle([x1 * S, (y + 34) * S, (x1 + 52) * S, (y + 62) * S], radius=8 * S, outline=ac_c, width=int(3 * S))
            draw_arrow(d, x1 + 4, y + 62, x1 + 2, y + 62, ac_c, width=3, head=9)
            mx = x1 + 60
        else:
            draw_arrow(d, x1, ay, x2, ay, ac_c, dashed=ev["dashed"], width=3.6, head=12)
            mx = (x1 + x2) // 2

        # Label in crisp white halo pill ABOVE arrow (guaranteed ZERO overlap!)
        mf = fnt(16, "semi")
        max_lbl_w = max(240, abs(x2 - x1) + 120) if x1 != x2 else 360
        wls = wrap_lines(ev["text"], mf, min(max_lbl_w, W - 220))[:2]
        line_w = max((tsize(w, mf)[0] // S for w in wls), default=80)
        bh = 24 if len(wls) == 1 else 42
        px1 = max(92, min(W - line_w - 60, mx - line_w // 2 - 12))
        px2 = px1 + line_w + 24
        py1 = ay - bh - 8
        py2 = ay - 6
        d.rounded_rectangle([px1 * S, py1 * S, px2 * S, py2 * S], radius=7 * S, fill=WHITE, outline=ac_c, width=int(1.6 * S))
        ty = py1 + (3 if len(wls) == 1 else 2)
        for wl in wls:
            lw, _ = tsize(wl, mf)
            d.text(((px1 + px2) * S // 2 - lw // 2, ty * S), wl, font=mf, fill=INK)
            ty += 19

        y += msg_h

    add_footer(d, W, H, "CEH v13 Clean Visual Guide  |  Solid arrow = request/action   |   Dashed arrow = reply/response")
    img.resize((W, H), Image.Resampling.LANCZOS).save(out_path, "PNG", optimize=True)


# ---------------------------------------------------------------------------
# 2. Flowchart / State Diagram Renderer (Auto-layered, ZERO clipping!)
# ---------------------------------------------------------------------------
def parse_graph(code: str):
    lines = [l.strip() for l in code.splitlines() if l.strip() and not l.strip().startswith("%%")]
    first = lines[0] if lines else "flowchart TD"
    horizontal = bool(re.search(r"\b(LR|RL)\b", first))

    nodes: dict[str, str] = {}
    edges: list[tuple[str, str, str]] = []
    node_re_shapes = [
        r'([A-Za-z0-9_.-]+)\[\("?(.*?)"?\)\]',
        r'([A-Za-z0-9_.-]+)\(\("?(.*?)"?\)\)',
        r'([A-Za-z0-9_.-]+)\{\{"?(.*?)"?\}\}',
        r'([A-Za-z0-9_.-]+)\{"?(.*?)"?\}',
        r'([A-Za-z0-9_.-]+)\["?(.*?)"?\]',
        r'([A-Za-z0-9_.-]+)\("?(.*?)"?\)',
    ]

    def register_node(tok: str) -> str:
        tok = tok.strip()
        if not tok:
            return ""
        # Handle subgraph/inline shapes
        for pat in node_re_shapes:
            m = re.match(f"^{pat}$", tok)
            if m:
                nid, lbl = m.group(1), clean_text(m.group(2))
                if nid not in nodes or len(lbl) > len(nodes[nid]):
                    nodes[nid] = lbl or nid
                return nid
        # Bare node id
        m2 = re.match(r"^([A-Za-z0-9_.-]+)$", tok)
        if m2:
            nid = m2.group(1)
            if nid not in nodes:
                nodes[nid] = nid
            return nid
        # State diagram [*]
        if tok == "[*]":
            nid = "START_END"
            nodes.setdefault(nid, "Start / End")
            return nid
        return ""

    for ln in lines[1:]:
        if ln.startswith(("style ", "classDef ", "class ", "subgraph ", "end", "linkStyle ", "direction ")):
            continue
        # State diagram transition: A --> B : label
        ms = re.match(r"^(\[\*\]|[A-Za-z0-9_.-]+)\s*-->\s*(\[\*\]|[A-Za-z0-9_.-]+)\s*:\s*(.+)$", ln)
        if ms and "flowchart" not in first and "graph" not in first:
            a, b, lbl = register_node(ms.group(1)), register_node(ms.group(2)), clean_text(ms.group(3))
            if a and b:
                edges.append((a, b, lbl))
            continue

        # Handle chained edges like A --> B --> C (with optional |label| or -- label -->)
        parts = re.split(r"\s*(-->|--\|[^|]*\|-->|-\.->|==>|<-->|---|-->\|[^|]*\||--[^-\n]+-->|-.[^.\n]+.->)\s*", ln)
        if len(parts) >= 3:
            # Simpler safe tokenizer for edges
            pos = 0
            edge_pat = re.compile(r"\s*(-->\s*\|([^|]*)\||--\s*\"?([^-\n\"]+)\"?\s*-->|<-->|-->|-\.->|==>|---)\s*")
            tokens = []
            last = 0
            for em in edge_pat.finditer(ln):
                tokens.append(("node", ln[last:em.start()].strip()))
                lbl = (em.group(2) or em.group(3) or "").strip()
                tokens.append(("edge", clean_text(lbl)))
                last = em.end()
            tokens.append(("node", ln[last:].strip()))
            for i in range(0, len(tokens) - 2, 2):
                a_raw, e_lbl, b_raw = tokens[i][1], tokens[i + 1][1], tokens[i + 2][1]
                # Support & fanout (e.g. A & B --> C)
                a_list = [register_node(x) for x in a_raw.split("&")] if "&" in a_raw and "[" not in a_raw else [register_node(a_raw)]
                b_list = [register_node(x) for x in b_raw.split("&")] if "&" in b_raw and "[" not in b_raw else [register_node(b_raw)]
                for a in a_list:
                    for b in b_list:
                        if a and b:
                            edges.append((a, b, e_lbl))
        else:
            # Standalone node definition
            register_node(ln)

    return horizontal, nodes, edges


def assign_layers(nodes: dict[str, str], edges: list[tuple[str, str, str]]) -> dict[int, list[str]]:
    if not nodes:
        return {}
    indeg = {n: 0 for n in nodes}
    adj = defaultdict(list)
    for a, b, _ in edges:
        if a in nodes and b in nodes and a != b:
            adj[a].append(b)
            indeg[b] += 1

    # Longest-path-ish BFS handling cycles gracefully
    roots = [n for n, deg in indeg.items() if deg == 0] or [next(iter(nodes))]
    layer = {n: 0 for n in nodes}
    visited_cnt = defaultdict(int)
    q = deque(roots)
    while q:
        u = q.popleft()
        for v in adj[u]:
            if visited_cnt[v] > len(nodes) * 2:
                continue
            if layer[v] < layer[u] + 1 and layer[u] + 1 < 10:
                layer[v] = layer[u] + 1
                visited_cnt[v] += 1
                q.append(v)

    grouped: dict[int, list[str]] = defaultdict(list)
    for n in nodes:
        grouped[layer[n]].append(n)
    return dict(sorted(grouped.items()))


def render_flowchart(code: str, tag: str, title: str, accent: str, out_path: str) -> None:
    horiz, nodes, edges = parse_graph(code)
    if not nodes:
        render_fallback_cards(code, tag, title, accent, out_path)
        return

    layers = assign_layers(nodes, edges)
    n_layers = len(layers)
    max_per_layer = max(len(v) for v in layers.values())

    # Wrap & measure each node crisply
    nf = fnt(16, "bold")
    box_w = 420 if max_per_layer == 1 else (270 if (not horiz and max_per_layer <= 4) else (224 if max_per_layer <= 5 else 200))
    node_wrap = {}
    node_h = {}
    for nid, lbl in nodes.items():
        wls = wrap_lines(lbl, nf, box_w - 34)
        node_wrap[nid] = wls[:5]
        node_h[nid] = max(58, 24 + len(node_wrap[nid]) * 22)

    gap_x = 58 if horiz else 36
    gap_y = 32 if horiz else (42 if max_per_layer == 1 else 62)
    pad_x = 60
    top_y = 132

    if horiz and max_per_layer <= 4 and n_layers <= 6:
        col_w = box_w
        W = max(1240, pad_x * 2 + n_layers * col_w + (n_layers - 1) * gap_x)
        max_col_h = max(sum(node_h[nid] for nid in v) + gap_y * (len(v) - 1) for v in layers.values())
        H = max(460, top_y + max_col_h + 90)
        coords = {}
        for li, (_, nlist) in enumerate(layers.items()):
            cx = pad_x + li * (col_w + gap_x) + col_w // 2
            tot_h = sum(node_h[nid] for nid in nlist) + gap_y * (len(nlist) - 1)
            cy = top_y + (H - top_y - 62 - tot_h) // 2
            for nid in nlist:
                coords[nid] = (cx, cy, cx - col_w // 2, cy, cx + col_w // 2, cy + node_h[nid])
                cy += node_h[nid] + gap_y
    else:
        # Clean top-to-bottom layered layout (also wrap wide rows > 5 nodes!)
        effective_rows: list[list[str]] = []
        for _, nlist in layers.items():
            for i in range(0, len(nlist), 5):
                effective_rows.append(nlist[i:i + 5])
        max_row_n = max(len(r) for r in effective_rows)
        W = max(1240, pad_x * 2 + max_row_n * box_w + (max_row_n - 1) * gap_x)
        row_hs = [max(node_h[nid] for nid in r) for r in effective_rows]
        H = max(460, top_y + sum(row_hs) + gap_y * (len(effective_rows) - 1) + 96)
        coords = {}
        cy = top_y
        for ri, r in enumerate(effective_rows):
            rw = len(r) * box_w + (len(r) - 1) * gap_x
            rx = (W - rw) // 2
            rh = row_hs[ri]
            for nid in r:
                nh = node_h[nid]
                ny = cy + (rh - nh) // 2
                coords[nid] = (rx + box_w // 2, ny, rx, ny, rx + box_w, ny + nh)
                rx += box_w + gap_x
            cy += rh + gap_y
        horiz = False

    img = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(img)
    add_header(img, d, W, tag, title, accent)

    # Determine layer index color map
    nid_layer = {}
    for li, (_, nlist) in enumerate(layers.items()):
        for nid in nlist:
            nid_layer[nid] = li

    # Draw edges FIRST (behind cards so arrows meet borders cleanly!)
    ef = fnt(13, "bold")
    edge_labels = []
    for a, b, elbl in edges:
        if a not in coords or b not in coords or a == b:
            continue
        _, _, ax1, ay1, ax2, ay2 = coords[a]
        _, _, bx1, by1, bx2, by2 = coords[b]
        acx, acy = (ax1 + ax2) // 2, (ay1 + ay2) // 2
        bcx, bcy = (bx1 + bx2) // 2, (by1 + by2) // 2
        col = rgb(PALETTE[nid_layer.get(a, 0) % len(PALETTE)][0])
        if horiz and bx1 >= ax2 - 4:
            draw_arrow(d, ax2 + 2, acy, bx1 - 2, bcy, col, width=3.2, head=10)
            if elbl:
                edge_labels.append(((ax2 + bx1) // 2, (acy + bcy) // 2, elbl, col))
        elif by1 >= ay2 - 4:
            draw_arrow(d, acx, ay2 + 2, bcx, by1 - 2, col, width=3.0, head=10)
            if elbl:
                edge_labels.append(((acx + bcx) // 2, (ay2 + by1) // 2, elbl, col))
        else:
            # Side-to-side or back edge (clean gentle arc)
            if acx < bcx:
                draw_arrow(d, ax2 + 2, acy, bx1 - 2, bcy, col, dashed=True, width=2.4, head=9)
            else:
                draw_arrow(d, ax1 - 2, acy, bx2 + 2, bcy, col, dashed=True, width=2.4, head=9)
            if elbl:
                edge_labels.append(((acx + bcx) // 2, (acy + bcy) // 2, elbl, col))

    # Draw crisp white elevated node cards
    for nid, lbl in nodes.items():
        _, _, x1, y1, x2, y2 = coords[nid]
        ac_hex, pa_hex = PALETTE[nid_layer.get(nid, 0) % len(PALETTE)]
        if re.search(r"\b(attack|exploit|malware|drop|fail|block|risk|vuln|poison|flood|bad|unsafe|wrong)\b", lbl, re.I):
            ac_hex, pa_hex = "#DC2626", "#FEE2E2"
        elif re.search(r"\b(fix|safe|defend|protect|verify|patch|allow|ok|pass|complete|remediat|mitigat)\b", lbl, re.I):
            ac_hex, pa_hex = "#059669", "#D1FAE5"

        draw_shadow_card(d, x1, y1, x2, y2, WHITE, rgb(ac_hex), r=12, width=2.4)
        # Bold colored left accent strip
        d.rounded_rectangle([x1 * S, y1 * S, (x1 + 9) * S, y2 * S], radius=4 * S, fill=rgb(ac_hex))

        wls = node_wrap[nid]
        total_th = len(wls) * 22
        ty = y1 + (y2 - y1 - total_th) // 2 + 2
        for wl in wls:
            lw, _ = tsize(wl, nf)
            d.text((((x1 + 9 + x2) * S) // 2 - lw // 2, ty * S), wl, font=nf, fill=INK)
            ty += 22

    # Edge labels drawn ON TOP inside clean opaque white pills
    for lx, ly, elbl, col in edge_labels:
        short = elbl[:26]
        lw, lh = tsize(short, ef)
        pw = lw // S + 14
        ph = 22
        d.rounded_rectangle([(lx - pw // 2) * S, (ly - ph // 2) * S, (lx + pw // 2) * S, (ly + ph // 2) * S], radius=6 * S, fill=WHITE, outline=col, width=int(1.4 * S))
        d.text((lx * S - lw // 2, (ly - 9) * S), short, font=ef, fill=INK)

    add_footer(d, W, H, "CEH v13 Clean Visual Guide  |  High-Contrast Editorial Flowchart")
    img.resize((W, H), Image.Resampling.LANCZOS).save(out_path, "PNG", optimize=True)


# ---------------------------------------------------------------------------
# 3. XY Bar Chart Renderer (Module 16 Wi-Fi 2.4 GHz Channels!)
# ---------------------------------------------------------------------------
def render_xychart(code: str, tag: str, title: str, accent: str, out_path: str) -> None:
    m_t = re.search(r'title\s+"([^"]+)"', code)
    chart_title = clean_text(m_t.group(1)) if m_t else title
    m_x = re.search(r'x-axis(?:\s+"[^"]*")?\s+\[([^\]]+)\]', code)
    m_y = re.search(r'y-axis(?:\s+"[^"]*")?\s+([\d.]+)\s*-->\s*([\d.]+)', code)
    m_b = re.search(r"bar\s+\[([^\]]+)\]", code)
    labels = [clean_text(x.strip().strip('"')) for x in m_x.group(1).split(",")] if m_x else ["Ch 1", "Ch 6", "Ch 11"]
    vals = [float(x.strip()) for x in m_b.group(1).split(",")] if m_b else [1, 1, 1]
    if len(vals) != len(labels):
        render_fallback_cards(code, tag, title, accent, out_path)
        return

    min_v = float(m_y.group(1)) if m_y else 0.0
    max_v = float(m_y.group(2)) if m_y else (max(vals) or 1.0)
    span_v = max(1.0, max_v - min_v)

    W, H = 1320, 680
    img = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(img)
    add_header(img, d, W, tag, chart_title, accent)

    draw_shadow_card(d, 70, 140, W - 70, H - 78, WHITE, BORDER, r=16, width=2)
    gx1, gy1, gx2, gy2 = 160, 210, W - 130, H - 155
    for i in range(5):
        v = min_v + span_v * i / 4
        yy = gy2 - (gy2 - gy1) * i / 4
        d.line([(gx1 * S, yy * S), (gx2 * S, yy * S)], fill=rgb("#E2E8F0"), width=int(1.5 * S))
        d.text((82 * S, (yy - 10) * S), f"{v:.0f}", font=fnt(14, "semi"), fill=MUTED)

    n = len(labels)
    slot = (gx2 - gx1) / max(1, n)
    bw = min(92, slot * 0.56)
    for i, (lbl, val) in enumerate(zip(labels, vals)):
        cx = gx1 + slot * i + slot / 2
        frac = max(0.05, min(1.0, (val - min_v) / span_v))
        bh = (gy2 - gy1) * frac
        is_key = lbl.strip() in ("1", "6", "11", "Ch 1", "Ch 6", "Ch 11")
        col = rgb("#059669" if is_key else "#64748B")
        d.rounded_rectangle([(cx - bw / 2) * S, (gy2 - bh) * S, (cx + bw / 2) * S, gy2 * S], radius=10 * S, fill=col)
        vtxt = f"{val:.0f} MHz" if val >= 2000 else f"{val:.0f}"
        vw, _ = tsize(vtxt, fnt(15, "bold"))
        d.text((cx * S - vw // 2, (gy2 - bh - 26) * S), vtxt, font=fnt(15, "bold"), fill=col)
        lw, _ = tsize(lbl, fnt(16, "bold"))
        d.text((cx * S - lw // 2, (gy2 + 12) * S), lbl, font=fnt(16, "bold"), fill=INK)
        tag2 = "Non-Overlapping" if is_key else "Overlaps!"
        t2w, _ = tsize(tag2, fnt(12, "bold"))
        d.text((cx * S - t2w // 2, (gy2 + 34) * S), tag2, font=fnt(12, "bold"), fill=col)

    add_footer(d, W, H, "CEH v13 Clean Visual Guide  |  Emerald = Non-overlapping channels (1, 6, 11)   |   Gray = Overlapping")
    img.resize((W, H), Image.Resampling.LANCZOS).save(out_path, "PNG", optimize=True)


def render_fallback_cards(code: str, tag: str, title: str, accent: str, out_path: str) -> None:
    items = [clean_text(l) for l in code.splitlines() if clean_text(l)][:12]
    W, H = 1280, max(440, 180 + len(items) * 44)
    img = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(img)
    add_header(img, d, W, tag, title, accent)
    y = 132
    for i, it in enumerate(items, 1):
        draw_shadow_card(d, 56, y, W - 56, y + 36, WHITE, BORDER, r=8, width=1.5)
        d.text((78 * S, (y + 8) * S), f"{i}. {it[:110]}", font=fnt(16, "semi"), fill=INK)
        y += 44
    add_footer(d, W, H, "CEH v13 Clean Visual Guide")
    img.resize((W, H), Image.Resampling.LANCZOS).save(out_path, "PNG", optimize=True)


# ---------------------------------------------------------------------------
# Process all Markdown files inside CEHv13/
# ---------------------------------------------------------------------------
def main() -> None:
    md_files: list[str] = []
    for root, dirs, files in os.walk(BASE_DIR):
        dirs.sort()
        for f in sorted(files):
            if f.endswith(".md"):
                md_files.append(os.path.join(root, f))

    total_replaced = 0
    for md_path in md_files:
        rel_from_ceh = os.path.relpath(md_path, BASE_DIR)
        is_root_ceh = os.sep not in rel_from_ceh
        if is_root_ceh:
            prefix = "master" if "MASTER" in rel_from_ceh else ("exam" if "EXAM" in rel_from_ceh else "hub")
            tag = "CEH v13  |  MASTER GUIDE"
            accent = "#4F46E5"
            img_rel_dir = "./images/concepts"
        else:
            mnum = re.search(r"Module\s+(\d+)", rel_from_ceh)
            num_s = mnum.group(1) if mnum else "00"
            prefix = f"m{num_s}"
            tag = f"CEH v13  |  MODULE {num_s}"
            accent = PHASE_ACCENT.get(f"M{num_s}", "#0284C7")
            img_rel_dir = "../images/concepts"

        text = open(md_path, encoding="utf-8").read()
        if "```mermaid" not in text:
            continue

        # Find and replace each mermaid block cleanly keeping context headings
        pattern = re.compile(r"```mermaid\s*(.*?)```", re.S)
        matches = list(pattern.finditer(text))
        parts: list[str] = []
        last = 0
        for idx, m in enumerate(matches, 1):
            code = m.group(1)
            lines_before = text[:m.start()].splitlines()
            ctx_title = find_context_title(lines_before, f"Diagram {idx}")
            slug = re.sub(r"[^a-z0-9]+", "_", ctx_title.lower()).strip("_")[:32] or f"fig{idx}"
            fname = f"{prefix}_d{idx:02d}_{slug}.png"
            out_path = os.path.join(OUT_DIR, fname)

            kind = code.strip().splitlines()[0].split()[0] if code.strip() else "flowchart"
            if kind == "sequenceDiagram":
                render_sequence(code, tag, ctx_title, accent, out_path)
            elif kind == "xychart-beta":
                render_xychart(code, tag, ctx_title, accent, out_path)
            else:
                render_flowchart(code, tag, ctx_title, accent, out_path)

            parts.append(text[last:m.start()])
            parts.append(f"![{ctx_title}]({img_rel_dir}/{fname})")
            last = m.end()
            total_replaced += 1

        parts.append(text[last:])
        new_text = "".join(parts)
        with open(md_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(new_text)
        print(f"[OK] {rel_from_ceh:<50} -> replaced {len(matches):2d} diagrams")

    print(f"\nDONE! Generated & replaced {total_replaced} crisp PNG diagrams in {OUT_DIR}")


if __name__ == "__main__":
    main()
