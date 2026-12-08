#!/usr/bin/env python3
"""Generate 7 clean, print-ready SVG figures for
The "Pro Enough" Guide to Wardrobe, Fit & Personal Hygiene.

Uses Python standard library only.

Run:
    python3 figures/make_figures.py
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
BLUE_BG = "#eff6ff"
GREEN = "#16a34a"
GREEN_BG = "#f0fdf4"
RED = "#dc2626"
RED_BG = "#fef2f2"
AMBER = "#d97706"
AMBER_BG = "#fffbeb"
TEAL = "#0d9488"
TEAL_BG = "#f0fdfa"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .mono {{ font-family: {MONO}; }}\n"
        f"      .title {{ font-size: 15px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sub {{ font-size: 11.5px; font-weight: 600; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sm {{ font-size: 10.5px; fill: {SLATE}; }}\n"
        f"      .xs {{ font-size: 9.5px; fill: {MUTED}; }}\n"
        f"      .hdr {{ font-size: 11px; font-weight: 700; fill: #ffffff; }}\n"
        f"    </style>\n"
        f'    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowSlate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{SLATE}"/>\n'
        f"    </marker>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" rx="8" stroke="{BORDER}" stroke-width="1"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def fig01_presentation_pyramid() -> str:
    """6-tier Presentation Priority Pyramid."""
    w, h = 800, 440
    p: list[str] = []
    p.append(f'<text x="28" y="34" class="title">The Presentation Priority Pyramid</text>')
    p.append(
        f'<text x="28" y="54" class="sm">Fix lower tiers before spending a dollar on higher ones. '
        f'A clean, well-fitting $20 shirt beats a wrinkled $300 designer shirt every time.</text>'
    )

    # Pyramid geometry on left (center x=220, top y=76, bottom y=394, 6 tiers of height 53)
    cx = 220
    top_y = 78
    tier_h = 52
    # Tiers from top (6) down to bottom (1)
    tiers = [
        ("6", "Brand & Trends", "Lowest impact per dollar; never rescues bad fit", "#94a3b8", "#f1f5f9", "#475569"),
        ("5", "Fabric & Texture", "Natural fibers, drape, breathability, durability", AMBER, AMBER_BG, "#92400e"),
        ("4", "Proportion & Color", "Rule of thirds + cohesive neutral palette", TEAL, TEAL_BG, "#115e59"),
        ("3", "Clean & Pressed Condition", "No stains, pilling, wrinkles, or scuffed shoes", "#0284c7", "#f0f9ff", "#075985"),
        ("2", "Fit & Silhouette", "Shoulders, sleeves, rise, hem — beats any logo", BLUE, BLUE_BG, "#1e40af"),
        ("1", "Personal Hygiene & Grooming", "Non-negotiable base: teeth, skin, odor, nails, hair", GREEN, GREEN_BG, "#166534"),
    ]

    max_half_w = 186
    min_half_w = 24
    n = len(tiers)

    for i, (num, title, desc, stroke_c, fill_c, txt_c) in enumerate(tiers):
        y0 = top_y + i * tier_h
        y1 = y0 + tier_h - 4
        # half-widths interpolate linearly from top (i=0) to bottom (i=n)
        hw_top = min_half_w + (max_half_w - min_half_w) * (i / n)
        hw_bot = min_half_w + (max_half_w - min_half_w) * ((i + 1) / n)
        if i == 0:
            hw_top = 8
        pts = (
            f"{cx - hw_top:.1f},{y0} {cx + hw_top:.1f},{y0} "
            f"{cx + hw_bot:.1f},{y1} {cx - hw_bot:.1f},{y1}"
        )
        p.append(
            f'<polygon points="{pts}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="2" stroke-linejoin="round"/>'
        )
        mid_y = (y0 + y1) / 2
        # Put tier number inside pyramid
        p.append(
            f'<text x="{cx}" y="{mid_y + 4:.1f}" text-anchor="middle" font-size="12" '
            f'font-weight="700" fill="{txt_c}">Tier {num}</text>'
        )

        # Horizontal connector line to callout card on right
        edge_x = cx + (hw_top + hw_bot) / 2 + 4
        card_x = 432
        p.append(
            f'<line x1="{edge_x:.1f}" y1="{mid_y:.1f}" x2="{card_x - 6}" y2="{mid_y:.1f}" '
            f'stroke="{stroke_c}" stroke-width="1.5" stroke-dasharray="4,3"/>'
        )
        p.append(f'<circle cx="{card_x - 6}" cy="{mid_y:.1f}" r="3" fill="{stroke_c}"/>')

        # Right callout box
        p.append(
            f'<rect x="{card_x}" y="{y0 + 1}" width="340" height="{tier_h - 6}" rx="6" '
            f'fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>'
        )
        p.append(
            f'<rect x="{card_x}" y="{y0 + 1}" width="5" height="{tier_h - 6}" rx="2" fill="{stroke_c}"/>'
        )
        p.append(
            f'<text x="{card_x + 15}" y="{y0 + 18}" font-size="11.5" font-weight="700" fill="{INK}">'
            f'{escape(num + ". " + title)}</text>'
        )
        p.append(
            f'<text x="{card_x + 15}" y="{y0 + 35}" class="sm">{escape(desc)}</text>'
        )

    # Bottom caption band
    p.append(
        f'<rect x="28" y="402" width="744" height="24" rx="5" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1"/>'
    )
    p.append(
        f'<text x="400" y="418" text-anchor="middle" font-size="10.5" font-weight="600" fill="#166534">'
        f'80% of looking put-together comes from Tiers 1-3 — and they cost the least money.</text>'
    )
    return svg_wrap(w, h, "\n  ".join(p))


def fig02_daily_hygiene_timeline() -> str:
    """Morning, Evening, Weekly, and Quarterly/6-Month Hygiene Cadence."""
    w, h = 800, 395
    p: list[str] = []
    p.append(f'<text x="28" y="32" class="title">The Complete Personal Hygiene Cadence</text>')
    p.append(
        f'<text x="28" y="51" class="sm">Short, repeatable loops beat heroic weekend catch-up sessions. '
        f'Anchor each block to an existing daily cue.</text>'
    )

    cards = [
        (
            28, 70, 362, 144, BLUE, BLUE_BG, "#1e40af",
            "MORNING LOOP (8-10 MIN)",
            [
                "Brush 2 min with fluoride toothpaste (45 deg to gums)",
                "Gentle lukewarm facial cleanse (or water rinse if dry)",
                "Apply fragrance-free moisturizer onto damp skin",
                "Broad-spectrum SPF 30+ sunscreen (face, neck, ears)",
                "Quick hair/lint/collar check before leaving",
            ],
        ),
        (
            410, 70, 362, 144, GREEN, GREEN_BG, "#166534",
            "EVENING LOOP (5-7 MIN)",
            [
                "Floss once daily (C-shape, no snapping) + tongue clean",
                "Brush 2 min with fluoride paste; spit, do not rinse",
                "Shower / targeted wash of underarms, groin, and feet",
                "Apply antiperspirant to clean, completely dry underarms",
                "Wash off daily SPF/grime; apply night moisturizer",
            ],
        ),
        (
            28, 232, 362, 138, AMBER, AMBER_BG, "#92400e",
            "WEEKLY RESET (15-20 MIN)",
            [
                "Swap pillowcase (weekly) & bath towel (every 3-4 uses)",
                "Trim & file fingernails; check toenails every 2-3 weeks",
                "Wash gym clothes & worn basics cold; air-dry knits",
                "Brush/wipe shoes; check collars, cuffs & loose buttons",
            ],
        ),
        (
            410, 232, 362, 138, SLATE, LIGHT_BG, INK,
            "MONTHLY TO 6-MONTH MAINTENANCE",
            [
                "Every 4-8 weeks: haircut / neckline & brow tidy",
                "Every 3-4 months: replace toothbrush or brush head (ADA)",
                "Every 6 months: dental checkup & professional cleaning",
                "Seasonally: check SPF expiration & deep-clean insoles",
            ],
        ),
    ]

    for x, y, cw, ch, accent, bg, hdr_fg, heading, items in cards:
        p.append(
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="#ffffff" '
            f'stroke="{BORDER}" stroke-width="1.2"/>'
        )
        p.append(
            f'<rect x="{x}" y="{y}" width="{cw}" height="28" rx="8" fill="{bg}"/>'
        )
        p.append(
            f'<rect x="{x}" y="{y + 20}" width="{cw}" height="8" fill="{bg}"/>'
        )
        p.append(
            f'<line x1="{x}" y1="{y + 28}" x2="{x + cw}" y2="{y + 28}" stroke="{accent}" stroke-width="1.5"/>'
        )
        p.append(
            f'<text x="{x + 14}" y="{y + 19}" font-size="11" font-weight="700" fill="{hdr_fg}">'
            f'{escape(heading)}</text>'
        )
        iy = y + 48
        for item in items:
            p.append(f'<circle cx="{x + 16}" cy="{iy - 3.5}" r="2.5" fill="{accent}"/>')
            p.append(f'<text x="{x + 26}" y="{iy}" class="sm">{escape(item)}</text>')
            iy += 20

    return svg_wrap(w, h, "\n  ".join(p))


def fig03_fit_checkpoints() -> str:
    """Six Universal Garment Fit Checkpoints Diagram."""
    w, h = 840, 470
    p: list[str] = []
    p.append(f'<text x="24" y="32" class="title">The Six Universal Garment Fit Checkpoints</text>')
    p.append(
        f'<text x="24" y="51" class="sm">Check these six landmarks on every shirt, jacket, dress, or pair of trousers '
        f'before you buy. Shoulders (#2) are non-negotiable.</text>'
    )

    # Draw clean minimalist tailored silhouette in center (cx=420)
    cx = 420
    # Head circle (subtle outline)
    p.append(f'<circle cx="{cx}" cy="96" r="20" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.5"/>')
    # Collar / neck
    p.append(f'<path d="M {cx-14} 118 L {cx} 134 L {cx+14} 118" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    # Shirt / Jacket torso & sleeves
    torso_path = (
        f"M {cx-14} 118 L {cx-54} 126 L {cx-78} 252 L {cx-58} 256 L {cx-44} 170 "
        f"L {cx-40} 266 L {cx+40} 266 L {cx+44} 170 L {cx+58} 256 L {cx+78} 252 "
        f"L {cx+54} 126 L {cx+14} 118 Z"
    )
    p.append(f'<path d="{torso_path}" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.8" stroke-linejoin="round"/>')
    # Center placket line
    p.append(f'<line x1="{cx}" y1="134" x2="{cx}" y2="266" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3,3"/>')
    # Shoulder seam markers
    p.append(f'<line x1="{cx-54}" y1="126" x2="{cx-48}" y2="152" stroke="{RED}" stroke-width="2.5"/>')
    p.append(f'<line x1="{cx+54}" y1="126" x2="{cx+48}" y2="152" stroke="{RED}" stroke-width="2.5"/>')

    # Waistband & Trousers
    p.append(f'<rect x="{cx-40}" y="266" width="80" height="12" fill="#e2e8f0" stroke="{SLATE}" stroke-width="1.5"/>')
    pants_path = (
        f"M {cx-40} 278 L {cx-42} 418 L {cx-12} 418 L {cx} 322 "
        f"L {cx+12} 418 L {cx+42} 418 L {cx+40} 278 Z"
    )
    p.append(f'<path d="{pants_path}" fill="{LIGHT_BG}" stroke="{SLATE}" stroke-width="1.8" stroke-linejoin="round"/>')
    # Subtle shoe outlines
    p.append(f'<path d="M {cx-42} 418 Q {cx-48} 434 {cx-18} 434 L {cx-12} 418 Z" fill="#cbd5e1" stroke="{SLATE}" stroke-width="1.2"/>')
    p.append(f'<path d="M {cx+42} 418 Q {cx+48} 434 {cx+18} 434 L {cx+12} 418 Z" fill="#cbd5e1" stroke="{SLATE}" stroke-width="1.2"/>')

    # Checkpoint callouts: (box_x, box_y, bw, bh, dot_x, dot_y, accent, title, line1, line2)
    callouts = [
        # Left column
        (
            20, 88, 272, 84, cx - 10, 126, BLUE,
            "1. Collar & Neckline",
            "1-2 fingers fit easily when buttoned.",
            "Lies flat with zero gapping or choking.",
        ),
        (
            20, 206, 272, 84, cx - 38, 206, TEAL,
            "3. Torso Drape & Ease",
            "Skims torso with 1-2 in pinchable ease.",
            "Buttons never pull into an X when seated.",
        ),
        (
            20, 326, 272, 88, cx - 36, 266, AMBER,
            "5. Garment Hem Length",
            "Untucked shirts hit mid-fly / upper hip.",
            "Tucked shirts stay put when arms raise.",
        ),
        # Right column
        (
            548, 88, 272, 84, cx + 53, 130, RED,
            "2. Shoulder Seam (Key Check)",
            "Seam sits on outer corner shoulder bone.",
            "Drooping or pinching is costly to alter.",
        ),
        (
            548, 206, 272, 84, cx + 68, 252, BLUE,
            "4. Sleeve & Wrist Bone",
            "Shirt cuff hits wrist bone (thumb base).",
            "Jacket sleeve ends ~0.5 in higher.",
        ),
        (
            548, 326, 272, 88, cx + 30, 414, GREEN,
            "6. Rise & Trouser / Skirt Break",
            "Waist stays up cleanly without pinching.",
            "Hem kisses shoe top (no/slight break).",
        ),
    ]

    for bx, by, bw, bh, dx, dy, accent, title, l1, l2 in callouts:
        is_left = bx < cx
        anchor_x = bx + bw if is_left else bx
        anchor_y = by + bh / 2
        # Leader line
        mid_x = anchor_x + 24 if is_left else anchor_x - 24
        p.append(
            f'<polyline points="{anchor_x},{anchor_y:.1f} {mid_x},{anchor_y:.1f} {dx},{dy}" '
            f'fill="none" stroke="{accent}" stroke-width="1.5"/>'
        )
        p.append(f'<circle cx="{dx}" cy="{dy}" r="4.5" fill="{accent}" stroke="#ffffff" stroke-width="1.5"/>')

        # Card
        p.append(
            f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" '
            f'fill="#ffffff" stroke="{BORDER}" stroke-width="1.2"/>'
        )
        p.append(f'<rect x="{bx}" y="{by}" width="5" height="{bh}" rx="2" fill="{accent}"/>')
        p.append(
            f'<text x="{bx + 14}" y="{by + 22}" font-size="11" font-weight="700" fill="{accent}">'
            f'{escape(title)}</text>'
        )
        p.append(f'<text x="{bx + 14}" y="{by + 44}" class="sm">{escape(l1)}</text>')
        p.append(f'<text x="{bx + 14}" y="{by + 62}" class="sm">{escape(l2)}</text>')

    return svg_wrap(w, h, "\n  ".join(p))


def fig04_rule_of_thirds_proportion() -> str:
    """50/50 Split vs. 1/3-2/3 Rule of Thirds Proportion Comparison."""
    w, h = 780, 428
    p: list[str] = []
    p.append(f'<text x="28" y="32" class="title">Proportion &amp; the Rule of Thirds</text>')
    p.append(
        f'<text x="28" y="51" class="sm">Visual balance works across every height and body type: '
        f'break your outfit near 1/3 - 2/3 instead of cutting yourself exactly in half.</text>'
    )

    # Panel A: 50/50 split (left)
    p.append(f'<rect x="28" y="68" width="352" height="270" rx="8" fill="{RED_BG}" stroke="{RED}" stroke-width="1.2"/>')
    p.append(f'<text x="44" y="92" font-size="12" font-weight="700" fill="{RED}">50 / 50 Equal Split (Boxy &amp; Static)</text>')

    # Abstract body column in Panel A: top y=116, bottom y=312 (total height 196)
    ax = 114
    top_y, total_h = 116, 196
    # 50% top block (98px), 50% bottom block (98px)
    p.append(f'<rect x="{ax}" y="{top_y}" width="84" height="98" rx="6" fill="#fca5a5" stroke="{RED}" stroke-width="1.5"/>')
    p.append(f'<text x="{ax + 42}" y="{top_y + 53}" text-anchor="middle" font-size="12" font-weight="700" fill="#7f1d1d">1/2 Top</text>')
    p.append(f'<rect x="{ax + 4}" y="{top_y + 98}" width="76" height="98" rx="4" fill="#cbd5e1" stroke="{SLATE}" stroke-width="1.5"/>')
    p.append(f'<text x="{ax + 42}" y="{top_y + 151}" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">1/2 Bottom</text>')
    # Midline cut indicator
    p.append(f'<line x1="{ax - 22}" y1="{top_y + 98}" x2="{ax + 106}" y2="{top_y + 98}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    p.append(f'<text x="{ax + 112}" y="{top_y + 102}" font-size="10" font-weight="700" fill="{RED}">50% cut</text>')
    # Bullet notes inside Panel A right
    notes_a = [
        "Long untucked shirt",
        "visually shortens legs",
        "and widens hip line.",
    ]
    ny = 148
    for line in notes_a:
        p.append(f'<text x="232" y="{ny}" class="sm">{escape(line)}</text>')
        ny += 16

    # Panel B: 1/3 - 2/3 split (right)
    p.append(f'<rect x="400" y="68" width="352" height="270" rx="8" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.2"/>')
    p.append(f'<text x="416" y="92" font-size="12" font-weight="700" fill="#166534">1/3 - 2/3 Rule of Thirds (Balanced)</text>')

    bx = 458
    # 1/3 top block (65px), 2/3 bottom block (131px)
    p.append(f'<rect x="{bx}" y="{top_y}" width="84" height="65" rx="6" fill="#86efac" stroke="{GREEN}" stroke-width="1.5"/>')
    p.append(f'<text x="{bx + 42}" y="{top_y + 37}" text-anchor="middle" font-size="12" font-weight="700" fill="#14532d">1/3 Top</text>')
    p.append(f'<rect x="{bx + 4}" y="{top_y + 65}" width="76" height="131" rx="4" fill="#bfdbfe" stroke="{BLUE}" stroke-width="1.5"/>')
    p.append(f'<text x="{bx + 42}" y="{top_y + 135}" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">2/3 Bottom</text>')
    # 1/3 line
    p.append(f'<line x1="{bx - 22}" y1="{top_y + 65}" x2="{bx + 106}" y2="{top_y + 65}" stroke="{GREEN}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    p.append(f'<text x="{bx + 112}" y="{top_y + 69}" font-size="10" font-weight="700" fill="#166534">1/3 break</text>')
    notes_b = [
        "Tucked/cropped top or",
        "higher rise lengthens",
        "the silhouette cleanly.",
        "",
        "(Reverse 2/3 coat over",
        "1/3 leg works too!)",
    ]
    ny = 212
    for line in notes_b:
        p.append(f'<text x="576" y="{ny}" class="sm">{escape(line)}</text>')
        ny += 16

    # Bottom 3-lever strip
    p.append(f'<rect x="28" y="352" width="724" height="60" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>')
    p.append(f'<text x="44" y="371" class="lbl">Three 10-Second Ways to Hit 1/3 - 2/3:</text>')
    p.append(
        f'<text x="44" y="388" class="sm">'
        f'1) Tuck (or front-tuck) shirts into mid/high-rise pants or skirts.   '
        f'2) Hem untucked shirts to mid-fly.</text>'
    )
    p.append(
        f'<text x="44" y="404" class="sm">'
        f'3) Pair cropped jackets (hitting at hip bone) with full-length trousers or midi skirts.</text>'
    )
    return svg_wrap(w, h, "\n  ".join(p))


def fig05_capsule_color_matrix() -> str:
    """18-Piece Capsule Color Palette & Multiplicative Outfit Engine."""
    w, h = 820, 445
    p: list[str] = []
    p.append(f'<text x="28" y="32" class="title">The 18-Piece Capsule Color Matrix (Jordan\'s Reset)</text>')
    p.append(
        f'<text x="28" y="51" class="sm">70-80% cool/warm neutral anchors + 20-30% muted olive &amp; blue accents '
        f'turn 18 pieces into 264 verified outfits.</text>'
    )

    # Left side: 4 category blocks with color swatches
    categories = [
        (
            "7 TOPS", 70,
            [
                ("#ffffff", "#94a3b8", "T1 White Tee"),
                ("#d1d5db", "#6b7280", "T2 Gray Tee"),
                ("#bfdbfe", "#3b82f6", "T3 Lt Blue OCBD"),
                ("#1e293b", "#0f172a", "T4 Black Knit"),
                ("#ffffff", "#94a3b8", "T5 White Poplin"),
                ("#3f6212", "#365314", "T6 Olive Polo"),
                ("#60a5fa", "#2563eb", "T7 Chambray"),
            ],
        ),
        (
            "4 BOTTOMS", 162,
            [
                ("#1e3a5f", "#0f172a", "B1 Dark Jeans"),
                ("#172554", "#0f172a", "B2 Navy Chinos"),
                ("#475569", "#334155", "B3 Charcoal Wool"),
                ("#d6d3d1", "#78716c", "B4 Stone Bottom"),
            ],
        ),
        (
            "4 LAYERS", 254,
            [
                ("#e7e5e4", "#a8a29e", "L1 Oatmeal Knit"),
                ("#4d7c0f", "#365314", "L2 Chore Jacket"),
                ("#1e3a8a", "#172554", "L3 Navy Blazer"),
                ("#365314", "#1a2e05", "L4 Rain Shell"),
            ],
        ),
        (
            "3 FOOTWEAR", 346,
            [
                ("#ffffff", "#94a3b8", "F1 White Sneaker"),
                ("#5c3a21", "#451a03", "F2 Brown Derby"),
                ("#0f172a", "#020617", "F3 Black Boots"),
            ],
        ),
    ]

    for cat_title, y0, items in categories:
        p.append(
            f'<rect x="28" y="{y0}" width="516" height="80" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>'
        )
        p.append(f'<text x="40" y="{y0 + 18}" font-size="10.5" font-weight="700" fill="{BLUE}">{escape(cat_title)}</text>')
        # Lay out pills in up to 2 rows (max 4 per row)
        for idx, (fill_hex, stroke_hex, label) in enumerate(items):
            row = idx // 4
            col = idx % 4
            px = 40 + col * 124
            py = y0 + 27 + row * 24
            p.append(f'<rect x="{px}" y="{py}" width="118" height="20" rx="4" fill="#ffffff" stroke="{BORDER}" stroke-width="0.9"/>')
            p.append(f'<circle cx="{px + 10}" cy="{py + 10}" r="5.5" fill="{fill_hex}" stroke="{stroke_hex}" stroke-width="1.2"/>')
            p.append(f'<text x="{px + 20}" y="{py + 13.5}" font-size="9.2" font-weight="600" fill="{INK}">{escape(label)}</text>')

    # Right side: Multiplicative Outfit Engine Funnel
    rx = 566
    p.append(f'<rect x="{rx}" y="70" width="226" height="356" rx="8" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.4"/>')
    p.append(f'<text x="{rx + 113}" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">Combinatorial Payoff</text>')

    steps = [
        (114, "#ffffff", BORDER, INK, "7 Tops x 4 Bottoms x 3 Shoes", "84 raw base combinations"),
        (182, "#ffffff", BLUE, "#1e40af", "Filter by Formality &amp; Color", "71 valid unlayered outfits"),
        (250, "#ffffff", TEAL, "#115e59", "Add 4 Interchangeable Layers", "+ 193 valid layered outfits"),
        (320, GREEN_BG, GREEN, "#166534", "TOTAL VERIFIED OUTFITS", "264 ready-to-wear looks"),
    ]
    for sy, bg, sc, tc, top_lbl, bot_lbl in steps:
        p.append(f'<rect x="{rx + 14}" y="{sy}" width="198" height="52" rx="6" fill="{bg}" stroke="{sc}" stroke-width="1.4"/>')
        p.append(f'<text x="{rx + 113}" y="{sy + 21}" text-anchor="middle" font-size="10.2" font-weight="700" fill="{tc}">{top_lbl}</text>')
        p.append(f'<text x="{rx + 113}" y="{sy + 39}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}">{bot_lbl}</text>')

    # Arrows between boxes
    for ay in (166, 234, 302):
        p.append(
            f'<line x1="{rx + 113}" y1="{ay + 2}" x2="{rx + 113}" y2="{ay + 14}" '
            f'stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arrowBlue)"/>'
        )

    p.append(
        f'<text x="{rx + 113}" y="396" text-anchor="middle" class="xs">Verified by code/capsule_calculator.py</text>'
    )
    p.append(
        f'<text x="{rx + 113}" y="411" text-anchor="middle" class="xs">(Excludes socks, underwear &amp; gym wear)</text>'
    )

    return svg_wrap(w, h, "\n  ".join(p))


def _draw_tub(p: list[str], cx: int, cy: int, dots: int = 0, bars: int = 0, cross: bool = False, hand: bool = False) -> None:
    """Draw a crisp care-label washtub centered at (cx, cy)."""
    # Tub trapezoid + wavy water line
    p.append(
        f'<path d="M {cx-16} {cy-8} L {cx-12} {cy+10} L {cx+12} {cy+10} L {cx+16} {cy-8}" '
        f'fill="none" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    )
    p.append(
        f'<path d="M {cx-14} {cy-3} Q {cx-7} {cy-7} {cx} {cy-3} T {cx+14} {cy-3}" '
        f'fill="none" stroke="{INK}" stroke-width="1.3"/>'
    )
    if dots == 1:
        p.append(f'<circle cx="{cx}" cy="{cy+3}" r="2.2" fill="{INK}"/>')
    elif dots == 2:
        p.append(f'<circle cx="{cx-4}" cy="{cy+3}" r="2" fill="{INK}"/>')
        p.append(f'<circle cx="{cx+4}" cy="{cy+3}" r="2" fill="{INK}"/>')
    if hand:
        p.append(f'<path d="M {cx-4} {cy-13} L {cx-4} {cy+3} L {cx+4} {cy+3} L {cx+4} {cy-11}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
    for b in range(bars):
        by = cy + 14 + b * 4
        p.append(f'<line x1="{cx-12}" y1="{by}" x2="{cx+12}" y2="{by}" stroke="{INK}" stroke-width="1.6"/>')
    if cross:
        p.append(f'<line x1="{cx-16}" y1="{cy-11}" x2="{cx+16}" y2="{cy+13}" stroke="{RED}" stroke-width="2"/>')
        p.append(f'<line x1="{cx+16}" y1="{cy-11}" x2="{cx-16}" y2="{cy+13}" stroke="{RED}" stroke-width="2"/>')


def _draw_triangle(p: list[str], cx: int, cy: int, lines: bool = False, cross: bool = False) -> None:
    p.append(
        f'<polygon points="{cx},{cy-13} {cx-15},{cy+12} {cx+15},{cy+12}" '
        f'fill="none" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    )
    if lines:
        p.append(f'<line x1="{cx-6}" y1="{cy+12}" x2="{cx+4}" y2="{cy-4}" stroke="{INK}" stroke-width="1.5"/>')
        p.append(f'<line x1="{cx+1}" y1="{cy+12}" x2="{cx+8}" y2="{cy+1}" stroke="{INK}" stroke-width="1.5"/>')
    if cross:
        p.append(f'<line x1="{cx-15}" y1="{cy-10}" x2="{cx+15}" y2="{cy+13}" stroke="{RED}" stroke-width="2"/>')
        p.append(f'<line x1="{cx+15}" y1="{cy-10}" x2="{cx-15}" y2="{cy+13}" stroke="{RED}" stroke-width="2"/>')


def _draw_square(p: list[str], cx: int, cy: int, circle: bool = False, dots: int = 0, flat: bool = False, line_dry: bool = False, cross: bool = False) -> None:
    p.append(f'<rect x="{cx-13}" y="{cy-13}" width="26" height="26" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    if circle:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="9.5" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    if dots == 1:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="{INK}"/>')
    elif dots == 2:
        p.append(f'<circle cx="{cx-4}" cy="{cy}" r="2" fill="{INK}"/>')
        p.append(f'<circle cx="{cx+4}" cy="{cy}" r="2" fill="{INK}"/>')
    if flat:
        p.append(f'<line x1="{cx-8}" y1="{cy}" x2="{cx+8}" y2="{cy}" stroke="{INK}" stroke-width="2"/>')
    if line_dry:
        p.append(f'<path d="M {cx-11} {cy-11} Q {cx} {cy-1} {cx+11} {cy-11}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    if cross:
        p.append(f'<line x1="{cx-15}" y1="{cy-15}" x2="{cx+15}" y2="{cy+15}" stroke="{RED}" stroke-width="2"/>')
        p.append(f'<line x1="{cx+15}" y1="{cy-15}" x2="{cx-15}" y2="{cy+15}" stroke="{RED}" stroke-width="2"/>')


def _draw_iron(p: list[str], cx: int, cy: int, dots: int = 0, cross: bool = False) -> None:
    p.append(
        f'<path d="M {cx-12} {cy-7} L {cx+8} {cy-7} L {cx+14} {cy+9} L {cx-16} {cy+9} '
        f'Q {cx-14} {cy-1} {cx-4} {cy-1} L {cx+10} {cy-1}" '
        f'fill="none" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    )
    if dots == 1:
        p.append(f'<circle cx="{cx-1}" cy="{cy+4}" r="1.9" fill="{INK}"/>')
    elif dots == 2:
        p.append(f'<circle cx="{cx-5}" cy="{cy+4}" r="1.8" fill="{INK}"/>')
        p.append(f'<circle cx="{cx+3}" cy="{cy+4}" r="1.8" fill="{INK}"/>')
    elif dots == 3:
        p.append(f'<circle cx="{cx-7}" cy="{cy+4}" r="1.7" fill="{INK}"/>')
        p.append(f'<circle cx="{cx-1}" cy="{cy+4}" r="1.7" fill="{INK}"/>')
        p.append(f'<circle cx="{cx+5}" cy="{cy+4}" r="1.7" fill="{INK}"/>')
    if cross:
        p.append(f'<line x1="{cx-16}" y1="{cy-10}" x2="{cx+16}" y2="{cy+12}" stroke="{RED}" stroke-width="2"/>')
        p.append(f'<line x1="{cx+16}" y1="{cy-10}" x2="{cx-16}" y2="{cy+12}" stroke="{RED}" stroke-width="2"/>')


def _draw_circle_dc(p: list[str], cx: int, cy: int, letter: str = "", cross: bool = False) -> None:
    p.append(f'<circle cx="{cx}" cy="{cy}" r="12.5" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    if letter:
        p.append(f'<text x="{cx}" y="{cy+4.5}" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">{letter}</text>')
    if cross:
        p.append(f'<line x1="{cx-15}" y1="{cy-15}" x2="{cx+15}" y2="{cy+15}" stroke="{RED}" stroke-width="2"/>')
        p.append(f'<line x1="{cx+15}" y1="{cy-15}" x2="{cx-15}" y2="{cy+15}" stroke="{RED}" stroke-width="2"/>')


def fig06_laundry_care_symbols() -> str:
    """5 Universal Laundry Care Symbol Families (ASTM D5489 / ISO 3758)."""
    w, h = 820, 440
    p: list[str] = []
    p.append(f'<text x="28" y="32" class="title">Decoding the 5 Universal Laundry Care Symbol Families</text>')
    p.append(
        f'<text x="28" y="51" class="sm">Tags always read left to right in this exact order: '
        f'Wash, Bleach, Dry, Iron, Dry Clean (FTC 16 CFR Part 423).</text>'
    )

    cols = [
        ("1. WASH", BLUE, BLUE_BG, 24),
        ("2. BLEACH", AMBER, AMBER_BG, 180),
        ("3. DRY", TEAL, TEAL_BG, 336),
        ("4. IRON", SLATE, LIGHT_BG, 492),
        ("5. DRY CLEAN", GREEN, GREEN_BG, 648),
    ]
    cw = 148
    for title, accent, bg, x in cols:
        p.append(f'<rect x="{x}" y="68" width="{cw}" height="316" rx="7" fill="#ffffff" stroke="{BORDER}" stroke-width="1.2"/>')
        p.append(f'<rect x="{x}" y="68" width="{cw}" height="28" rx="7" fill="{bg}"/>')
        p.append(f'<rect x="{x}" y="88" width="{cw}" height="8" fill="{bg}"/>')
        p.append(f'<line x1="{x}" y1="96" x2="{x+cw}" y2="96" stroke="{accent}" stroke-width="1.5"/>')
        p.append(f'<text x="{x + cw/2:.1f}" y="87" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">{title}</text>')

    # Column 1: Wash (cx=98)
    _draw_tub(p, 98, 126, dots=1)
    p.append('<text x="98" y="156" text-anchor="middle" class="sm">Cold wash (30 C)</text>')
    _draw_tub(p, 98, 186, dots=1, bars=1)
    p.append('<text x="98" y="218" text-anchor="middle" class="sm">Permanent press</text>')
    _draw_tub(p, 98, 248, dots=1, bars=2)
    p.append('<text x="98" y="282" text-anchor="middle" class="sm">Gentle / delicate</text>')
    _draw_tub(p, 98, 314, hand=True)
    p.append('<text x="98" y="344" text-anchor="middle" class="sm">Hand wash only</text>')
    p.append('<text x="98" y="370" text-anchor="middle" class="xs">X = Do not wash</text>')

    # Column 2: Bleach (cx=254)
    _draw_triangle(p, 254, 134)
    p.append('<text x="254" y="164" text-anchor="middle" class="sm">Any bleach safe</text>')
    _draw_triangle(p, 254, 214, lines=True)
    p.append('<text x="254" y="244" text-anchor="middle" class="sm">Non-chlorine /</text>')
    p.append('<text x="254" y="258" text-anchor="middle" class="sm">oxygen bleach only</text>')
    _draw_triangle(p, 254, 306, cross=True)
    p.append('<text x="254" y="336" text-anchor="middle" class="sm">Do not bleach</text>')
    p.append('<text x="254" y="370" text-anchor="middle" class="xs">Chlorine weakens wool/silk</text>')

    # Column 3: Dry (cx=410)
    _draw_square(p, 410, 126, circle=True, dots=1)
    p.append('<text x="410" y="156" text-anchor="middle" class="sm">Tumble dry low</text>')
    _draw_square(p, 410, 188, circle=True, cross=True)
    p.append('<text x="410" y="218" text-anchor="middle" class="sm">Do not tumble dry</text>')
    _draw_square(p, 410, 250, flat=True)
    p.append('<text x="410" y="280" text-anchor="middle" class="sm">Dry flat (knits/wool)</text>')
    _draw_square(p, 410, 314, line_dry=True)
    p.append('<text x="410" y="344" text-anchor="middle" class="sm">Line / hang dry</text>')
    p.append('<text x="410" y="370" text-anchor="middle" class="xs">More dots = higher heat</text>')

    # Column 4: Iron (cx=566)
    _draw_iron(p, 566, 126, dots=1)
    p.append('<text x="566" y="156" text-anchor="middle" class="sm">Low (synthetics/silk)</text>')
    _draw_iron(p, 566, 188, dots=2)
    p.append('<text x="566" y="218" text-anchor="middle" class="sm">Medium (wool/blends)</text>')
    _draw_iron(p, 566, 250, dots=3)
    p.append('<text x="566" y="280" text-anchor="middle" class="sm">High (cotton/linen)</text>')
    _draw_iron(p, 566, 314, cross=True)
    p.append('<text x="566" y="344" text-anchor="middle" class="sm">Do not iron</text>')
    p.append('<text x="566" y="370" text-anchor="middle" class="xs">Steamer safe for most</text>')

    # Column 5: Dry Clean (cx=722)
    _draw_circle_dc(p, 722, 134)
    p.append('<text x="722" y="164" text-anchor="middle" class="sm">Dry clean</text>')
    _draw_circle_dc(p, 722, 214, letter="P")
    p.append('<text x="722" y="244" text-anchor="middle" class="sm">Gentle solvent (P / F)</text>')
    p.append('<text x="722" y="258" text-anchor="middle" class="sm">for cleaner reference</text>')
    _draw_circle_dc(p, 722, 306, cross=True)
    p.append('<text x="722" y="336" text-anchor="middle" class="sm">Do not dry clean</text>')
    p.append('<text x="722" y="370" text-anchor="middle" class="xs">Hand/spot clean only</text>')

    # Bottom standard callout
    p.append(f'<rect x="24" y="396" width="772" height="30" rx="5" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>')
    p.append(
        f'<text x="410" y="415" text-anchor="middle" class="sm">'
        f'U.S. FTC Rule (16 CFR Part 423): ASTM D5489 symbols may stand alone; ISO 3758 (GINETEX) symbols require English text alongside.</text>'
    )
    return svg_wrap(w, h, "\n  ".join(p))


def fig07_tailoring_feasibility_map() -> str:
    """Green/Amber/Red Tailoring Alteration Cost & Feasibility Map."""
    w, h = 800, 420
    p: list[str] = []
    p.append(f'<text x="28" y="32" class="title">Tailoring Feasibility &amp; ROI Map (Typical U.S. Pricing)</text>')
    p.append(
        f'<text x="28" y="51" class="sm">Rule of thumb: buy for the shoulders and rise in the store, '
        f'then use low-cost alterations to make affordable clothes look custom.</text>'
    )

    cols = [
        (
            28, GREEN, GREEN_BG, "#166534",
            "GREEN: HIGH ROI ($12-$35)",
            "Fast, low-risk fixes that transform fit",
            [
                ("Hem pants / jeans / skirt", "$12-$22"),
                ("Take in or let out waist", "$18-$30"),
                ("Taper trouser legs", "$20-$35"),
                ("Dart / slim shirt torso", "$18-$28"),
                ("Shorten plain shirt sleeves", "$18-$30"),
                ("Replace buttons / fix hem", "$8-$18"),
            ],
        ),
        (
            278, AMBER, AMBER_BG, "#92400e",
            "AMBER: ASK FIRST ($35-$75)",
            "Worth it mainly on quality wool/outerwear",
            [
                ("Shorten blazer sleeves", "$35-$60"),
                ("Take in blazer sides", "$40-$65"),
                ("Taper jacket sleeves", "$35-$55"),
                ("Add/adjust dress darts", "$30-$55"),
                ("Replace heavy coat zipper", "$35-$65"),
                ("Let out seams (if fabric left)", "$25-$50"),
            ],
        ),
        (
            528, RED, RED_BG, "#991b1b",
            "RED: WALK AWAY ($80+)",
            "Structural surgery — pick another size/cut",
            [
                ("Rebuild jacket shoulders", "$90-$180+"),
                ("Shorten blazer body >1 in", "Ruins pockets"),
                ("Alter trouser rise / crotch", "Rarely sits right"),
                ("Expand tight chest / arms", "No seam fabric"),
                ("Resize >2 full sizes down", "Distorts cut"),
                ("Move functional cuff holes", "Expensive/risky"),
            ],
        ),
    ]

    cw = 244
    for x, accent, bg, hdr_fg, heading, sub, rows in cols:
        p.append(f'<rect x="{x}" y="68" width="{cw}" height="292" rx="8" fill="#ffffff" stroke="{BORDER}" stroke-width="1.2"/>')
        p.append(f'<rect x="{x}" y="68" width="{cw}" height="46" rx="8" fill="{bg}"/>')
        p.append(f'<rect x="{x}" y="106" width="{cw}" height="8" fill="{bg}"/>')
        p.append(f'<line x1="{x}" y1="114" x2="{x+cw}" y2="114" stroke="{accent}" stroke-width="1.6"/>')
        p.append(f'<text x="{x + 12}" y="88" font-size="11" font-weight="700" fill="{hdr_fg}">{escape(heading)}</text>')
        p.append(f'<text x="{x + 12}" y="105" font-size="9.5" fill="{SLATE}">{escape(sub)}</text>')

        ry = 138
        for idx, (job, cost) in enumerate(rows):
            if idx % 2 == 1:
                p.append(f'<rect x="{x+4}" y="{ry - 14}" width="{cw - 8}" height="34" rx="3" fill="{LIGHT_BG}"/>')
            p.append(f'<text x="{x + 12}" y="{ry}" font-size="10.2" font-weight="600" fill="{INK}">{escape(job)}</text>')
            p.append(f'<text x="{x + 12}" y="{ry + 14}" font-size="9.5" font-weight="700" fill="{accent}">{escape(cost)}</text>')
            ry += 38

    p.append(f'<rect x="28" y="374" width="744" height="30" rx="5" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1"/>')
    p.append(
        f'<text x="400" y="393" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1e40af">'
        f'Budget tip: A $20 thrift shirt + $20 torso taper often fits cleaner than a $120 off-the-rack shirt.</text>'
    )
    return svg_wrap(w, h, "\n  ".join(p))


def main() -> None:
    generators = {
        "fig01_presentation_pyramid.svg": fig01_presentation_pyramid,
        "fig02_daily_hygiene_timeline.svg": fig02_daily_hygiene_timeline,
        "fig03_fit_checkpoints.svg": fig03_fit_checkpoints,
        "fig04_rule_of_thirds_proportion.svg": fig04_rule_of_thirds_proportion,
        "fig05_capsule_color_matrix.svg": fig05_capsule_color_matrix,
        "fig06_laundry_care_symbols.svg": fig06_laundry_care_symbols,
        "fig07_tailoring_feasibility_map.svg": fig07_tailoring_feasibility_map,
    }
    for fname, fn in generators.items():
        svg = fn()
        (OUT / fname).write_text(svg, encoding="utf-8")
        print(f"Wrote {OUT / fname} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
