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

