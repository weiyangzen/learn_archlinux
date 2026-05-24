# Research: sources/graphics/mesa/src/asahi/layout/tests/uncomp-twiddled.txt

Source group: `group-020802-ded68c67d169`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/asahi/layout/tests/uncomp-twiddled.txt`

- **Purpose**
  - Golden test vector file for Asahi uncompressed twiddled texture layout sizing.
  - Stores expected allocation sizes for many `(format, width, height, depth, mip levels)` combinations.

- **Important symbols/configuration**
  - Row shape is a 6-tuple used as:
    - `format` (`PIPE_FORMAT_*`)
    - `width`
    - `height`
    - `depth`
    - `levels` (mip levels)
    - `size` (expected bytes, hex)
  - Heavy edge-case coverage around power-of-two boundaries (`15/16/17`, `31/32/33`, …, `4095/4096/4097`).
  - Includes multiple uncompressed format families (e.g., `R8_UNORM`, `S8_UINT`, `Z32_FLOAT`).

- **Dependencies**
  - Consumed via `#include` into generated C++ layout tests (`struct sizetest[]` initializer style).
  - Relies on Gallium `enum pipe_format` names being stable.
  - Validated against Asahi layout builder logic (`ail_make_miptree`, twiddled tiling mode).

- **Integration role**
  - Acts as authoritative expected-output data for `Generated.UncompTwiddled`-style tests.
  - Guards regressions in texture size computation across formats, dimensions, depth, and mip counts.
  - Complements other fixtures (`comp-twiddled`, `miptree`, `msaa`) for broader layout validation.

- **Risks**
  - Very large static fixture: hard to review manually; accidental edits are easy to miss.
  - Any intended algorithm/layout-policy change causes broad golden-data churn.
  - Coverage is exhaustive for listed points but still finite; newly added formats/paths can be untested if not added here.
  - Hardware-extracted expectations can preserve historical quirks unless periodically regenerated/validated.

- **Study notes**
  - Size progression shows strong tiling/alignment effects (smallest entries start at `0x80` granularity).
  - Boundary transitions around powers of two are the key stress points this file targets.
  - Best maintenance path is regeneration from the extraction pipeline, not hand-editing rows.

