#!/usr/bin/env python3
"""Coco Mademoiselle Copycat Perfume Recipe entry."""
import os
import sys
from pathlib import Path

TEXT = "Coco Mademoiselle-inspired DIY perfume (original inspired-by blend, not the commercial formula)\nMakes ~30 ml. Need: 30 ml glass spray bottle, small funnel, cosmetic-grade oils.\nIngredients: 24 ml perfumer's alcohol (or plain high-proof vodka), 3 ml distilled water, 12 drops bergamot, 10 drops sweet orange, 8 drops jasmine, 6 drops rose, 4 drops lychee fragrance oil, 6 drops patchouli, 4 drops vetiver, 6 drops vanilla, 5 drops white musk fragrance oil.\nSteps: 1) Pour alcohol into bottle. 2) Add base: patchouli, vetiver, vanilla, white musk; swirl. 3) Add heart: rose, jasmine, lychee. 4) Add top: bergamot, sweet orange. 5) Add water, cap, shake 30 seconds.\nMaceration: rest cool and dark 2-4 weeks, shaking daily the first week; strain through a coffee filter if cloudy.\nSafety: patch-test inner elbow, wait 24 hours; citrus can raise sun sensitivity, so keep sprayed skin out of sun. Keep away from flame/heat, avoid eyes, do not ingest, stop if irritated."
MAX_CHARS = 4000


def gate_error(text):
    if not text.strip():
        return "gate: text is empty"
    if len(text) > MAX_CHARS:
        return f"gate: {len(text)} chars over {MAX_CHARS} limit"
    return None


def write_entry(text, out_dir):
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8", newline="\n")
    tmp.chmod(0o644)
    tmp.replace(path)
    with open(path, encoding="utf-8", newline="\n") as f:
        if f.read() != text + "\n":
            print("error: contents mismatch", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


def main():
    err = gate_error(TEXT)
    if err:
        print(err, file=sys.stderr)
        return 1
    return write_entry(TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    raise SystemExit(main())
# Revised: validated writer, output unchanged.
