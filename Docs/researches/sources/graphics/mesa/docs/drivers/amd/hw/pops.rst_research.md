# Research: sources/graphics/mesa/docs/drivers/amd/hw/pops.rst

Source group: `group-020589-a80ac6d43f38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/docs/drivers/amd/hw/pops.rst`

- **Purpose**
  - Reverse-engineered technical note describing AMD Primitive Ordered Pixel Shading (POPS) for GFX9–GFX11, used to implement fragment shader interlock/ordering behavior.
  - Focuses on shader-side control flow, required register programming, memory/export constraints, and known hardware caveats.
  - Explicitly marked as **non-official** and potentially incomplete/inaccurate.

- **Important symbols and configuration**
  - Shader arguments and sources:
    - `COLLISION_WAVEID` SGPR: overlap flag, packer id, newest overlapped wave id, current wave id.
    - `INTRAWAVE_COLLISION` SGPR (GFX9–10.3 optional): quad-layer mask for intra-wave ordering splits.
    - `pops_exiting_wave_id` ALU source (239): polled to gate ordered-section entry on GFX9–10.3.
  - Entry/exit instructions:
    - `s_setreg_b32` to configure POPS packer association.
    - `s_sleep` in wait loop (short delay on GFX9, long on GFX10+).
    - `s_sendmsg ORDERED_PS_DONE` (or `s_endpgm_ordered_ps_done`) for GFX9–10.3 exit.
    - `s_wait_event` (export-ready wait) for GFX11 entry.
  - Core registers:
    - `MODE[25:24]` (GFX9) or `POPS_PACKER` (GFX10+) for per-wave POPS enable/packer.
    - `DB_SHADER_CONTROL.PRIMITIVE_ORDERED_PIXEL_SHADER` enables POPS for draw.
    - `DB_SHADER_CONTROL.POPS_OVERLAP_NUM_SAMPLES` (GFX9–10.3) / `OVERRIDE_INTRINSIC_RATE{,_ENABLE}` (GFX11) controls overlap granularity.
    - Export requirements include valid `SPI_SHADER_COL_FORMAT` allocation; export-skipping must not be used with POPS.
  - Workaround-related:
    - `DB_DFSM_CONTROL.POPS_DRAIN_PS_ON_OVERLAP` for specific early GFX9 high-sample cases.
    - `DB_RENDER_OVERRIDE2.PARTIAL_SQUAD_LAUNCH_CONTROL=PSLC_ON_HANG_ONLY` if certain GFX10.1 conditions apply.

- **Dependencies and assumptions**
  - Depends on AMD GPU generation differences (GFX9, GFX10.x, GFX11) and PAL/ISA behavior.
  - Assumes compiler/runtime cooperation:
    - Correct SGPR enablement in `SPI_SHADER_PGM_RSRC2_PS` and `PA_SC_SHADER_CONTROL`.
    - Correct acquire/release semantics around ordered section.
    - Correct memory availability/visibility handling (SPIR-V/GLSL coherent semantics) and cache policy (`GLC`/`DLC` discussion).
  - Tied to graphics pipeline state (sample count, VRS, DB/PA_SC registers, export path).

- **Integration role**
  - Acts as architecture guidance for implementing fragment interlock in AMD backends/drivers.
  - Bridges shader IR semantics (`OpBeginInvocationInterlockEXT` / `OpEndInvocationInterlockEXT`) to ISA/register programming.
  - Highlights tradeoffs between correctness and performance (e.g., intrawave collision handling, sample vs pixel interlock granularity).

- **Risks and sharp edges**
  - **Hang risks**:
    - Waiting when overlap bit indicates no overlap.
    - Enabling POPS and ending program without required done signaling (GFX9–10.3 path).
    - Missing export/export-buffer setup (notably GFX10/GFX11 behavior).
    - Specific chip errata/workaround combinations.
  - **Correctness risks**:
    - 10-bit wave-id wraparound compare mistakes; GFX9 off-by-one special case.
    - Incorrect memory-counter waits before releasing ordered section.
    - Intrawave-collision splitting can violate subgroup assumptions and break SPIR-V/GLSL-visible behavior.
  - **Performance risks**:
    - Pixel interlock with MSAA can be prohibitively expensive vs sample interlock.
    - Optional intrawave collision logic may add overhead when collisions are rare or ordered region dominates shader.

- **Study notes**
  - Treat as implementation notes, not specification authority; validate against current PAL/ISA and hardware tests.
  - Generation split is central: GFX11 model (export-ready + wave separation) differs significantly from GFX9–10.3 wave-id/intrawave model.
  - Some statements are time-bound (“as of April 2023”); re-check modern driver behavior before relying on assumptions.

