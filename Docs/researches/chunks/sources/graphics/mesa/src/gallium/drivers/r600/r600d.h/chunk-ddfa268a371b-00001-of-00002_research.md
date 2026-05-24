## CHUNK Notes — `sources/graphics/mesa/src/gallium/drivers/r600/r600d.h` (bytes 0–262144)

### Purpose
This chunk is a large hardware-definition header for the Gallium `r600` driver family (R6xx/R7xx/Evergreen-era AMD GPUs). It provides:
- PM4 packet opcodes (`PKT3_*`, packet field macros).
- Register addresses (`R_*`).
- Bitfield helpers for each register (`S_*` set/shift, `G_*` get/extract, `C_*` clear mask).
- Enum-like encoded values (`V_*`) for formats, modes, and pipeline behavior.

It is effectively a low-level contract between C driver code and GPU command stream/register programming.

### Important symbols/configuration
- Command stream primitives:
  - `PKT3_*` opcodes for draws, synchronization, predication, indirect buffers, events, DMA.
  - Packet builders/extractors: `PKT_TYPE_S/G`, `PKT_COUNT_S/G`, `PKT0(...)`, `PKT3_IT_OPCODE_*`.
- Register-space layout/ranges:
  - `R600_*_OFFSET/END`, `EG_*_OFFSET/END`, resource/sampler/const windows.
- Pipeline blocks covered heavily:
  - `SQ` (shader core/program resources/constants)
  - `SPI` (shader interpolator interface)
  - `VGT` (primitive assembly, draw initiation, streamout)
  - `PA/SC/SX` (clip/raster/scissor/AA/line/point state)
  - `CB` (color buffers/blend/masks/clear)
  - `DB` (depth/stencil/HiZ/HTILE)
  - `CP` (command processor coherence/sync/DMA)
  - `TA/TD` sampler/texture border and filtering controls.
- Shader/format encodings:
  - Color/depth format enums (`V_0280A0_*`, `V_028010_*`, `V_038004_*`), sampler filter/clamp modes, export/interp control.

### Dependencies
- No direct C function logic here; this header is consumed by r600 driver source files that emit PM4 and program registers.
- Depends on chip-generation gating in callers (many comments show r600-only vs r7xx/evergreen-only fields).
- Implicit dependency on strict macro naming convention across Mesa AMD headers/tools.

### Integration role
This file is central to:
- Building legal command buffers for draws/clears/copies/sync.
- Translating Gallium state into exact register writes.
- Encoding shader/resource/sampler state into HW-specific bit patterns.
- Managing cache/coherency and event sequencing correctness (flush/invalidate/waits).

### Risks / caveats observed in this chunk
- Very high duplication/repetition of macro blocks (same registers/macros repeated). This increases maintenance and drift risk.
- Mixed-generation fields in shared namespaces require careful runtime chip checks; wrong field use can cause hangs/corruption.
- Bitfield errors are high-impact and hard to debug (single wrong shift/mask breaks rendering subtly).
- The chunk appears truncated mid-definition at the end (`#define R_028E2C_PA_`), so this is not a complete-file view.
- In this partial text, `G_028818_VPORT_*` macros appear with unmatched parentheses; likely either transcription/chunk artifact or a latent typo requiring verification against full source.

### Study notes
- Read symbols by prefix:
  - `R_` register addr, `S_` setter shift helper, `G_` getter extract helper, `C_` clear mask, `V_` legal encoded value.
- For any render bug, trace in this order:
  1. packet opcode used (`PKT3_*`)
  2. target register (`R_*`)
  3. each packed field (`S_*` + chosen `V_*`)
  4. required flush/event ordering (`EVENT_*`, `CP_COHER_*`, `WAIT_*`).
- Treat this header as authoritative encoding data, not behavior; behavior lives in the call sites that compose these macros.
