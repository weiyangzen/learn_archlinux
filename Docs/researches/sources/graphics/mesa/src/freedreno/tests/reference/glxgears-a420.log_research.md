# Research: sources/graphics/mesa/src/freedreno/tests/reference/glxgears-a420.log

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/tests/reference/glxgears-a420.log`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/glxgears-a420.log/chunk-42a6c6c5c7ce-00001-of-00002_research.md` |
| 2 | 262144-315584 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/glxgears-a420.log/chunk-42a6c6c5c7ce-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-42a6c6c5c7ce-00001-of-00002`

### `sources/graphics/mesa/src/freedreno/tests/reference/glxgears-a420.log` (chunk `42a6c6c5c7ce-00001-of-00002`)

- **Purpose:** This is a decoded Adreno A420 command-stream reference log for a `glxgears` frame sequence, used as a golden trace for freedreno/Mesa test validation.
- **Scope in this chunk:** Captures initial global GPU state setup, one indirect buffer (`CP_INDIRECT_BUFFER`), many pipeline state changes, shader/constant uploads (`CP_LOAD_STATE4`), and repeated indexed draws (`CP_DRAW_INDX_OFFSET`), ending mid-stream.

- **Important symbols/configuration observed:**
  - Device/workload IDs: `gpu_id: 420`, process tags for X and `glxgears`.
  - Core CP opcodes: `CP_INVALIDATE_STATE`, `CP_SET_DRAW_STATE`, `CP_WAIT_FOR_IDLE`, `CP_LOAD_STATE4`, `CP_DRAW_INDX_OFFSET`, `CP_INDIRECT_BUFFER`.
  - Render target/depth setup: `RB_MRT[0]` as `RB4_R8G8B8A8_UNORM`, depth format `DEPTH4_24_8`, GMEM enabled via `RB_MODE_CONTROL`.
  - Tiling/binning: `VSC_BIN_SIZE`, `VSC_PIPE_CONFIG`, per-pipe data addresses/lengths indicate tiled GMEM path.
  - Vertex fetch/decode patterns: `VFD_FETCH`, `VFD_DECODE`, switching between 1-attribute and 2-attribute layouts (`BUFSTRIDE` 12 vs 24, `TOTALATTRTOVS` 4 vs 8).
  - Shader stages: repeated VS/FS uploads with small FS programs and larger VS programs; disassembly/stats blocks included.
  - Interpolation toggles: alternation between flat/basic and perspective-enabled paths (`GRAS_CNTL`, `RB_RENDER_CONTROL2`, `HLSQ_CONTROL_3`, `VPC_VARYING_INTERP[0]=0x55` vs `0`).

- **Dependencies and assumptions implied by the file:**
  - Depends on freedreno register/opcode decoder naming and Adreno A4xx packet semantics.
  - Depends on deterministic command emission order from Mesa/freedreno for this test workload.
  - Uses GPU virtual addresses (`0x10...`) and scratch counters as trace artifacts, not standalone executable input.

- **Integration role in repository/tests:**
  - Acts as a reference baseline for regression testing command-stream generation and state programming.
  - Useful for checking pipeline transitions across draw phases (clear/pass setup, geometry draws, shading mode changes).

- **Risks / fragility points:**
  - Many `UNKNOWN_*` registers make semantic intent partially opaque.
  - Embedded GPU addresses and scratch counters can be environment/allocator-sensitive if not normalized by tooling.
  - Large repetitive blocks increase maintenance cost and diff noise.
  - Literal constant payloads (including `d0d0d0d0` sentinel-like values) can be misread without surrounding test harness context.
  - This is only chunk 1/2; final synchronization/end-of-frame behavior is not visible yet.

- **Study notes for follow-up analysis:**
  - Track state in phases: global init → IB setup → per-draw state deltas.
  - Compare draw groups by `CP_SCRATCH[5]/[7]` markers; they segment repeated batches cleanly.
  - Correlate `CP_LOAD_STATE4` constant blocks with VS variants to identify per-object/per-pass matrix/material updates.
  - In chunk 2, confirm frame completion ops (flush/wait/fence behavior) and whether any late-state cleanup differs from earlier cycles.

### Chunk 2: `chunk-42a6c6c5c7ce-00002-of-00002`

### `sources/graphics/mesa/src/freedreno/tests/reference/glxgears-a420.log` (chunk `42a6c6c5c7ce-00002-of-00002`)

**Purpose**
- This chunk captures late-frame command stream activity for Freedreno `glxgears` reference output on A420-class hardware.
- It shows a full indexed geometry draw (`draw[18]`), then resolve/copy-style fullscreen rect draws (`draw[19]`, `draw[20]`), followed by fence progression.

**Important symbols/configuration**
- Main geometry draw:
  - `CP_DRAW_INDX_OFFSET`: `DI_PT_TRILIST`, 60 indices, 16-bit index buffer at `0x10bd1428`.
  - Depth enabled: `RB_DEPTH_CONTROL` uses `Z_TEST_ENABLE | Z_WRITE_ENABLE | FUNC_LESS`.
  - Raster/interp config: `GRAS_CNTL { IJ_PERSP }`, `RB_RENDER_CONTROL2 { IJ_PERSP_PIXEL }`.
  - Varyings: `VPC_ATTR TOTALATTR=4`, `SP_VS_PARAM_REG TOTALVSOUTVAR=1`.
- Shader payloads:
  - VS (`SB4_VS_SHADER`) is nontrivial (67 instr / 44 non-nops), with transform/lighting-like math and saturation ops.
  - FS (`SB4_FS_SHADER`) is minimal barycentric fetch shader (9 instr / 5 non-nops).
- Register deltas called out with `!+` are significant state transitions (for example `SP_FS_MRT[0]` from `r0.x` to `r0.z`, `HLSQ_CONTROL_3` changing `IJ_PERSP_PIXEL` source).
- Resolve/copy phase:
  - `RB_RENDER_CONTROL { DISABLE_COLOR_PIPE }`, `GRAS_SC_CONTROL { RB_RESOLVE_PASS }`.
  - `RB_COPY_CONTROL` + `RB_COPY_DEST_*` drive GMEM/system-memory copy.
  - Two rectlist draws (`NUM_INDICES=2`) copy to `0x10edc000` then `0x10f3c000`; second copy changes channel swap (`WZYX` -> `WXYZ`).

**Dependencies**
- Depends on Adreno packet protocol (`CP_*`) and blocks: `HLSQ`, `SP`, `GRAS`, `RB`, `VPC`, `VFD`, `UCHE`.
- Depends on prior state/chunks for full shader meaning and buffer provenance (`SP_*_OBJ_START` addresses, constants, vertex buffers).
- Uses synchronization markers via `CP_WAIT_FOR_IDLE` and `CP_SCRATCH[n]` progress codes.

**Integration role**
- Acts as a golden trace segment for Mesa Freedreno test/reference validation.
- Demonstrates end-to-end pipeline sequencing: 3D draw -> state pivot -> resolve/copy to linear targets -> fence emission.
- Fence spam at end confirms repeated command submissions and queue advancement behavior.

**Risks / gotchas**
- Hardware-address literals (`0x10xxxxxx`) are run-specific; not stable identifiers.
- This is a partial chunk, so some state inheritance is implicit and easy to misread.
- Resolve path behavior is subtle: color pipe disabled while copy registers are active; naive shader-centric interpretation can be wrong.
- `UNKNOWN_2209` and packed bitfields require XML/register-spec cross-checking before tool automation.

**Study notes**
- Track pass boundaries with `CP_SCRATCH[0x7]` values (`0x6e`, `0x6f`, `0x75`…`0x78`).
- For analysis tooling, separate logs into:
  - Draw-state snapshot sections (`draw[n] register values`),
  - Shader `CP_LOAD_STATE4` blocks,
  - Copy/resolve configuration blocks.
- The quickest sanity path is correlating `RB_COPY_*` and `GRAS_SC_CONTROL` mode with rectlist draws, not FS instruction complexity.
