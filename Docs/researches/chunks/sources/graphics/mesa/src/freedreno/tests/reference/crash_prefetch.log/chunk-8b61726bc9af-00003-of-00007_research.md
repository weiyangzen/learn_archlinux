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
