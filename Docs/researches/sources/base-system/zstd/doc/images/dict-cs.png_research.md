# Research: sources/base-system/zstd/doc/images/dict-cs.png

Source group: `group-009583-b5c8312c4966`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/doc/images/dict-cr.png`
- **Purpose:** Binary PNG asset used by zstd documentation; filename suggests a dictionary-related “CR” chart (likely compression ratio), but the actual visual content is not recoverable from this text dump alone.
- **Important symbols/configuration:** Standard PNG structure is visible (`IHDR`, `sRGB`, `pHYs`, many `IDAT` chunks, `IEND`). `IHDR` shows 8-bit RGBA (`bit depth=8`, `color type=6`), standard compression/filter/interlace flags (`0/0/0`). `pHYs` appears set to `0x1712` x/y with unit `1` (pixel density metadata present).
- **Dependencies:** Any PNG-capable renderer in the docs toolchain (browser, Markdown/Sphinx/static-site image handling).
- **Integration role:** Static illustrative artifact under `doc/images/`; referenced by docs pages to explain dictionary behavior/perf visually.
- **Risks:** Binary corruption risk in transit/editing; large binary diffs are hard to review; if this asset is stale relative to benchmark data, docs can mislead.
- **Study notes:** Open the actual image file (not this byte dump) to verify axis labels, units, legend, and whether it matches current zstd dictionary evaluation methodology.

## FILE: `sources/base-system/zstd/doc/images/dict-cs.png`
- **Purpose:** Binary PNG asset for zstd docs; filename suggests a dictionary-related “CS” chart (likely compression speed), with semantic meaning inferred from name only.
- **Important symbols/configuration:** Same PNG anatomy observed (`IHDR`/`sRGB`/`pHYs`/`IDAT`/`IEND`), with RGBA 8-bit and standard PNG codec flags (`0/0/0`). Pixel-density metadata is also present via `pHYs`.
- **Dependencies:** PNG decoding/display support in documentation consumers.
- **Integration role:** Companion visual to other dictionary docs images; likely paired with `dict-cr.png` to show a different performance dimension.
- **Risks:** Same binary-asset maintenance risks: opaque diffs, potential accidental recompression/quality changes, and drift from current benchmark outputs.
- **Study notes:** Compare this image side-by-side with `dict-cr.png` in a viewer and cross-check against source benchmark scripts/data to ensure narrative consistency in docs.

