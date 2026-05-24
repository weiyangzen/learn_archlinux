## CHUNK Notes — `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (bytes 786432–1048576)

- **Purpose (from this chunk)**  
  Partial GPU command trace for freedreno reference testing, showing repeated `CP_BLIT` packets (`OP = BLIT_OP_SCALE`, `RM6_DIRECT_RENDER`) with decoded A2D register state per draw. This section looks like a stress/repro sequence for blit/prefetch behavior across many scanlines.

- **Important symbols / configuration**
  - Core packet: `CP_BLIT`.
  - Main state blocks repeated each draw:
    - `GRAS_A2D_BLT_CNTL`, `RB_A2D_BLT_CNTL`
    - `GRAS_A2D_SRC_X/Y*`, `GRAS_A2D_DEST_TL/BR`, scissor
    - `RB_A2D_DEST_BUFFER_INFO/BASE`
    - `TPL1_A2D_SRC_TEXTURE_*`
    - `SP_A2D_OUTPUT_INFO`
  - Seen format phases:
    - `FMT6_5_6_5_UNORM` (`IFMT = R2D_UNORM8`, src pitch `256`, dest base step ~`0x80`)
    - `FMT6_16_16_16_16_UNORM` (`IFMT = R2D_FLOAT32`, src pitch `512`, dest base step ~`0x200`)
  - Constant-ish flags/buffers in this chunk: `RB_A2D_DEST_FLAG_BUFFER_BASE = 0x1000bf000`, clear color fields stable.

- **Observed execution pattern**
  - Draw indices progress roughly `123` through `251` in this fragment.
  - `SRC_YMIN/SRC_YMAX` generally increments linearly across rows (`0..64` windows appear), while destination X window shifts across draws (scale mapping behavior).
  - Phase transitions include full format/state switches (565 → 16:16:16:16 → 565) with corresponding base/pitch changes.

- **Dependencies / integration role**
  - Depends on freedreno trace decoder/register database naming (decoded symbolic fields).
  - Functions as a **reference artifact** for regression/crash reproduction in `freedreno/tests/reference`, not executable logic itself.
  - Likely consumed by replay/compare tooling in the test pipeline to validate command-stream correctness.

- **Risks / fragility**
  - Hardware-specific unknown bits (`UNK20/22/28`) and tiling modes can make replay sensitive.
  - Off-by-one boundary risk around `HEIGHT=65` with max `SRC_Y=64`.
  - Cross-format/color-swap transitions (`WXYZ` vs `WZYX`) are easy failure points.
  - Large repetitive logs are hard to diff manually; subtle regressions can hide.

- **Study notes**
  - Good next pass: segment by phase boundary and track `(format, pitch, base delta, y-range)` per draw block.
  - Correlate this chunk with adjacent chunks to locate exact pre-crash/pre-fetch transition point and whether failure follows a specific format switch.
