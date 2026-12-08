#!/usr/bin/env python3
"""Capsule Wardrobe, Budget & Cost-Per-Wear Calculator for Jordan's 30-Day Reset.

Part of The "Pro Enough" Guide to Wardrobe, Fit & Personal Hygiene.
Uses Python standard library only.

Run:
    python3 code/capsule_calculator.py
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class HygieneItem:
    name: str
    cost_usd: float
    months_lasted: float


@dataclass(frozen=True)
class TailoringJob:
    garment: str
    alteration: str
    cost_usd: float


@dataclass(frozen=True)
class WardrobePiece:
    code: str
    name: str
    category: str          # "top", "bottom", "layer", "footwear"
    color_group: str       # "white", "gray", "black", "navy", "blue", "olive", "stone", "brown"
    min_formality: int     # 1=Casual, 2=Smart Casual, 3=Business Casual, 4=Interview/Dressy
    max_formality: int
    source: str            # "owned", "owned+tailored", "new", "thrift"
    reset_spend_usd: float # Week 3 purchase cost (tailoring tracked in Week 2)
    annual_wears: int


HYGIENE_STARTER: list[HygieneItem] = [
    HygieneItem("Soft-bristled manual toothbrushes (2-pack)", 4.00, 6.0),
    HygieneItem("Standard fluoride toothpaste", 4.00, 3.0),
    HygieneItem("Dental floss (2-pack)", 4.00, 4.0),
    HygieneItem("Fragrance-free gentle facial cleanser (12 oz)", 10.00, 4.0),
    HygieneItem("Fragrance-free daily moisturizer (12 oz)", 11.00, 4.0),
    HygieneItem("Broad-spectrum SPF 30+ facial sunscreen", 8.00, 2.0),
    HygieneItem("Antiperspirant stick (unscented/mild)", 4.00, 3.0),
]

TAILORING_JOBS: list[TailoringJob] = [
    TailoringJob("Dark navy chinos (B2)", "Hem length to slight break", 16.00),
    TailoringJob("Light blue oxford button-down (T3)", "Taper torso & adjust cuffs", 20.00),
    TailoringJob("Charcoal dress trousers (B3)", "Hem length & reinforce waistband", 16.00),
    TailoringJob("Olive chore jacket (L2)", "Replace loose buttons & tighten cuffs", 13.00),
]

CAPSULE_PIECES: list[WardrobePiece] = [
    # 7 Tops
    WardrobePiece("T1", "White heavyweight cotton crew tee", "top", "white", 1, 2, "owned", 0.00, 60),
    WardrobePiece("T2", "Heather gray cotton crew tee", "top", "gray", 1, 2, "owned", 0.00, 55),
    WardrobePiece("T3", "Light blue oxford button-down", "top", "blue", 1, 3, "owned+tailored", 0.00, 65),
    WardrobePiece("T4", "Black long-sleeve knit tee", "top", "black", 1, 2, "owned", 0.00, 50),
    WardrobePiece("T5", "Crisp white poplin button-down", "top", "white", 2, 4, "new", 32.00, 55),
    WardrobePiece("T6", "Forest-green knit polo / drape top", "top", "olive", 2, 3, "new", 28.00, 45),
    WardrobePiece("T7", "Soft chambray button-down", "top", "blue", 1, 3, "thrift", 14.00, 50),
    # 4 Bottoms
    WardrobePiece("B1", "Dark indigo straight/athletic jeans", "bottom", "navy", 1, 2, "owned", 0.00, 110),
    WardrobePiece("B2", "Dark navy tailored chinos", "bottom", "navy", 1, 3, "owned+tailored", 0.00, 100),
    WardrobePiece("B3", "Charcoal wool-blend dress trousers", "bottom", "gray", 3, 4, "owned+tailored", 0.00, 75),
    WardrobePiece("B4", "Stone/khaki chinos (or structured midi skirt)", "bottom", "stone", 1, 3, "thrift", 26.00, 80),
    # 4 Layers
    WardrobePiece("L1", "Oatmeal fine-gauge crewneck sweater", "layer", "stone", 1, 3, "owned", 0.00, 60),
    WardrobePiece("L2", "Olive cotton chore jacket", "layer", "olive", 1, 2, "owned+tailored", 0.00, 70),
    WardrobePiece("L3", "Navy unstructured blazer", "layer", "navy", 2, 4, "thrift", 35.00, 50),
    WardrobePiece("L4", "Packable dark-olive rain shell", "layer", "olive", 1, 3, "new", 38.00, 45),
    # 3 Footwear
    WardrobePiece("F1", "Minimalist white leather sneakers", "footwear", "white", 1, 2, "owned", 0.00, 140),
    WardrobePiece("F2", "Dark brown leather derbies / loafers", "footwear", "brown", 2, 4, "thrift", 42.00, 110),
    WardrobePiece("F3", "Black weather-ready commuter boots", "footwear", "black", 1, 3, "new", 25.00, 115),
]


def colors_harmonize(top: WardrobePiece, bottom: WardrobePiece, layer: WardrobePiece | None) -> bool:
    """Return True if the outfit avoids muddy near-match clashes."""
    if layer is not None:
        # Avoid pairing near-identical dark neutrals or olive-on-olive as an accidental suit
        if layer.color_group == bottom.color_group and layer.color_group in {"navy", "gray", "olive", "stone"}:
            return False
        if layer.color_group == top.color_group and layer.color_group in {"olive", "navy", "stone"}:
            return False
    if top.color_group == bottom.color_group and top.color_group in {"gray", "navy"}:
        return False
    return True


def formality_overlap(pieces: list[WardrobePiece]) -> tuple[int, int] | None:
    """Return shared formality band (low, high) if all pieces overlap, else None."""
    low = max(p.min_formality for p in pieces)
    high = min(p.max_formality for p in pieces)
    return (low, high) if low <= high else None


def count_outfits(pieces: list[WardrobePiece]) -> dict[str, int]:
    tops = [p for p in pieces if p.category == "top"]
    bottoms = [p for p in pieces if p.category == "bottom"]
    layers = [p for p in pieces if p.category == "layer"]
    shoes = [p for p in pieces if p.category == "footwear"]

    base_valid = 0
    for t, b, f in product(tops, bottoms, shoes):
        if formality_overlap([t, b, f]) and colors_harmonize(t, b, None):
            base_valid += 1

    layered_valid = 0
    for t, b, l, f in product(tops, bottoms, layers, shoes):
        if formality_overlap([t, b, l, f]) and colors_harmonize(t, b, l):
            layered_valid += 1

    return {
        "tops": len(tops),
        "bottoms": len(bottoms),
        "layers": len(layers),
        "footwear": len(shoes),
        "total_pieces": len(pieces),
        "raw_base_combos": len(tops) * len(bottoms) * len(shoes),
        "valid_base_outfits": base_valid,
        "valid_layered_outfits": layered_valid,
        "total_valid_outfits": base_valid + layered_valid,
    }


def main() -> None:
    wk1 = sum(i.cost_usd for i in HYGIENE_STARTER)
    wk2 = sum(j.cost_usd for j in TAILORING_JOBS)
    wk3 = sum(p.reset_spend_usd for p in CAPSULE_PIECES)
    total_budget = wk1 + wk2 + wk3

    monthly_hygiene_replenish = sum(i.cost_usd / i.months_lasted for i in HYGIENE_STARTER)
    counts = count_outfits(CAPSULE_PIECES)

    # Year-1 CPW of the 8 newly purchased pieces + 4 tailoring jobs
    new_pieces = [p for p in CAPSULE_PIECES if p.reset_spend_usd > 0]
    new_piece_wears = sum(p.annual_wears for p in new_pieces)
    wardrobe_spend = wk2 + wk3
    tailored_codes = {"B2", "T3", "B3", "L2"}
    touched_wears = sum(
        p.annual_wears for p in CAPSULE_PIECES if p.reset_spend_usd > 0 or p.code in tailored_codes
    )

    print("=== JORDAN'S 30-DAY RESET BUDGET ===")
    print(f"Week 1 (Hygiene Starter, {len(HYGIENE_STARTER)} items): ${wk1:6.2f}")
    print(f"Week 2 (Smart Tailoring, {len(TAILORING_JOBS)} jobs):  ${wk2:6.2f}")
    print(f"Week 3 (Capsule Gaps, {len(new_pieces)} pieces):     ${wk3:6.2f}")
    print(f"TOTAL 30-DAY RESET SPEND:            ${total_budget:6.2f}")
    print(f"Ongoing hygiene replenishment/month: ${monthly_hygiene_replenish:6.2f}")
    print()

    print("=== 18-PIECE CAPSULE COMBINATORICS ===")
    print(
        f"Inventory: {counts['tops']} tops + {counts['bottoms']} bottoms + "
        f"{counts['layers']} layers + {counts['footwear']} footwear = {counts['total_pieces']} pieces"
    )
    print(f"Raw unlayered combinations:    {counts['raw_base_combos']}")
    print(f"Valid unlayered base outfits:  {counts['valid_base_outfits']}")
    print(f"Valid layered outfits:         {counts['valid_layered_outfits']}")
    print(f"TOTAL VALID OUTFITS:           {counts['total_valid_outfits']}")
    print()

    print("=== COST-PER-WEAR (CPW) BENCHMARKS ===")
    benchmarks = [
        ("Fast-fashion faux-leather shoes", 35.00, 25),
        ("Jordan's thrifted leather derbies (Year 1)", 42.00, 110),
        ("Jordan's thrifted leather derbies (2 Years)", 42.00, 220),
        ("Quality Goodyear-welted boots (3 Years)", 180.00, 360),
        ("Trendy impulse jacket worn twice", 90.00, 2),
        ("Jordan's crisp white button-down (Year 1)", 32.00, 55),
        ("Jordan's tailored navy chinos (tailoring $16, Yr 1)", 16.00, 100),
        ("Week 3 purchases blended (8 items, Year 1)", wk3, new_piece_wears),
        ("Wardrobe + Tailoring blended (12 touched, Yr 1)", wardrobe_spend, touched_wears),
    ]
    for label, price, wears in benchmarks:
        print(f"  {label:<54} ${price:6.2f} / {wears:3d} wears = ${price / wears:.2f}/wear")

    print()
    print("=== 5-SCENARIO OUTFIT MATRIX VERIFICATION ===")
    by_code = {p.code: p for p in CAPSULE_PIECES}
    scenarios = [
        ("WFH / Weekend Casual", ["T1", "B1", "L2", "F1"], 1),
        ("Office / Smart Casual", ["T3", "B2", "L1", "F2"], 2),
        ("Job Interview / Presentation", ["T5", "B3", "L3", "F2"], 4),
        ("Dinner Out / Date Night", ["T6", "B4", "L3", "F2"], 3),
        ("Rainy Commute", ["T7", "B2", "L4", "F3"], 2),
    ]
    all_ok = True
    for title, codes, target_level in scenarios:
        items = [by_code[c] for c in codes]
        band = formality_overlap(items)
        layer = next((p for p in items if p.category == "layer"), None)
        top = next(p for p in items if p.category == "top")
        bottom = next(p for p in items if p.category == "bottom")
        ok_color = colors_harmonize(top, bottom, layer)
        ok_form = band is not None and band[0] <= target_level <= band[1]
        if not (ok_color and ok_form):
            all_ok = False
        status = "OK" if (ok_color and ok_form) else "FAIL"
        names = " + ".join(f"{p.code} ({p.name})" for p in items)
        print(f"  [{status}] {title:<28}: {names}")
    assert all_ok, "One or more scenario outfits failed validation!"


if __name__ == "__main__":
    main()
