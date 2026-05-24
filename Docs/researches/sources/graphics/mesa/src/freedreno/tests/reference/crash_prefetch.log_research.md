# Research: sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log/chunk-8b61726bc9af-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log/chunk-8b61726bc9af-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log/chunk-8b61726bc9af-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log/chunk-8b61726bc9af-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log/chunk-8b61726bc9af-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log/chunk-8b61726bc9af-00006-of-00007_research.md` |
| 7 | 1572864-1633396 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log/chunk-8b61726bc9af-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8b61726bc9af-00001-of-00007`

### Chunk Notes: `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (bytes `0-262144`)

#### Purpose
This chunk is a **reference GPU crash/hang snapshot** for freedreno (A6xx) captured during a Vulkan CTS run (`deqp-vk`, test case `dEQP-VK.renderpass2...roll.46`). It records kernel/driver state, ringbuffer and BO mappings, GMU HFI exchanges, full register dumps, CP indexed state, and shader block memory.

#### Important symbols / configuration seen
- Environment:
  - `kernel: 5.19.0-rc6+`, `module: msm`, `comm: deqp-vk`
  - `chip_id=0x6010800`, `revision: 618 (6.1.8.0)` (A6xx family)
- Queue progress:
  - Ring `id 0`: `last-fence 252991`, `retired-fence 252990` (one in-flight fence)
  - CP RB pointers eventually equal (`CP_RB_RPTR == CP_RB_WPTR == 0x53`) despite many busy bits
- GMU/HFI protocol traces:
  - `H2F_MSG_INIT`, `FW_VERSION`, `PERF_TABLE`, `BW_TABLE`, `TEST`
  - Matching `F2H_MSG_ACK` messages
- Crash-state registers:
  - `RBBM_STATUS` shows many busy units (`CP_BUSY`, `RB_BUSY`, `UCHE_BUSY`, etc.)
  - `CP_SQE_STAT`: `PC=0x0deb`, packet `CP_DRAW_INDX_OFFSET`
  - `CP_IB1_BASE` nonzero and `CP_IB1_REM_SIZE` substantial; `IB2_REM_SIZE=0`
- Sentinel/poison patterns:
  - Many `deadbeef`, `deafbead`, and `babeface` values in GMU/SP/HLSQ/shader areas
  - Indicates intentionally marked invalid/unknown/unreadable regions in crash capture
- State machine/event traces:
  - `CP_MEMPOOL` cluster logs show repeated `CP_EVENT_START/END` and flush/invalidate transitions (state IDs `0x20`..`0x26`)
  - RB MRT setup for multiple color formats and CCU flush event commands

#### Dependencies
- Depends on:
  - Linux `msm`/KGSL-style crash-dump support
  - Freedreno A6xx register decode tables and packet decoders
  - GMU firmware/HFI message format knowledge
- Practical consumers:
  - Mesa freedreno test/reference comparison tooling
  - Driver debugging scripts and manual triage workflows

#### Integration role
This file is a **golden/reference artifact** in `tests/reference`, used to:
- preserve a known crash signature,
- validate dump format stability,
- support regressions in prefetch/crash handling and decode tooling.

#### Risks / caveats
- Highly hardware + firmware + kernel specific; values are not portable.
- Large portions are volatile (addresses, counters, perf counters), so strict byte-equality is brittle unless masked.
- This is only chunk 1/7; root-cause context may be in later sections (fault decode, additional blocks).
- Sentinel-filled regions can be misread as real state if not treated as invalid placeholders.

#### Study notes
- Start triage from `CP_SQE_STAT PC=0x0deb` and correlate with `CP_UCODE_DBG_DATA` instruction stream.
- Use event/state IDs (`0x20`..`0x26`) to reconstruct the last flush/invalidate sequence.
- Separate deterministic config (formats, control bits, HFI table structure) from nondeterministic telemetry (addresses/counters).
- Track all `deadbeef/deafbead/babeface` fields as “unknown/poisoned” during automated analysis.

### Chunk 2: `chunk-8b61726bc9af-00002-of-00007`

### CHUNK Notes: `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (chunk `8b61726bc9af-00002-of-00007`)

**Purpose**
- This chunk is a decoded A6xx GPU crash/reference trace for freedreno tests, showing mid-run state snapshots plus debugbus command-stream decode.
- It captures per-cluster register state (`GRAS`, `RB/PS`, `VPC/VFD/PC`, `SP_*`) for two contexts and a long CP packet sequence (IB nesting, draw-state groups, blits, resolves, cache events).

