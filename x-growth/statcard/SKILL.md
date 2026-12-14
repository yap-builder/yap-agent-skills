---
name: statcard
description: Use when someone wants a shareable stat card or chart image (1600x900 PNG) that compares a few numbers, such as benchmark results, weekly metrics, or price moves. Renders from a small JSON file with statcard.py.
---

# statcard

Turn 1 to 5 numbers into a clean, post-ready 1600x900 PNG card.

## When to use

- The point fits one headline plus up to 5 compared numbers.
- The user wants an image for a post, a slide, or a README.
- Not for: time series with many points, tables wider than 5 rows, or anything needing a real chart axis.

## Before the first card (off Grok Bot)

On a Grok Bot computer the fonts are already there. Anywhere else, if `--check` passes but the render says `font not found` or `broken font file`, get the three fonts first: follow the Fonts section in README.md, then set `STATCARD_FONT_DIR`.

## How

1. Pick the one claim the card makes. Write it as the headline: 1 to 3 short lines, last line is the punch (it renders in the accent color).
2. Write a JSON file (see README.md for every key):

```json
{
  "kicker": "Source / topic",
  "theme": "dark",
  "headline": ["Setup line.", "Punch line."],
  "section": "What the bars measure, unit, period",
  "rows": [
    {"label": "Item A", "value": 89, "display": "-$89", "note": "one short note"}
  ],
  "footer": "Source and data date"
}
```

3. Validate, then render:

```bash
python3 statcard.py --check card.json
python3 statcard.py card.json card.png
```

   `--check` lists every problem at once and writes nothing.

   Exit 1 prints one clean line: which key is wrong (bad type, bad color, non-finite number) or which file could not be read or written. Fix it and rerun.
4. Look at the PNG before handing it over. Check that numbers match the source, nothing is cramped, and the footer names the source.

## Rules

- Every number must come from a source; name it in `footer`. Made-up or sample numbers must say "example data" on the card.
- `value` sets bar length, `display` is what readers see. Keep them consistent.
- Keep labels short (about 16 characters); long text shrinks to fit and gets small.
- Use `color` per row only when color means something (for example green up, red down).
- Latin text only. Two of the three fonts, the headline one included, have no Cyrillic, and none has Greek or CJK, so those letters render as empty boxes, and `--check` does not catch it.
