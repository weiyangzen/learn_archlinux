### CHUNK: `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (chunk-8b61726bc9af-00006-of-00007)

**Purpose**
- This chunk is a GPU command/reference trace segment for Freedreno A2D blit testing.
- It records repeated `CP_BLIT` packets (`BLIT_OP_SCALE`, `RM6_DIRECT_RENDER`) with per-draw register snapshots (`draw[382]` through at least `draw[512]`).

**Important symbols/configuration observed**
- Core packet/opcode:
  - `CP_BLIT` with `{ OP = BLIT_OP_SCALE }`
- A2D state groups:
  - `GRAS_A2D_*` (source window, destination window, scissor, BLT control)
  - `RB_A2D_*` (destination buffer format/base/pitch, clear color)
  - `SP_A2D_OUTPUT_INFO`
  - `TPL1_A2D_SRC_TEXTURE_*` (source texture format/base/size/pitch)
- Stable geometry pattern:
  - `SRC_XMIN=0`, `SRC_XMAX=62`, `SRC_TEXTURE_SIZE WIDTH=63 HEIGHT=65`
  - `SRC_YMIN/YMAX` increments per draw (scanline-like progression)
  - `DEST_TL/DEST_BR` X offsets cycle (0..15 style pattern), while scissor stays fixed (`SCISSOR_BR X=62 Y=64`)
- Format phases in this chunk:
  1. `FMT6_16_16_16_16_UNORM` with float path (`IFMT = R2D_FLOAT32`)
  2. `FMT6_32_UINT` with integer path (`IFMT = R2D_INT32`, `OUTPUT_IFMT_2D_UINT`)
  3. `FMT6_8_8_8_8_UNORM` with sRGB flags (`R2D_UNORM8_SRGB`, `SRGB` bits in RB/SP/TPL1)

**Dependencies / integration role**
- Depends on Freedreno register definitions and packet decoder conventions (A6xx-style register naming).
- Acts as a golden/reference log for test comparison (expected command stream/state transitions), not executable source logic.
- Integrates with test tooling that checks register deltas (`!+`, `+`) and packet ordering.

**Risks / anomaly cues in this chunk**
- Frequent `DEST_BR` values exceed scissor X (`DEST_BR` up to 77 vs `SCISSOR_BR X=62`), implying heavy clipping behavior; potential bug surface if clipping/scaling is wrong.
- `SRC_YMAX` reaches 64 while texture height is 65; boundary handling is critical (off-by-one risk in drivers/tests).
- `RB_A2D_DEST_BUFFER_PITCH` often `0`; interpretation relies on hardware semantics for chosen tile mode/format.
- Presence of `UNK20/UNK22` bits in texture info means undocumented fields may affect reproducibility.

**Study notes**
- Treat this as a deterministic multi-format sweep over the same source extent with changing destination offsets.
- For debugging, compare phase transitions (float16-unorm -> uint32 -> unorm8_srgb) and verify that:
  - output IFMT matches format class,
  - base-address increments are consistent with bytes-per-pixel,
  - scissor clipping is honored across shifted destinations.
- Since this is a chunked partial view, conclusions about crash root cause require adjacent chunks (before/after this region).
