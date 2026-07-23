"""
menus.py
========
The rotating menus that guarantee no two frames share the same layout.
The generator walks COMPOSITIONS in order (1..12) so a 12-shot set never
repeats a composition. CAMERA is paired per composition for the strongest
emotional read, but you can override either in your shots file.
"""

# 12 compositions — one per frame in a 12-image set, cycled if you need more.
COMPOSITIONS = {
    1:  "foreground framing (door / pillar / tree / wires cutting the edge), strong silhouette",
    2:  "tiny subject within a vast environment, monumental scale, expansive negative space",
    3:  "symmetrical face-off, two subjects on opposing thirds, emotional gap in the center",
    4:  "natural leading lines converging toward the horizon (path, valley, rails)",
    5:  "intimate Rembrandt-style side-lit close-up, triangular hand/pose composition",
    6:  "bold backlit silhouette against a single glowing light source",
    7:  "rule of thirds with wide negative space in the direction of the gaze",
    8:  "central pool of light in an otherwise very dark frame, environmental framing",
    9:  "diagonal composition with dynamic tension (wires, slope, shadow lines)",
    10: "layered atmospheric depth, foreground blurred, subject mid-ground, hazy background",
    11: "S-curve or triangular stable composition guiding the eye through the frame",
    12: "enormous sky / negative space above, subject compressed to the lower edge",
}

# Camera viewpoint paired to each composition (override freely in the shots file).
CAMERA = {
    1:  "eye-level, telephoto compression",
    2:  "distant establishing shot, elevated view",
    3:  "eye-level medium distance",
    4:  "eye-level, deep perspective",
    5:  "intimate close-up",
    6:  "eye-level, backlit",
    7:  "medium distance eye-level",
    8:  "slightly elevated, medium-wide",
    9:  "worm's-eye / ground level",
    10: "medium distance, shallow depth of field",
    11: "eye-level medium",
    12: "ground level, ultra-wide, low horizon",
}


def composition_for(index: int) -> str:
    """1-based index -> composition string, cycling after 12."""
    key = ((index - 1) % len(COMPOSITIONS)) + 1
    return COMPOSITIONS[key]


def camera_for(index: int) -> str:
    key = ((index - 1) % len(CAMERA)) + 1
    return CAMERA[key]
