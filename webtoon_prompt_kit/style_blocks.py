"""
style_blocks.py
================
The FIXED building blocks of the aesthetic. These almost never change.
To switch the whole series to a different art style, only change STYLE_PRESETS
(or pass --style on the CLI). Everything else (grading, light, grain, mood,
composition, camera) stays constant — that is what keeps a series cohesive.
"""

# ---------------------------------------------------------------------------
# 1. ART-STYLE PRESETS  (the ONLY thing to swap when changing look)
# ---------------------------------------------------------------------------
STYLE_PRESETS = {
    "webtoon": (
        "Modern webtoon-style illustration with clean ink linework and soft cel "
        "shading, painterly yet clean"
    ),
    "watercolor": (
        "Hand-painted watercolor illustration with fine slightly imperfect ink "
        "line drawing, visible cold-press paper grain, wet-on-wet color bloom, "
        "soft layered washes"
    ),
    "oil": (
        "Textured oil painting with visible impasto brushstrokes and canvas "
        "texture, painterly and expressive"
    ),
    "retro_anime": (
        "Retro 1990s anime cel illustration, flat color blocks, halftone shading, "
        "hand-drawn analog feel"
    ),
    "risograph": (
        "Limited-palette risograph screenprint look, 3-color layers with subtle "
        "misregistration and grain"
    ),
    "soft_3d": (
        "Soft stylized 3D render, gentle subsurface skin shading, cinematic "
        "volumetric lighting, matte finish"
    ),
}

# ---------------------------------------------------------------------------
# 2. FIXED "DNA" — grading, light, grain, mood, format  (never edit per-image)
# ---------------------------------------------------------------------------
FIXED_DNA = (
    "Low-key desaturated color grading, muted tones, one dominant warm light "
    "source contrasting a cool dark environment. Cinematic film grain overlay, "
    "subtle vignette. Emotionally restrained — lonely, nostalgic, quietly "
    "melancholic. Generous negative space, subject small and intentional, one "
    "clear visual idea. Vertical 9:16 aspect ratio."
)

# Always appended so the model never bakes in text (added later in editing).
NEGATIVE_TAIL = "No text overlays, no watermark, no lettering, no signature."
