# statcard

**Write a small JSON, get a clean 1600x900 stat card PNG: kicker, big headline, up to 5 bar rows, source footer.**

![sample card](samples/bench-dark.png)

Most "make me a chart" requests end in a cluttered screenshot or a design tool session. `statcard` renders one opinionated layout that already looks finished, so you or your Grok Bot only decide the words and the numbers. It checks the JSON first and tells you exactly which key is wrong, instead of drawing a broken card.

**Who it's for:** anyone who wants a post-ready comparison card (benchmark results, weekly metrics, price moves) without opening a design app. A Grok Bot can use it straight from [SKILL.md](SKILL.md), since it is a skill for Grok Bot.

**Why not matplotlib or a design tool?** One fixed, tested layout, text that shrinks to fit instead of overflowing, deterministic output (same JSON, same pixels), and one dependency.

## Easiest: let your Grok Bot do it

Paste this to a Grok Bot:

```text
Read SKILL.md in this statcard folder, then make me a stat card for: <your numbers and source>.
Show me the PNG before you call it done.
```

Checked in Claude Code on a Mac: a fresh agent picked up the skill and rendered a correct card, with the fonts installed.

## Quick start

Off Grok Bot, you need the three fonts (Antonio, IBM Plex Mono and Space Mono from Google Fonts) and `STATCARD_FONT_DIR` pointing to them. Do [Fonts](#fonts) first, then run this in the same terminal, in this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pillow
python3 statcard.py samples/bench-dark.json card.png
```

In a new terminal, run the `source` line and the `export` line from Fonts again.

Check a JSON without rendering (lists every problem, one per line, exit 1 if any; needs no fonts):

```bash
python3 statcard.py --check card.json
```

## Run the tests

One command runs all tests and renders every sample card:

```bash
./verify.sh
```

Tests only: `python3 -m unittest discover -s tests`

With `STATCARD_FONT_DIR` set, the cards go into a temporary folder, so your copy of the repo stays unchanged. Without it (on a Grok Bot computer), they replace the PNGs in `samples/`.

One test also checks that every committed sample PNG still matches what its JSON renders, so the README samples never go stale after a code change.

That pixel-match test is skipped when `STATCARD_FONT_DIR` is set, because other font files can change pixels slightly. Off Grok Bot you always need `STATCARD_FONT_DIR`, so there the test is always skipped; it runs only on a Grok Bot computer.

## JSON format

| Key | Required | What it does |
|---|---|---|
| `kicker` | yes | Small label at the top, shown in caps. |
| `headline` | yes | List of 1 to 3 lines. The last line uses the accent color. |
| `theme` | no | `"dark"` (default) or `"light"`. |
| `accent` | no | Hex color for the last headline line and default bars. Default `#FF5A4E`. |
| `kicker_color` | no | Hex color for the kicker. Default `#F5B83D`. |
| `section` | no | Small label above the rows. |
| `rows` | no | Up to 5 rows. Each: `label` (string), `value` (number, sets bar length), `display` (string shown on the right), optional `note`, optional `color`. |
| `footer` | no | Source and date line at the bottom. |

Bars scale to the largest absolute `value`, so negative numbers work (use `display` for the sign). Long text shrinks to fit its slot instead of running off the card. Notes are hidden when the row height drops under 80. That happens for 5 rows with a 3-line headline and a section label. With no section label, 5 rows and a 3-line headline still show notes. Row labels and numbers also shrink when rows get tight, so they never touch the next row.

## Samples

All sample data is example data, not real numbers.

| Input | Output |
|---|---|
| [samples/bench-dark.json](samples/bench-dark.json) | [bench-dark.png](samples/bench-dark.png) |
| [samples/growth-light.json](samples/growth-light.json) | [growth-light.png](samples/growth-light.png) |
| [samples/mixed-dark.json](samples/mixed-dark.json) | [mixed-dark.png](samples/mixed-dark.png) |
| [samples/max-light.json](samples/max-light.json) | [max-light.png](samples/max-light.png) (5 rows, 3-line headline, notes hidden) |

## Fonts

Uses Antonio, IBM Plex Mono and Space Mono (Google Fonts, OFL). By default it looks in `/usr/share/fonts/truetype/sand-box/google/`, where a Grok Bot computer keeps them. On any other machine, download the three fonts and point it there with `STATCARD_FONT_DIR`, using the same subfolder layout:

```
Antonio/Antonio-VariableFont_wght.ttf
IBM Plex Mono/IBMPlexMono-Bold.ttf
Space Mono/SpaceMono-Regular.ttf
```

Get the fonts straight from the [google/fonts](https://github.com/google/fonts) repo on GitHub. Do not use the Google Fonts download zip links: those return a web page, not a zip. The Antonio file has a different name on GitHub, so save it under the name below.

- [Antonio[wght].ttf](https://github.com/google/fonts/raw/main/ofl/antonio/Antonio%5Bwght%5D.ttf), save as `Antonio/Antonio-VariableFont_wght.ttf` (rename it)
- [IBMPlexMono-Bold.ttf](https://github.com/google/fonts/raw/main/ofl/ibmplexmono/IBMPlexMono-Bold.ttf), save as `IBM Plex Mono/IBMPlexMono-Bold.ttf`
- [SpaceMono-Regular.ttf](https://github.com/google/fonts/raw/main/ofl/spacemono/SpaceMono-Regular.ttf), save as `Space Mono/SpaceMono-Regular.ttf`

Or copy and paste this into a terminal. It downloads the fonts into a `fonts` folder and points `STATCARD_FONT_DIR` there:

```bash
mkdir -p fonts/Antonio "fonts/IBM Plex Mono" "fonts/Space Mono"
curl -fL -o fonts/Antonio/Antonio-VariableFont_wght.ttf "https://github.com/google/fonts/raw/main/ofl/antonio/Antonio%5Bwght%5D.ttf"
curl -fL -o "fonts/IBM Plex Mono/IBMPlexMono-Bold.ttf" https://github.com/google/fonts/raw/main/ofl/ibmplexmono/IBMPlexMono-Bold.ttf
curl -fL -o "fonts/Space Mono/SpaceMono-Regular.ttf" https://github.com/google/fonts/raw/main/ofl/spacemono/SpaceMono-Regular.ttf
export STATCARD_FONT_DIR="$PWD/fonts"
```

A missing font gives a clear error, not a silent fallback.

## Use from Python

```python
import statcard
problems = statcard.validate(card_dict)   # [] means valid
statcard.render(card_dict).save("card.png")
```

## Agent skill

[SKILL.md](SKILL.md) tells a Grok Bot when to reach for this and how to fill the JSON.

## License

MIT, see the [LICENSE](../../LICENSE) at the repo root.
