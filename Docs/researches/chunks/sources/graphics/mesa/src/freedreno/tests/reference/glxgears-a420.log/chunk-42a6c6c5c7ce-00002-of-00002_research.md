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
