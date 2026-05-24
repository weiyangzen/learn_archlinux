# Research: sources/graphics/mesa/src/freedreno/tests/reference/dEQP-GLES2.functional.texture.specification.basic_teximage2d.rgba16f_2d.log

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/tests/reference/dEQP-GLES2.functional.texture.specification.basic_teximage2d.rgba16f_2d.log`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/dEQP-GLES2.functional.texture.specification.basic_teximage2d.rgba16f_2d.log/chunk-5e7f81234498-00001-of-00002_research.md` |
| 2 | 262144-485692 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/dEQP-GLES2.functional.texture.specification.basic_teximage2d.rgba16f_2d.log/chunk-5e7f81234498-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5e7f81234498-00001-of-00002`

## `dEQP-GLES2.functional.texture.specification.basic_teximage2d.rgba16f_2d.log` (chunk `00001/00002`)

### Purpose
This chunk is a freedreno reference command-stream trace for `deqp-gles2/185` on `gpu_id: 201`, capturing GPU state/programming for GLES2 `basic_teximage2d.rgba16f_2d`. It records per-fence packet streams, register diffs, shader uploads, and synchronization behavior used as a regression reference.

### Important symbols/configuration
- Core packet flow repeats: `CP_SET_CONSTANT` -> shader upload (`CP_IM_LOAD_IMMEDIATE`) -> texture const programming -> `CP_DRAW_INDX_BIN`/`CP_DRAW_INDX` -> `CP_WAIT_FOR_IDLE` + repeated `CP_EVENT_WRITE(CACHE_FLUSH)`.
- Render target format in most early draws:  
  `RB_COLOR_INFO = COLORX_16_16_16_16_FLOAT` with varying `BASE` addresses.
- Repeated mip/size progression (scissor + viewport + texture const):
  - `64x128 -> 32x64 -> 16x32 -> 8x16 -> 4x8 -> 2x4 -> 1x2 -> 1x1 -> 64x128`.
- Texture consts repeatedly use point sampling + clamp-last-texel, `FMT_1_REVERSE`, explicit GPU addresses (`addr`, sometimes `mipaddr`).
- Synchronization markers:
  - frequent `TC_CNTL_STATUS: L2_INVALIDATE`
  - explicit `CP_WAIT_REG_EQ`, `CP_WAIT_FOR_IDLE`
  - many `CACHE_FLUSH` events
  - trace warnings: `NEEDS WFI` before some `CP_SCRATCH_REG7` and `TC_CNTL_STATUS` writes.
- Shader modes seen:
  - small passthrough/sample shaders (`VS` size ~0x15, `FS` size ~0x0c),
  - a larger VS program (`size=0x63`) exporting memory payloads,
  - fixed-color FS for depth/stencil/MSAA passes.
- Late cmdstream (`cmdstream[9]`) switches to `COLORX_8_8_8_8`, depth/stencil (`DEPTHX_24_8`), and MSAA-enabled state (`PA_SC_AA_CONFIG` sample count 3).

### Dependencies
- Depends on Adreno CP/RB/PA/SQ/TC register model and packet decoder output format.
- Depends on prior buffer allocations/addresses emitted by test harness (GPU virtual addresses referenced directly).
- Depends on dEQP/freedreno replay/compare tooling that interprets `draw[n] register values` diffs and scratch-reg progress markers.

### Integration role
- Serves as a golden reference artifact for freedreno conformance/regression testing.
- Encodes expected low-level GPU behavior (state transitions, synchronization, shader uploads, texture setup) for this specific dEQP case.
- The repeated dimension sequence suggests a mip-chain validation workflow integrated into this test.

### Risks / watchpoints
- `NEEDS WFI` warnings indicate ordering sensitivity; replay/driver changes could expose hazards if barriers are altered.
- Decoder-reported large DMA draw count (`num_indices: 18011360`) in `cmdstream[9]` is unusual and should be treated carefully during interpretation.
- Repeated cache flush bursts may hide subtle cache-coherency dependencies and are a performance-sensitive pattern.
- This is only chunk 1/2; end-of-file context, pass/fail footer, or final cleanup may appear in chunk 2.

### Study notes
- Track fences `1250..1259` with `CP_SCRATCH_REG6/7` increments to map pass boundaries.
- Use `RB_COLOR_INFO.BASE`, scissor BR, and texture-const `size/addr` to reconstruct per-pass image level transitions.
- Separate analysis into two phases:
  1. early repeated float-texture sampling passes (mip-scale loop),
  2. late composite/depth-stencil/MSAA setup and rect draws (`cmdstream[9]`).
- For deeper validation, compare this chunk against chunk 2 for final state restoration and test completion markers.

### Chunk 2: `chunk-5e7f81234498-00002-of-00002`

### Chunk Notes: `sources/graphics/mesa/src/freedreno/tests/reference/dEQP-GLES2.functional.texture.specification.basic_teximage2d.rgba16f_2d.log` (chunk-5e7f81234498-00002-of-00002)

- **Purpose**
  - This chunk is a decoded Adreno/Freedreno command stream trace for `deqp-gles2/185`, showing repeated render passes, state setup, bin draws, and cache/idle synchronization.
  - It looks like the tail of a texture-specification validation workflow, including copy/resolve style operations and repeated downscaled render targets.

- **Important symbols/configuration**
  - Repeated packet flow: `CP_SET_CONSTANT`, `CP_IM_LOAD_IMMEDIATE` (VS/FS upload), `CP_DRAW_INDX_BIN`, `CP_DRAW_INDX`, `CP_WAIT_REG_EQ`, `CP_WAIT_FOR_IDLE`, `CP_EVENT_WRITE CACHE_FLUSH`.
  - Synchronization markers: `CP_SCRATCH_REG6/7` counters advance with fence progression (`fence=1260` to `fence=1268`), with many `NEEDS WFI` annotations.
  - Core render state is mostly fixed across passes:
    - `RB_MODECONTROL = COLOR_DEPTH`
    - `RB_DEPTHCONTROL` effectively disables depth/stencil writes/tests (`FUNC_NEVER`)
    - `RB_BLEND_CONTROL` disabled blend path
    - `PA_CL_CLIP_CNTL = DXCLIP_OPENGL`
    - `TC_CNTL_STATUS = L2_INVALIDATE` before draws
  - Two recurring sub-IB programs:
    - `ibaddr 0122e000`: TRIFAN path, texture from `0x0108a000`, point filtering, `swizzle=zyxw`, clamp modes.
    - `ibaddr 0110b000`: TRILIST/DMA path, texture from `0x01230000` (`FMT_1_REVERSE`) plus mip at `0x01240000`, point filtering, `swizzle=xyzw`.
  - Render target/scissor/viewport shrink over passes (e.g., 256x256 -> 32x64 -> 16x32 -> 8x16 -> 4x8), indicating iterative downscale or tiled validation stages.
  - Earlier in this chunk, `EDRAM_COPY` mode and `RB_COPY_DEST_*` updates with varying window offsets and bin IDs suggest explicit GMEM copy/resolve steps.

- **Dependencies**
  - Depends on Freedreno/Adreno packet + register decode metadata (`CP_*`, `RB_*`, `PA_*`, `SQ_*`, `VGT_*` semantics).
  - Depends on GPU-side buffers/shader code addresses (e.g., color/texture base addresses, indirect buffer regions).

- **Integration role**
  - Serves as a **reference trace artifact** for regression comparison in Freedreno dEQP testing.
  - Helps verify that command ordering, state transitions, binning behavior, texture setup, and synchronization match expected behavior for this GLES2 texture test.

- **Risks / caveats**
  - This is a partial view; full pass intent and final correctness need chunk 1 + test result context.
  - Numeric draw fields (notably huge `NUM_INDICES` on DMA draws) may be hard to interpret without matching index buffer dumps.
  - Heavy reliance on WFI/cache flush ordering means small scheduling changes can produce hard-to-debug mismatches.
  - GPU virtual addresses are run-specific; value equality across runs is not a stable invariant.

- **Study notes**
  - For debugging, follow one fence end-to-end and track: `RB_COLOR_INFO`, `PA_SC_*SCISSOR`, `PA_CL_VPORT_*`, texture const block, then corresponding `CP_SCRATCH_REG7` increment.
  - Compare `0122e000` vs `0110b000` sub-IBs as two distinct rendering paths with different texture formats/swizzles and primitive setup.
  - Treat repeated 124-dword prologues as boilerplate state rebind; focus attention on per-pass deltas (RT base/pitch, scissor, viewport, texture const).
