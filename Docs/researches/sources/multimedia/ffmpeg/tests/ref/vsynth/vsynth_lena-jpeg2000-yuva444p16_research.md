# Research: sources/multimedia/ffmpeg/tests/ref/vsynth/vsynth_lena-jpeg2000-yuva444p16

Source group: `group-023681-77d0b7944cb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Work item group-023681-77d0b7944cb5

Produced complete Markdown research notes for all files in manifest order, one section per file, covering purpose, important symbols/configuration, dependencies, integration role, risks, and study notes.

Saved at:

- [Docs/research/group-023681-77d0b7944cb5-notes.md](/home/sansha/Github/learn_archlinux/Docs/research/group-023681-77d0b7944cb5-notes.md)

Quick cross-cutting findings from this group:

- `tests/ref/vsynth/*` files are FATE golden oracles: input file MD5/size + decoded rawvideo MD5 + comparator stats (`stddev`, `PSNR`, `MAXDIFF`, `bytes`).
- Integration is uniform: these refs are consumed by FATE regression tests to detect codec/muxer behavior drift.
- Common fragility sources: encoder default changes, pixel-format/colorspace conversion changes, transform/ME path changes, and thread nondeterminism.
- Quality profile spans expected ranges:
  - many bit-exact refs (`PSNR 999.99`, `stddev 0`),
  - near-lossless/high-fidelity intra codecs (very high PSNR),
  - intentionally lossy legacy codecs and stress variants (`edge*`, `xface`, `bpp1`, etc.) with high `MAXDIFF`.
- Some entries use reduced compare windows (`bytes` denominator smaller than numerator), signaling partial-sample comparison in those test configurations.

