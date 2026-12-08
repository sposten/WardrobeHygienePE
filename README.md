# WardrobeHygienePE — The "Pro Enough" Guide to Wardrobe, Fit & Personal Hygiene

A friendly, zero-judgment, engineering-minded guide for all readers covering evidence-based personal hygiene (CDC, ADA, AAD), universal garment fit, fabrics, high-ROI tailoring, modular capsule wardrobes, laundry & stain chemistry, and a verified \$350 30-day reset.

## Files in This Repository

- **[`pro-enough-wardrobe-hygiene-guide.md`](pro-enough-wardrobe-hygiene-guide.md)** — Full Markdown source (34 sections across 6 parts, 4 appendices, 7 custom SVG figures, 7 Mermaid diagrams, and 16 hands-on exercises).
- **[`pro-enough-wardrobe-hygiene-guide.html`](pro-enough-wardrobe-hygiene-guide.html)** — Standalone, offline, print-ready HTML handout (all SVG figures and diagrams inlined).
- **[`pro-enough-wardrobe-hygiene-guide.pdf`](pro-enough-wardrobe-hygiene-guide.pdf)** — Ready-to-share Letter-size PDF version.
- **[`figures/`](figures/)** — 7 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.
- **[`code/`](code/)** — Runnable Python stdlib verifier ([`capsule_calculator.py`](code/capsule_calculator.py)) backing Jordan's \$350 budget, 18-piece capsule combinatorics (264 valid outfits), 5-scenario matrix, and Cost-Per-Wear math.

## What's Inside

1. **Part 1: The Engineering Mindset for Appearance & Hygiene (§1–§5)** — Why presentation is a learnable system (90-second history of standardized sizing & hygiene), the 6-tier Presentation Priority Pyramid, the 15-minute zero-shame baseline audit, Cost-Per-Wear & barbell budgeting, and habit loops over willpower.
2. **Part 2: Evidence-Based Personal Hygiene (§6–§12)** — Oral hygiene & fresh breath (ADA 2×2 protocol, C-shape flossing, tongue care), sweat chemistry & night-time antiperspirant vs. deodorant, the AAD 3-step skincare core (cleanser, damp-skin moisturizer, broad-spectrum SPF 30+ & plain-English OTC actives), hair & scalp care by texture, barber/stylist communication & razor-bump prevention, CDC 20-second handwashing, nail & 24-hour shoe rotation, sleep & living-space linens, and fragrance etiquette.
3. **Part 3: Fit, Proportion, Color & Fabrics (§13–§18)** — The Six Universal Fit Checkpoints (and why shoulders are non-negotiable), Rule of Thirds proportion vs. 50/50 splits, 70–80% neutral color harmony without overthinking, Fabrics 101 (cotton, merino, linen, denim, lyocell, synthetics & GSM), high-ROI tailoring (\$15–\$35 wins vs. walk-aways), and footwear, belts & outerwear as visual anchors.
4. **Part 4: Capsule Architecture, Dress Codes & Garment Care (§19–§24)** — Modular 18–25 piece capsule design, the 5-tier Dress-Code Decoder, reading FTC 16 CFR Part 423 / ASTM D5489 vs. ISO 3758 care labels, cold-water laundry, cutting detergent doses, air-drying & steamers, stain-removal chemistry in plain English, and 30-second quality inspection & secondhand hunting.
5. **Part 5: Running Project — Jordan's 30-Day Wardrobe & Hygiene Reset (§25–§30)** — Step-by-step verified \$350 reset: Day 1–3 4-pile closet triage, Week 1 hygiene starter (\$45; \$13.58/mo ongoing), Week 2 smart tailoring on 4 owned garments (\$65), Week 3 targeted capsule gaps & thrift finds (\$240), Week 4 programmatic verification of 264 outfits, 5 daily scenarios & \$0.35/wear Year-1 CPW, and the 10-minute Sunday Reset.
6. **Part 6: Travel, Seasons, Accessibility & Troubleshooting (§31–§34)** — One-bag carry-on packing & hotel wrinkle fixes, dressing for heat/humidity/rain/cold, tight-budget zero-cost upgrades, sensory-sensitive & physical accessibility adaptations, and a 6-problem **"Something Smells, Doesn't Fit, or Looks Off"** troubleshooting playbook.
7. **Appendices A–D** — Printable Wardrobe & Hygiene Cheat Sheet, strict A–Z Glossary, verified Where to Learn More resources, and worked Answers to all 16 Try It Yourself exercises.

## Build

Regenerate the SVG figures, verify the Part 5 calculator, and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 code/capsule_calculator.py
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-wardrobe-hygiene-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-wardrobe-hygiene-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
