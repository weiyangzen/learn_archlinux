# Research: sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log/chunk-7ce1a9f1dd09-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log/chunk-7ce1a9f1dd09-00002-of-00003_research.md` |
| 3 | 524288-599974 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log/chunk-7ce1a9f1dd09-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7ce1a9f1dd09-00001-of-00003`

## CHUNK Notes: `sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log` (bytes `0-262144`)

### Purpose
This chunk is a **reference GPU command stream trace** for `es2gears` on freedreno (`gpu_id: 330`), capturing low-level CP packet traffic and register programming for one fence/frame sequence. It appears intended for **driver regression comparison** rather than human-authored logic.

### Important symbols/configuration seen
- Command packets: `CP_INVALIDATE_STATE`, `CP_EVENT_WRITE`, `CP_DRAW_INDX`, `CP_LOAD_STATE`, `CP_REG_RMW`, `CP_WAIT_FOR_IDLE`, `CP_INDIRECT_BUFFER_PFD`, `CP_NOP`.
- Render/binner setup:
  - `RB_RENDER_CONTROL` enables GMEM path with bin width (`BIN_WIDTH=160`, `ENABLE_GMEM`).
  - `VSC_BIN_SIZE` and `VSC_PIPE[*]` configure binning; only pipe 0 is active in this excerpt.
  - Frame/depth targets set via `RB_FRAME_BUFFER_DIMENSION` (`300x300`), `RB_MRT[0].BUF_INFO` (`R8G8B8A8` tiled), `RB_DEPTH_INFO` (`DEPTHX_16`).
- Shader state:
  - Early minimal shader pass (`VS/FS length=1`) then later “real” pass (`VS length=36`, `FS length=4`).
  - `CP_LOAD_STATE` loads VS/FS instruction blobs from GPU addresses and pushes VS constant data (matrix-like float block + material/light-like values).
- Vertex fetch/decode:
  - `VFD_FETCH`/`VFD_DECODE` switch from single attribute/stride 12 to multi-attribute/stride 24.
- Draw pattern:
  - Large repeated `DI_PT_TRISTRIP` `CP_DRAW_INDX` batches with rolling `VFD_INDEX_MIN/MAX/OFFSET` windows and mostly `NUM_INDICES` 4 or 7.
  - `CP_SCRATCH_REG5/6/7` monotonic markers appear around draws (likely trace/debug checkpoints).

### Dependencies
- Depends on freedreno/A3xx packet/register definitions for decode readability.
- Depends on test harness outputs from `freedreno/tests/reference` and the `es2gears` workload.
- Uses GPU memory addresses for shaders/constants/VSC buffers supplied by runtime allocation.

### Integration role
- Acts as a **golden/reference trace** for CI/manual diffing when command emission changes.
- Helps validate correct programming order across CP, UCHE invalidation, shader load, VFD config, and repeated draw submission.

### Risks / caveats
- Contains many `UNKNOWN_*` registers (`0x0C3D`, `0x0E43`, `0x0EE0`, `0x0F03`), so semantics are partially opaque.
- Frequent `NEEDS WFI` warnings around scratch writes suggest ordering/synchronization sensitivity.
- GPU virtual addresses and scratch counters are volatile across runs; naive diffing can be noisy.
- This is only chunk `1/3`; end-of-frame behavior and teardown are not visible here.

### Study notes
- Best way to read this chunk is by phases:
  1. Global state init + cache/binner setup.
  2. Small bootstrap draw(s) and scissor/viewport setup.
  3. Full shader/constant load.
  4. Long indexed tristrip draw loop with repeating state template and changing index windows.

### Chunk 2: `chunk-7ce1a9f1dd09-00002-of-00003`

## CHUNK Notes — `sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log` (chunk-7ce1a9f1dd09-00002-of-00003)

### Purpose
This chunk is a decoded Adreno A320 command stream segment from the `es2gears` reference run, showing sustained indexed draw submission (`CP_DRAW_INDX`) plus periodic shader-state refreshes. It appears to capture the middle of a frame or repeated frame pattern rather than setup/teardown.

### Important symbols and configuration
- Draw packet pattern:
  - `CP_DRAW_INDX` with `PRIM_TYPE = DI_PT_TRISTRIP`
  - `SOURCE_SELECT = DI_SRC_SEL_AUTO_INDEX`
  - `NUM_INDICES` alternates mainly between `4` and `7`
  - `NUM_INSTANCES = 0` (non-instanced path)
- Index window programming before each draw:
  - `VFD_INDEX_MIN / VFD_INDEX_MAX / VFD_INDEX_OFFSET` advance in small ranges
  - `PC_RESTART_INDEX = 0xffffffff` consistently set
- Reused fixed state:
  - `PC_VERTEX_REUSE_BLOCK_CNTL = 0xb`
  - frequent `CP_WAIT_FOR_IDLE`
- Tracking/debug registers:
  - `CP_SCRATCH_REG5` and `CP_SCRATCH_REG7` increment monotonically, acting like CPU/GPU progress markers
  - many writes flagged with `NEEDS WFI`
- Periodic state reload sequence:
  - `UCHE_CACHE_INVALIDATE{0,1}_REG` (`ENTIRE_CACHE`)
  - `CP_LOAD_STATE` to `SB_VERT_SHADER` constants (`NUM_UNIT = 20`, then `NUM_UNIT = 2`)
  - `VFD_FETCH`/`VFD_DECODE` reprogrammed for two vertex attributes (`VFMT_32_32_32_FLOAT`, stride `24`)
  - vertex buffer base changes observed (`0x127ee000` then `0x127f0000`)

### Dependencies and integration role
- Depends on freedreno packet decoding conventions and Adreno register semantics.
- Serves as a golden/reference trace for Mesa freedreno test validation (command ordering, state transitions, draw decomposition).
- Integrates as evidence of how GLES2 `es2gears` geometry is lowered into many small strip draws and periodic constant updates.

### Risks / correctness concerns
- Very high command churn (`WAIT_FOR_IDLE` + per-draw index reprogramming) may mask performance regressions if reused as a “normal” workload baseline.
- Full UCHE invalidations around constant loads are heavy; unexpected frequency could indicate conservative synchronization.
- Any parser/analyzer that assumes one-time vertex format setup will fail on this trace because fetch/decode state is rebound mid-stream.

### Study notes
- Treat this as a repetitive motif:
  1. scratch writes
  2. wait-for-idle
  3. index window update
  4. draw(4/7)
  5. occasionally: cache invalidate + VS constant reload + VFD rebinding
- For deeper understanding, correlate draw ranges (`VFD_INDEX_*`) with original gear mesh batches to see why strips are split into 4/7 index groups.

### Chunk 3: `chunk-7ce1a9f1dd09-00003-of-00003`

### `sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log` (chunk `00003-of-00003`)

**Purpose**
- Tail of an Adreno A320 freedreno reference command-stream trace for `es2gears`.
- Captures late-frame indexed geometry draws, then GMEM resolve/copy passes, and final fence progression.

**Important symbols/configuration observed**
- Repeated draw packet pattern:
  - `CP_DRAW_INDX` with `DI_PT_TRISTRIP`, `DI_SRC_SEL_AUTO_INDEX`, small `NUM_INDICES` windows (mostly `4`, some `7`), draws `263..280`.
  - Per-draw index window updates via `VFD_INDEX_MIN/MAX/OFFSET` (monotonic ranges from `256` up to `339` in this chunk).
- Synchronization/hazard markers:
  - Frequent `CP_WAIT_FOR_IDLE`.
  - Many writes flagged `NEEDS WFI` (notably `CP_SCRATCH_REG5/6/7`, `VFD_PERFCOUNTER0_SELECT`, `RB_FRAME_BUFFER_DIMENSION`, `CP_REG_RMW` on `RB_RENDER_CONTROL`).
- Resolve/copy phase setup:
  - `RB_MODE_CONTROL` toggles between `RB_RESOLVE_PASS` and `RB_RENDERING_PASS`.
  - `RB_COPY_CONTROL` switches between `RB_COPY_DEPTH_STENCIL` and `RB_COPY_RESOLVE`.
  - `CP_DRAW_INDX` with `DI_PT_RECTLIST` and `NUM_INDICES=2` (draws `281..284`) used as full-surface blit/resolve primitives.
- Shader/pipeline minimal-state programming for resolve draws:
  - `CP_LOAD_STATE` for VS/FS (`SB_VERT_SHADER`, `SB_FRAG_SHADER`) with `INSTRLENGTH=1`.
  - `HLSQ_*`, `SP_*`, `VPC_*`, `VFD_*` configured to minimal passthrough-style attributes/outputs.
- Render target/scissor/window details:
  - Framebuffer/scissor around `300x300` (`RB_FRAME_BUFFER_DIMENSION`, `GRAS_SC_*`).
  - `RB_WINDOW_OFFSET` and screen scissor X offset `160` indicate partial-tile/windowed pass behavior.

**Dependencies**
- Depends on freedreno packet/reg decode tables to render human-readable register fields/opcodes.
- Depends on GPU memory addresses already allocated earlier in the log (`0x117e*`, `0x127e*`, `0x1283*`, `0x1286*` buffers/shaders).
- Implicit dependency on prior IB/state setup; this chunk is not standalone.

**Integration role in overall run**
- Represents end-of-frame execution:
  - Final geometry strip batches.
  - Depth/stencil and color resolve/copy from GMEM/tiled render targets to linear destinations.
  - Fence completion sequence (`fence=277` through `339`) confirming queued command retirement.

**Risks / what to watch**
- High sensitivity to ordering: `NEEDS WFI` lines imply hazard-prone spots if barriers are altered.
- `CP_REG_RMW` bitmask updates on `RB_RENDER_CONTROL` are brittle; wrong masks can silently corrupt pass mode.
- Resolve correctness depends on exact `RB_COPY_*` format/pitch/base consistency (`R8G8` depth-stencil copy vs `R8G8B8A8` color resolve).
- Repeated reprogramming of near-identical state suggests potential perf overhead but likely intentional for test determinism.

**Study notes**
- Use this chunk to map freedreno’s resolve pipeline structure: `render pass -> resolve pass -> rect draw`.
- Track `draw[n] register values` blocks as compact “effective state snapshots” for regression diffing.
- Scratch register increments (`CP_SCRATCH_REG5/6/7`) are useful temporal markers to align command phases and IB boundaries.
