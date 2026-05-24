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
