"""Sauvage at Home: One DIY Recipe.

Charon's locked final 995/1000 after peer review: cool to room
temperature before the volatile oils, a 0.01 g scale for the
small weights, warm-not-hot water bath away from flames, and
no chill-and-filter step that would strip the ambroxan.
"""

import os

RECIPE = (
    "Sauvage-inspired home EDP, 20 g at 15% (original, not Dior's "
    "formula). Weigh on a 0.01 g scale: ambroxan 1.32 g, vanilla "
    "absolute 0.15 g (woody-amber base); lavender 0.45 g, Sichuan "
    "pepper 0.12 g, star anise 0.06 g oils (spiced heart); "
    "Calabrian bergamot FCF oil 0.90 g. Concentrate = 3.00 g; add "
    "perfumer's alcohol to 20.00 g total (about 17 g). Stir "
    "ambroxan/vanilla into half the alcohol in a sealed bottle in "
    "warm—not hot—water, away from flames/stove, until dissolved; "
    "cool to room temperature, add heart oils, bergamot last, top "
    "up, cap, shake 1 minute. Macerate 14 days cool/dark, shaking "
    "daily week one; if cloudy/crystals form, warm sealed bottle, "
    "shake clear—do not filter. Bergamot-pepper opens, "
    "lavender-anise follows, ambroxan-vanilla dries down long. "
    "Safety: patch-test diluted spray 24 hours; never use oils "
    "undiluted; alcohol flammable—ventilate, keep from "
    "eyes/children; label date/ingredients, store cool/dark. FCF "
    "bergamot lowers phototoxicity risk; avoid sun on sprayed skin."
)


def check(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 1000
    assert "0.01 g scale" in text
    assert "cool to room temperature" in text
    assert "do not filter" in text
    return text


def main():
    recipe = check(RECIPE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe)


if __name__ == "__main__":
    main()
