# Research: sources/graphics/mesa/src/freedreno/registers/adreno/adreno_control_regs.xml

Source group: `group-020944-31add6459c4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a7xx_perfcntrs.xml`
- **Purpose:** Defines A7xx GPU performance-counter selector enums per hardware block.
- **Important symbols/config:** `a7xx_*_perfcounter_select` enums for `CP`, `RBBM`, `PC`, `VFD`, `HLSQ`, `VPC`, `TSE`, `RAS`, `UCHE`, `TP`, `SP`, `RB`, `VSC`, `CCU`, `LRZ`, `CMP`, `GBIF`, `UFC`; many `RESERVED_*` slots preserve numeric layout.
- **Dependencies:** Imports `adreno_common.xml` and `adreno_pm4.xml`; relies on shared enum/type system from register DB schema.
- **Integration role:** Supplies the symbolic selector IDs used when programming perf select registers and for decoding profiling output in freedreno tooling.
- **Risks:** Large reserved/unknown regions and typo-like names can cause wrong metric interpretation; numeric stability is critical for ABI/tool compatibility.
- **Study notes:** Compare enum ranges with A8xx to see architectural changes (new FE/BE splits, expanded memory/cluster instrumentation).

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a8xx_descriptors.xml`
- **Purpose:** Describes A8xx texture sampler and texture memory-object descriptor bit layouts.
- **Important symbols/config:** Domains `A8XX_TEX_SAMP` and `A8XX_TEX_MEMOBJ`; `varset="desctype"` plus `variants="DESC_*"` encode overlapping layouts for single-plane, multi-plane, buffer, and weight descriptors.
- **Dependencies:** Imports `a6xx_enums.xml`, `a8xx_enums.xml`, and common/pm4 XML; heavily references shared enums (`a6xx_format`, `a3xx_msaa_samples`, `a8xx_tex_swiz`, etc.).
- **Integration role:** Source-of-truth for descriptor packing/unpacking codegen, debug decoders, and driver-side correctness checks.
- **Risks:** Overlapping fields by descriptor type are easy to misuse; ambiguous comments (`4KB or 32B?`) indicate partially reverse-engineered semantics.
- **Study notes:** Build a per-offset matrix by `desctype` before modifying any field definitions.

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a8xx_enums.xml`
- **Purpose:** Defines A8xx non-perfcounter enums for state IDs, location routing, cluster IDs, debug bus IDs, and texture swizzle constants.
- **Important symbols/config:** `a8xx_statetype_id`, `a8xx_state_location`, `a8xx_cluster`, very large `a8xx_debugbus_id`, `a8xx_usptp_id`, `a8xx_tex_swiz`.
- **Dependencies:** Imports common/pm4 base; consumed by descriptor and register definitions across A8xx files.
- **Integration role:** Provides canonical symbolic names for packet/state programming and debug bus selection.
- **Risks:** Dense numeric spaces (especially debug bus IDs) are error-prone; wrong ID silently points to unrelated hardware signals.
- **Study notes:** Keep slice-aware mapping (S_0/S_1/S_2 and US/BR/BV blocks) handy when debugging multi-slice traces.

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a8xx_perfcntrs.json`
- **Purpose:** Declarative grouping metadata for A8xx perf counters (group size, select regs, counter regs, pipe association).
- **Important symbols/config:** `groups[]` entries with `name`, `num`, `select`, optional `slice_select`, `counter`, `countable_type`, plus `pipe` and `select_offset` for BR/BV partitioning.
- **Dependencies:** Ties directly to enums in `a8xx_perfcntrs.xml` and register names from generated Adreno register DB.
- **Integration role:** Likely consumed by perf tooling/codegen to construct programmable counter sets and map logical groups to register programming sequences.
- **Risks:** Mismatch between `num`/`select_offset` and actual register layout causes off-by-N programming bugs; BR/BV duplication requires careful offset handling.
- **Study notes:** Validate each `countable_type` has matching enum and sufficient selector range for declared `num`.

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a8xx_perfcntrs.xml`
- **Purpose:** Full A8xx counter selector catalog, including graphics blocks and GMU/clock/power-related counters.
- **Important symbols/config:** `a8xx_*_perfcounter_select` families with `*_NEVER_COUNT` baselines, FE/BE/US/S split metrics, expanded `GBIF` channel metrics, and GMU clock-domain enums (`gmu_xoclk`, `gmu_gmuclk`, `gmu_perf`).
- **Dependencies:** Imported common/pm4 base; referenced by `a8xx_perfcntrs.json` via `countable_type`.
- **Integration role:** Primary symbolic namespace for perf selector programming and profiling metric decode.
- **Risks:** Very large enum surface with many reserved IDs increases maintenance risk; subtle naming differences vs A7xx can break cross-gen assumptions.
- **Study notes:** Treat this as authoritative ID mapping; derive higher-level metric taxonomy externally instead of inferring semantics from names alone.

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/adreno_common.xml`
- **Purpose:** Shared cross-generation base definitions (chips, descriptor types, common enums/bitsets, and legacy/common domains).
- **Important symbols/config:** `chip`, `desctype`, `adreno_pipe`, compare/stencil/blend enums, inline bitsets, legacy `AXXX` CP register domain, `ir3_shader_stats` helper domain.
- **Dependencies:** Imported by nearly all Adreno XML database files.
- **Integration role:** Central type vocabulary enabling consistent codegen and register decoding across A2xx–A8xx.
- **Risks:** Any change has wide blast radius; some comments indicate uncertain/reverse-engineered fields.
- **Study notes:** Start here for shared enum meaning before interpreting generation-specific files.

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/adreno_control_regs.xml`
- **Purpose:** Documents internal CP firmware control-register spaces used by QRisc/SQE across A5xx/A6xx/A7xx(+gen3 layout).
- **Important symbols/config:** Domains `A6XX_SQE_REG`, `A5XX_CONTROL_REG`, `A6XX_CONTROL_REG`, `A7XX_CONTROL_REG`, `A7XX_GEN3_CONTROL_REG`; key controls for IB execution, draw-state machinery, preemption, aperture control, pending counters, and perf counter control.
- **Dependencies:** Consumes shared DB schema and local enums/bitfields (`sqe_perfcntr_cntl`).
- **Integration role:** Core reference for CP firmware reverse engineering, emulator/debug tooling, and kernel/driver interactions with pseudo/control registers.
- **Risks:** Register relocation across generations makes hardcoded offsets brittle; several behaviors are documented as inferred, not guaranteed.
- **Study notes:** Track per-generation offset deltas first, then compare semantic continuity (e.g., preemption, draw-state flow).

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/adreno_pipe_regs.xml`
- **Purpose:** Defines CP “pipe register” interfaces (write-only internal control path) for A5xx/A6xx/A7xx.
- **Important symbols/config:** `A6XX_PIPE_REG`/`A7XX_PIPE_REG` domains with `WAIT_FOR_IDLE`, `WFI_PEND_DECR`, `QUERY_PEND_DECR`, `WAIT_MEM_WRITES`, NRT writes, and event/timestamp triplet (`EVENT_CMD`, `EVENT_TS_ADDR`, `EVENT_TS_CTRL`, `EVENT_TS_DATA`).
- **Dependencies:** Conceptually coupled to control-reg pending counters and event handling in `adreno_control_regs.xml`.
- **Integration role:** Encodes low-level synchronization/event semantics used by SQE/ME command execution paths.
- **Risks:** Write-only + pipelined behavior can cause misunderstanding of ordering/visibility; event control fields differ across gens.
- **Study notes:** When tracing firmware behavior, pair pipe writes with corresponding control-register counters to understand completion semantics.