**Important symbols/configuration seen**
- Repeated dual-context dumps (`context: 0` and `context: 1`) with mostly mirrored state.
- Render-target setup is MRT-heavy: active RT0-RT3 with formats including `FMT6_5_6_5_UNORM`, `FMT6_16_16_16_16_UNORM`, `FMT6_16_16_UNORM`, and later `FMT6_16_16_16_16_SNORM`.
- Frequent 2D/resolve path: `CP_BLIT`, `CCU_RESOLVE`, `PC_CCU_FLUSH_*`, `PC_CCU_INVALIDATE_*`, `CACHE_INVALIDATE`, `CP_WAIT_FOR_IDLE`.
- Shader loads via `CP_LOAD_STATE6_GEOM/FRAG`; tiny VS and short FS programs are disassembled inline.
- `SP_PS_INITIAL_TEX_LOAD[*]` uses `TEX_PREFETCH_UNK0` commands (relevant to filename `crash_prefetch`).
- Multiple `deadbeef` values appear in HLSQ/TPL1-related fields (likely sentinels/poison markers).
- Warnings: `64b discontinuity` around `RB_COLOR_FLAG_BUFFER` address pairs indicate malformed/incomplete 64-bit register sequencing in captured stream.

**Dependencies / decoding assumptions**
- Depends on freedreno packet/register decoders and A6xx register database for symbolic field expansion.
- Semantic interpretation relies on CP packet formats (`CP_SET_DRAW_STATE`, `CP_INDIRECT_BUFFER`, `CP_COND_REG_EXEC`, etc.) and stage-specific blocks (`HLSQ`, `SP`, `VPC`, `RB`, `GRAS`).

**Integration role in repo/tests**
- Acts as a golden/reference artifact for regression testing decoder output and crash-analysis tooling.
- Useful for verifying that command-stream parsing and register pretty-printing remain stable across code changes.

**Risks / red flags in this chunk**
- Many clearly invalid-looking values (huge viewport/scissor numbers, odd VFD buffer addresses/strides, `d0d0d0d0` constants) suggest poisoned/uninitialized/corrupted state.
- Partial-chunk view means causality is incomplete; this is state-heavy evidence, not definitive root cause by itself.
- Repeated near-duplicate context blocks can hide subtle deltas unless diffed mechanically.

**Study notes**
- Focus follow-up on prefetch path: `SP_PS_INITIAL_TEX_LOAD*`, FS `CP_LOAD_STATE6_FRAG`, and the transition into repeated `CP_BLIT` passes.
- Track address lineage for MRT/flag buffers (`0x100095000`, `0x10009c000`, `0x1000af000`, `0x1000b6000`, `0x1000bf000`) across resolve/store/clear operations.
- Compare context 0 vs 1 at the first non-identical viewport/scissor and bindless descriptor entries to isolate corruption onset.

### Chunk 3: `chunk-8b61726bc9af-00003-of-00007`

## CHUNK Notes: `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (bytes 524288–786432)

### Purpose
This chunk is a decoded Adreno A6xx command-stream segment used as a **reference crash trace**. It captures GPU state programming and draw/blit sequences around an explicitly marked `ESTIMATED CRASH LOCATION!`, likely for regression/debug of a prefetch-related fault in freedreno tests.

### Important symbols and configuration
- **Crash marker and control flow**
  - `ESTIMATED CRASH LOCATION!`
  - Nested `CP_INDIRECT_BUFFER`, `CP_COND_REG_EXEC`, `CP_SET_DRAW_STATE`, `CP_EVENT_WRITE`, `CP_WAIT_FOR_IDLE`.
- **Render/fragment state**
  - MRT setup via `RB_MRT[*]`, `SP_PS_MRT[*]`, `RB_PS_MRT_CNTL`, `SP_PS_OUTPUT[*]`.
  - Mixed color formats appear in one pass: `FMT6_16_16_16_16_UNORM`, `FMT6_5_6_5_UNORM`, `FMT6_16_16_UNORM`, `FMT6_16_16_16_16_SNORM`, `FMT6_32_UINT`.
- **Shader payloads**
  - Minimal VS and compact PS disassembly shown via `SP_VS_BASE`, `SP_PS_BASE`, and `CP_LOAD_STATE6_*`.
  - PS includes type conversions/bitwise compares and writes to multiple MRT outputs.
- **A2D blit phase**
  - Long repeated `CP_BLIT (BLIT_OP_SCALE)` sequence.
  - Registers repeatedly updated: `GRAS_A2D_*`, `RB_A2D_*`, `TPL1_A2D_*`, `SP_A2D_OUTPUT_INFO`.
  - Two visible format phases:
    1. `FMT6_16_16_16_16_UNORM`
    2. `FMT6_5_6_5_UNORM` with different IFMT and flag-buffer usage.

### Dependencies
- Depends on freedreno/MSM packet decoding conventions (A6xx register names, CP opcode decoding).
- Implicit dependency on GMEM/SYSMEM render paths and draw-state group tables (`GROUP_ID` blocks).
- Relies on tool-generated symbolic decode (not raw ringbuffer only).

### Integration role
- Functions as a **golden/reference trace artifact** for test comparison and failure triage.
- Provides low-level evidence for state transitions across:
  - render setup,
  - draw-state rebinding,
  - cache flush/invalidate ordering,
  - tiled A2D resolve/copy loops.

