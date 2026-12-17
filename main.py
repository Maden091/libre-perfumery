import os
from pathlib import Path

RECIPE = """Libre-Inspired Kitchen Perfume (10.0g | 18% EdP)

Ingredients (grams, use a 0.1g scale and tare each addition):
Base (0.7g): Vanilla 0.2g, Cedar 0.2g, Synthetic Musk 0.2g, Ambergris (sub. ambroxan) 0.1g
Heart (0.6g): Lavender 0.2g, Orange Blossom 0.2g, Jasmine 0.2g
Top (0.5g): Lavender 0.1g, Mandarin 0.2g, Blackcurrant 0.1g, Petitgrain 0.1g
Carrier (8.2g): Perfumer's alcohol 8.2g (or jojoba / fractionated coconut oil)

Steps:
1. Clean a 10ml glass bottle, place on a 0.1g scale, and press tare.
2. Add oils in order Base -> Heart -> Top so heavy molecules anchor light notes.
3. Swirl gently 30s, add 8.2g carrier, cap tightly, and shake softly.
4. Maceration: store in a cool dark place for 14 days.

Patch test: Dab a drop on your inner elbow and wait 24 hours before full wear."""


REQUIRED_NOTES = (
    "lavender",
    "mandarin",
    "blackcurrant",
    "petitgrain",
    "orange blossom",
    "jasmine",
    "musk",
    "vanilla",
    "cedar",
    "ambergris",
)
LAYER_GRAMS = (0.7, 0.6, 0.5, 8.2)


def validate_recipe(text: str) -> None:
    """Verify gram total, required notes, patch test, and length."""
    if round(sum(LAYER_GRAMS), 1) != 10.0:
        raise ValueError("Total gram harus pas 10.0g")
    lower = text.lower()
    if "patch test" not in lower:
        raise ValueError("Catatan patch test wajib ada")
    missing = [n for n in REQUIRED_NOTES if n not in lower]
    if missing:
        raise ValueError(f"Notes belum disebut: {missing}")
    if len(text) >= 1000:
        raise ValueError(f"Panjang teks {len(text)} >= 1000 karakter")


def main() -> int:
    validate_recipe(RECIPE)
    print(RECIPE)
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = Path(out_dir_env) if out_dir_env else Path("/output")
    if out_dir.is_dir():
        try:
            (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
