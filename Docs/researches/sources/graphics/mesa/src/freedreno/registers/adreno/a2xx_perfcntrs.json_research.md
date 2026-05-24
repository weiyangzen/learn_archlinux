# Research: sources/graphics/mesa/src/freedreno/registers/adreno/a2xx_perfcntrs.json

Source group: `group-020941-f58e7cf30ed1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a2xx.xml`
- **Purpose:** XML register database for Adreno A2xx in Freedreno, defining enums, bitfields, register addresses, and packet-visible state layouts used for decode/codegen.
- **Important symbols/config:** Large enum set for render/texture formats and perf selector spaces (`a2xx_*_perf*`), core domain `A2XX` (MMU, RBBM, CP, SQ, RB, PA/VGT, perf regs), plus texture-state domain `A2XX_SQ_TEX` (6 dwords, clamp/filter/swizzle/format/addressing).
- **Dependencies:** Imports `adreno_common.xml` and `adreno_pm4.xml`; many bitfields reference shared types from those files (`adreno_compare_func`, `adreno_rb_blend_factor`, `vgt_draw_initiator`, etc.).
- **Integration role:** Canonical hardware description for A2xx register names/fields that other Freedreno tooling and driver code can rely on; perf selector enums line up with group metadata in `a2xx_perfcntrs.json`.
- **Risks/quality flags:** Multiple comments call out uncertainty or reverse-engineered guesses (bit widths, behavior), several `UNKNOWN_*` regs, alias-style duplicated offsets (same address, different names), and generation-sensitive naming (string mismatches can break tooling).
- **Study notes:** Good anchors are `MH_MMU_*`, `RBBM_STATUS`, `SQ_PROGRAM_CNTL`, `RB_*` color/depth/blend state, and the explicit perfcounter register blocks near the end; this file mixes stable definitions with exploratory annotations.

### FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a2xx_perfcntrs.json`
- **Purpose:** Declarative mapping of A2xx perf-counter groups to select/low/high register names and enum type names.
- **Important symbols/config:** Group table with `name`, `num`, templated register patterns (`{}` slots), and `countable_type` (e.g., `a2xx_sq_perfcnt_select`, `a2xx_rb_perfcnt_select`).
- **Dependencies:** Hard dependency on symbol names defined in `a2xx.xml` (both register identifiers and enum type identifiers).
- **Integration role:** Likely consumed by perf query/codegen paths to enumerate counter groups and program/read counters generically without hardcoding each register triplet.
- **Risks/quality flags:** Any drift vs XML names breaks resolution; mixed naming conventions (`_LO` vs `_LOW`) are intentional here but easy to mishandle in parsers; template expansion must match `num`.
- **Study notes:** This is a compact index into the larger XML perf surface and is useful as the quickest map of which hardware blocks expose counters and how many simultaneous counters each block has.

### FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a3xx.xml`
- **Purpose:** XML register database for Adreno A3xx, covering graphics/compute-era pipeline blocks, texture/sampler state, interrupts, and extensive perf infrastructure.
- **Important symbols/config:** Core enums for formats (`a3xx_vtx_fmt`, `a3xx_tex_fmt`, `a3xx_color_fmt`), tiling and interpolation, plus many block-specific perf selector enums (`CP/GRAS/HLSQ/PC/RB/RBBM/SP/TP/VFD/VPC/UCHE`). Domains include `A3XX`, `A3XX_TEX_SAMP`, `A3XX_TEX_CONST`.
- **Dependencies:** Imports shared common/PM4 XML; reuses common types for compare/stencil/blend/draw/reg encodings and command-processor semantics.
- **Integration role:** Primary register schema for A3xx driver programming and register decoding; models modernized pipeline blocks (GRAS, HLSQ, VFD/VPC, UCHE, VBIF, TPL1) and per-block counter registers/selectors.
- **Risks/quality flags:** Many inline notes indicate inferred behavior and uncertain bitfield sizing; presence of `UNKNOWN_*` regs and speculative comments means consumers should treat some fields as provisional.
- **Study notes:** Compared to A2xx, A3xx shows clearer block partitioning and dedicated texture sampler/constant domains; `RBBM_STATUS`, `A3XX_INT0`, HLSQ/SP shader control regs, and RB/GRAS state are key entry points for understanding execution flow and debug/perf instrumentation.