### Risks / likely fault surfaces
- **State mismatch risk:** MRT format and output typing transitions (including `FMT6_32_UINT`) are dense and easy to desynchronize between SP/RB programming.
- **Conditional execution complexity:** `CP_COND_REG_EXEC` with GMEM/SYSMEM flags can hide path-specific bugs.
- **Blit loop fragility:** hundreds of near-identical blits with varying source Y/destination base offsets increase risk of off-by-one/stride/flag-buffer mistakes.
- **Ambiguity risk:** addresses are runtime-specific; chunk starts mid-stream, so causal context before crash is partial.

### Study notes
- Focus first on the span from `ESTIMATED CRASH LOCATION!` through the immediate `CP_SET_DRAW_STATE` groups and first `CP_BLIT` transition.
- Compare `SP_PS_MRT[*]` vs `RB_MRT[*].BUF_INFO` format/typing consistency at each phase switch.
- Track `RB_COLOR_FLAG_BUFFER[*]` and `TPL1_A2D_SRC_TEXTURE_FLAG_*` changes during format transition to `5_6_5`.
- Validate cache/event ordering (`PC_CCU_FLUSH_*`, `CACHE_INVALIDATE`, `WAIT_FOR_IDLE`) before and between long blit runs.

### Chunk 4: `chunk-8b61726bc9af-00004-of-00007`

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

### Chunk 5: `chunk-8b61726bc9af-00005-of-00007`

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

### Chunk 6: `chunk-8b61726bc9af-00006-of-00007`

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

### Chunk 7: `chunk-8b61726bc9af-00007-of-00007`

## CHUNK: `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (chunk `...00007-of-00007`)

### Purpose
This tail chunk captures the end of a Freedreno reference trace: a long sequence of `CP_BLIT` packets (`BLIT_OP_SCALE`, draws ~513–540), followed by cache/CCU flush/invalidate events, idle wait, and register-to-memory snapshots.  
It appears to validate/record a 2D blit pattern near completion of a test case related to prefetch/crash behavior.

### Important symbols/configuration observed
- Repeated control registers are stable across draws:
  - `GRAS_A2D_BLT_CNTL` / `RB_A2D_BLT_CNTL`: `FMT6_8_8_8_8_UNORM`, `IFMT=R2D_UNORM8_SRGB`, tiled raster mode.
  - `RB_A2D_DEST_BUFFER_INFO`: linear tile mode + sRGB + single sample.
  - `TPL1_A2D_SRC_TEXTURE_INFO`: `FMT6_8_8_8_8_UNORM`, `TILE6_3`, sRGB, `UNK20|UNK22`.
- Source texture is fixed:
  - `SRC_TEXTURE_BASE=0x1000da000`, size `WIDTH=63`, `HEIGHT=65`, `PITCH=256`.
- Per-draw varying fields:
  - `GRAS_A2D_SRC_YMIN/YMAX` step from 37 up to 64 (single-row sampling each draw).
  - `GRAS_A2D_DEST_TL/BR` X range shifts each draw (includes values exceeding scissor width).
  - `RB_A2D_DEST_BUFFER_BASE` increments mostly by `0x100` per draw.
- Scissor remains constant:
  - `TL(0,0)`, `BR(62,64)`.

### Dependencies and integration role
- Depends on Adreno packet semantics (`CP_BLIT`, `CP_EVENT_WRITE`, `CP_WAIT_FOR_IDLE`, `CP_REG_TO_MEM`) and GRAS/RB/TPL state layout.
- Integrates as a golden/reference execution log for Freedreno tests:
  - Blit wave executes.
  - Then explicit `PC_CCU_FLUSH_*`, `PC_CCU_INVALIDATE_*`, `CACHE_FLUSH_TS`, `CACHE_INVALIDATE`, `WAIT_FOR_IDLE`.
  - Final `CP_REG_TO_MEM` likely captures post-run register state/counters for validation.

### Risks / debugging signals in this chunk
- Destination coordinates frequently exceed scissor X max (`62`), relying on clipping behavior.
- `RB_A2D_DEST_BUFFER_PITCH` is `0` throughout; if not intentionally encoded, this is a potential hazard.
- Edge-of-texture access is exercised (`SRC_Y=64` with `HEIGHT=65`), good for boundary testing but high sensitivity area.
- Unknown bits (`UNK20`, `UNK22`) in source texture info may be relevant if behavior differs across GPU generations.

### Study notes
- This chunk is strongly patterned and likely generated by a deterministic sweep test.
- For crash-prefetch analysis, correlate:
  1. exact draw index where fault occurs (if any),
  2. `DEST_BUFFER_BASE` progression,
  3. boundary rows (`SRC_Y` near 64),
  4. behavior before vs. after flush/invalidate barrier sequence.
