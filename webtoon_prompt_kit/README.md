# Webtoon Aesthetic — Reusable Prompt Kit

A tiny, loopable system for producing **cohesive 9:16 "quote-post" image sets**
(the moody, film-grain, single-warm-light look) — where every frame shares one
visual DNA but **no two frames repeat the same composition**.

The core idea: **freeze what stays constant, parameterize what changes.**

```
[FIXED style block] + [your 3 fields] + [auto-rotated composition/camera] + [fixed tail]
        never edit          per shot            handled for you              never edit
```

You only ever fill **3 things per image**: `subject`, `environment`, `mood`.
Everything that makes the series feel like *one series* — grading, lighting,
grain, mood, vertical format, "no baked-in text" — is attached automatically.

---

## Files

| File | What it is |
|------|-----------|
| `style_blocks.py` | The fixed style DNA + the **art-style presets** (the only thing you swap to change the whole look) |
| `menus.py` | The 12 rotating **compositions** + paired **cameras** that stop frames from looking the same |
| `generate_prompts.py` | The generator: reads a shots CSV → writes ready-to-paste prompts |
| `shots.csv` | An example 12-shot storyboard (fill-in table) using a full caption flow |
| `prompts_webtoon.md` / `prompts_watercolor.md` | Example generated output |

---

## Quick start

```bash
cd webtoon_prompt_kit

# 1. Generate the default (webtoon) set from the example storyboard
python generate_prompts.py shots.csv

# 2. Same storyboard, completely different art style — one flag
python generate_prompts.py shots.csv --style watercolor
python generate_prompts.py shots.csv --style oil --out my_prompts.md
```

Open the resulting `prompts.md`, copy each ```text``` block into your image tool
(9:16), and generate one image at a time.

---

## How to make your own set

1. Copy `shots.csv` and edit the rows. Only three columns matter:
   - **subject** — who + pose + facing (keep them small; backs / silhouettes read well)
   - **environment** — where + the *single* light source
   - **mood** — the feeling + the main colours
   - `quote` is just your reference caption; `composition`/`camera` are optional overrides (leave blank to auto-rotate).
2. Run the generator.
3. Generate the images with `no text` — add captions + your `@handle` watermark
   **in post**, so the font/size/position stay identical across the set.

---

## Switching art styles

Change `--style` (or add a new entry to `STYLE_PRESETS` in `style_blocks.py`).
Built-in presets: `webtoon`, `watercolor`, `oil`, `retro_anime`, `risograph`, `soft_3d`.

Because only the **style sentence** changes and the DNA/composition/grading stay
fixed, a watercolor set and an oil set of the same storyboard still feel like
siblings.

---

## The two rules that create "series feel"

1. **Never let the model draw the text.** Prompts always end with *no text* —
   add captions and watermark later with one consistent style.
2. **Unify in post.** After generating, apply the *same* grade to every image
   (drop saturation ~20–30%, lower exposure, add matching grain + vignette,
   same tone curve). This final pass is what truly makes a set read as one.
