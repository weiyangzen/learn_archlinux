# Research: sources/graphics/mesa/src/freedreno/tests/reference/fd-clouds.log

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/tests/reference/fd-clouds.log`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/fd-clouds.log/chunk-d0616704a1c5-00001-of-00002_research.md` |
| 2 | 262144-438757 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/fd-clouds.log/chunk-d0616704a1c5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d0616704a1c5-00001-of-00002`

## `sources/graphics/mesa/src/freedreno/tests/reference/fd-clouds.log` (chunk `d0616704a1c5-00001-of-00002`)

### Purpose
This chunk is a decoded Adreno A6xx (`gpu_id: 630`) command stream reference log used by Freedreno tests. It captures one frame/pass sequence in detail (register programming, IB execution, draw, resolve, and synchronization), so future runs can be compared for regressions.

### Important symbols and configuration
- Command processor flow is dominated by `CP_EVENT_WRITE`, `CP_SET_DRAW_STATE`, `CP_INDIRECT_BUFFER`, `CP_DRAW_INDX_OFFSET`, `CP_LOAD_STATE6_*`, `CP_WAIT_*`, `CP_COND_WRITE5`, `CP_REG_TEST`, `CP_MEM_TO_REG`, `CP_REG_TO_MEM`.
- Pipeline setup is explicit for GRAS/RB/VPC/PC/VFD/SP/TPL1/HLSQ/UCHE blocks.
- Render target setup shows one color RT:
  - `RB_MRT[0]`: `FMT6_8_8_8_X8_UNORM`, linear tile mode, base `0x1125000`.
  - No depth/stencil surface (`DEPTH6_NONE`, stencil mostly disabled).
- Binning configuration is prominent:
  - `BINW=544`, `BINH=480`, VSC grid `NX=4`, `NY=3`, pipe configs populated for 12 bins.
  - Explicit binning markers/events: `RM6_BIN_VISIBILITY`, `VSC_BINNING_START/END`.
- Geometry state includes a minimal VS (essentially end+nops) and a full FS path later.
- Fragment shader state in this chunk includes a large FS program (`SP_PS_INSTR_SIZE=88`, shaderdb dump ~2414 instructions with heavy trig/math flow).

### Dependencies
- Depends on Freedreno’s register/opcode decoder naming and A6xx packet semantics.
- Depends on GMEM/binning architecture behavior (VSC, RB resolve, CCU resolve events).
- Implicitly tied to specific GPU generation/features (A6xx; many `UNKNOWN_*`/ECO/chicken bits are hardware-tuned).

### Integration role
- Serves as golden/reference output for `freedreno/tests/reference` comparisons.
- Verifies not just final rendering behavior but exact low-level command emission order, register values, and synchronization barriers across binning/render/resolve phases.
- Captures state-group wiring (`GROUP_ID` blocks 0/1/2/…/23) that driver emitters must preserve.

### Risks and fragility
- Highly brittle to benign driver changes (packet ordering, scratch writes, perf knobs), causing noisy diffs.
- Contains many hardware-specific magic values and unknown registers (`*_UNKNOWN_*`, ECO/chicken bits), which are hard to reason about and easy to regress.
- GPU virtual addresses are run-specific and can distract from semantic diffs.
- Chunk is truncated mid-stream, so full frame completion and later passes are not visible here.

### Study notes
- Read this log in phases: global init -> binning pass setup -> IB draw-state programming -> draw -> binning end -> render pass/resolve -> sync/poll.
- `CP_SCRATCH[5..7]` writes act as useful breadcrumbs for phase transitions.
- `CP_COND_WRITE5` burst over `0xc58..0xc83` style registers looks like conditional status/counter capture before `CP_MEM_TO_REG`/`CP_REG_TO_MEM` predicate flow.
- For analysis, focus on semantic anchors (`SET_MARKER`, `SET_MODE`, draw packet fields, RT/depth config, resolve ops) rather than absolute addresses.

### Chunk 2: `chunk-d0616704a1c5-00002-of-00002`

## CHUNK Notes: `sources/graphics/mesa/src/freedreno/tests/reference/fd-clouds.log` (bytes `262144-438757`)

### Purpose
This chunk is the tail of a Freedreno A6xx reference command-stream capture for `fd-clouds`, showing:
- Final fragment shader ISA dump (including duplicated decoded blocks),
- Draw-state programming for raster/PS output,
- Tiled bin-render execution and resolve passes,
- End-of-frame synchronization/markers.

### Important symbols and configuration
- Fragment shader:
  - `SP_PS_BASE = 0x1013000`, `SP_PS_INSTR_SIZE = 88` (large PS program).
  - Shader stats: `2414 instr`, `1114 nops`, `1300 non-nops`, heavy `sin/cos/mad/floor` usage.
  - Uses many constants (`c8..c28`) loaded via `CP_LOAD_STATE6_FRAG` direct constant blocks.
- Vertex stage:
  - `SP_VS_BASE = 0x1012000`, trivial shader (`end` only), so workload is PS-driven.
- Render targets/blend:
  - `RB_PS_MRT_CNTL = MRT 1`, `SP_PS_MRT_CNTL = MRT 1`, output mapped to `r1.x`.
  - `RB_MRT[n].CONTROL = ROP_COPY | COMPONENT_ENABLE=0xf` across MRT0..7.
  - Blending effectively disabled (`SP_BLEND_CNTL ENABLE_BLEND=0`), with dither enabled in RB.
- Depth/stencil:
  - Depth/stencil tests configured to `FUNC_NEVER`; no depth buffer format (`DEPTH6_NONE`).
  - Early-Z mode fields are programmed, but functional depth/stencil path is effectively off.
- Geometry/input:
  - One VFD vertex buffer (`FMT6_32_32_32_FLOAT`, stride 12), auto-indexed `TRISTRIP`, 4 indices.
- Tiling/binning:
  - Repeated `RM6_BIN_RENDER_START/END/RESOLVE` cycles.
  - Bin size `544x480`, with window/scissor offsets stepping `X=0, 544, 1088, 1632` (4 horizontal bins for 2160 width).
- Resolve:
  - `CP_INDIRECT_BUFFER` to `0x1116130` programs `RB_RESOLVE_*`.
  - Resolve target is linear `FMT6_8_8_8_X8_UNORM` at `0x1125000`, pitch `8704`.

### Dependencies and integration role
- Depends on A6xx packet/register protocol (`CP_*`, `GRAS_*`, `RB_*`, `SP_*`, `VPC_*`, `VFD_*`).
- Serves as a golden reference log for CI/regression in Freedreno tests: validates packet ordering, register state, and disassembly formatting against expected output.
- Integrates shader compiler output (IR3 ISA), state emission, binning control, and resolve sequencing into one reproducible trace.

### Risks / fragility points
- High brittleness: tiny backend changes (scheduler, disasm formatting, sat syntax, nop placement) can churn this file.
- Massive PS instruction stream and repeated trig/noise patterns are hard to audit manually.
- Frequent phase control via `CP_SCRATCH` and conditional packet execution (`CP_REG_TEST`/`CP_COND_REG_EXEC`) can hide subtle ordering bugs.
- Duplicate disassembly sections in the log increase review noise and make diff triage harder.

### Study notes
- Track label flow in PS (`l170`, `l1248`, `l1261`, `l1298`) to separate main path vs fallback/termination.
- Build a constant-slot map from `CP_LOAD_STATE6_FRAG` values to `c8+` uses; this explains most magic numbers in turbulence/noise math.
- For pipeline understanding, read per-bin loop as:
  `SET_MARKER(render start) -> set bin/scissor/window offsets -> draw IB -> resolve IB -> marker transitions`.
- Use `CP_SCRATCH[6]/[7]` increments as phase breadcrumbs when aligning this chunk with earlier/later command-stream segments.
