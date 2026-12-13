# The Coco Mademoiselle Copycat Perfume

A short, beginner-friendly DIY perfume recipe inspired by the public notes of Coco Mademoiselle (an original inspired-by blend, not the commercial formula).

`main.py` (Python 3, standard library only, no network) validates the entry text at runtime, then writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`), mode 0644, via a staging file with readback verification.

Entry (963 chars (multi-line recipe, no char cap applied)):

> Coco Mademoiselle-inspired DIY perfume (original inspired-by blend, not the commercial formula)
> Makes ~30 ml. Need: 30 ml glass spray bottle, small funnel, cosmetic-grade oils.
> Ingredients: 24 ml perfumer's alcohol (or plain high-proof vodka), 3 ml distilled water, 12 drops bergamot, 10 drops sweet orange, 8 drops jasmine, 6 drops rose, 4 drops lychee fragrance oil, 6 drops patchouli, 4 drops vetiver, 6 drops vanilla, 5 drops white musk fragrance oil.
> Steps: 1) Pour alcohol into bottle. 2) Add base: patchouli, vetiver, vanilla, white musk; swirl. 3) Add heart: rose, jasmine, lychee. 4) Add top: bergamot, sweet orange. 5) Add water, cap, shake 30 seconds.
> Maceration: rest cool and dark 2-4 weeks, shaking daily the first week; strain through a coffee filter if cloudy.
> Safety: patch-test inner elbow, wait 24 hours; citrus can raise sun sensitivity, so keep sprayed skin out of sun. Keep away from flame/heat, avoid eyes, do not ingest, stop if irritated.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

[![make.fun](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/xxinzian-ship-too/makefun-u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/xxinzian-ship-too/makefun-u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
