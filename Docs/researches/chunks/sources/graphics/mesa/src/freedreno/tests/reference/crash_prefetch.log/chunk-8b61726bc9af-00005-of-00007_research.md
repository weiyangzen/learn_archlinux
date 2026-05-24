### CHUNK Notes — `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (bytes `1048576-1310720`)

**Purpose**
- This chunk is a decoded GPU command trace segment (Adreno/freedreno style) focused on repeated `CP_BLIT` packets with `OP = BLIT_OP_SCALE`.
- It appears to be part of a reproducible reference log for a crash/prefetch issue, showing deterministic register programming across many draws (`draw[252]` onward).

**Important symbols / configuration observed**
- Core packet flow: repeated `CP_BLIT` in `RM6_DIRECT_RENDER`, with one visible `CP_INDIRECT_BUFFER` handoff.
- Main register groups:
  - `GRAS_A2D_*` (source rect, destination rect, scissor, blit control)
  - `RB_A2D_*` (dest buffer config/base/pitch, clear color, pixel control)
  - `TPL1_A2D_SRC_TEXTURE_*` (source texture info/base/size/pitch)
  - `SP_A2D_OUTPUT_INFO` (output format)
- Recurrent geometry/config:
  - Source X fixed (`XMIN=0`, `XMAX=62`), source Y scanned line-by-line (`0..64` windows).
  - Scissor mostly fixed (`TL=0,0`, `BR=62,64`).
  - Destination X window shifts per draw; clipping likely relied upon.
- Format phases in this chunk:
  1. `FMT6_5_6_5_UNORM`
  2. `FMT6_16_16_UNORM`
  3. `FMT6_16_16_16_16_UNORM`
- Tiling/sampling is stable: tiled raster mode, `MSAA_ONE`, linear destination tile mode, tiled source mode.

**Dependencies / coupling**
- Depends on freedreno packet/register decode tables and Adreno A2D BLIT semantics (GRAS/RB/TPL/SP blocks).
- Depends on command processor behavior for indirect buffers and state carry-over between sequential BLITs.

**Integration role in repo/tests**
- Serves as a golden/reference execution trace for regression/debug of a GPU crash path.
- Useful for comparing driver command streams and checking whether format transitions, address stepping, and clipping behavior changed.

**Risk signals in this chunk**
- High-risk pattern: very long BLIT sequence with tiny per-draw state deltas (easy to break with subtle state leakage).
- Repeated format transitions plus reused/nearby memory regions increase risk of stale metadata/prefetch mismatch.
- Many draws use shifting destination rectangles against fixed scissor, suggesting heavy edge clipping; classic area for off-by-one/prefetch faults.
- `DEST_BUFFER_PITCH` frequently `0` while base addresses advance manually; if interpretation changes across formats/hardware, corruption or fault risk rises.
- Presence of unknown bitfields (`UNK20`, `UNK22`, `UNK28`) means part of behavior is opaque.

**Study notes**
- Track phase boundaries by `*_BLT_CNTL` and `*_DEST_BUFFER_INFO` format changes.
- Validate per-draw base-address stride against bytes-per-pixel for each format phase.
- Compare first/last draw of each phase to detect state not reprogrammed on transitions.
- If reproducing crash, focus on clipped edge draws and immediate draws after each format switch.
