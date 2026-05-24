# Research: sources/graphics/mesa/src/amd/common/ac_shadowed_regs.c

Source group: `group-020699-6fdec79b3dd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/common/ac_shadowed_regs.c`
- **Purpose:** Defines per-GFX-generation shadowed register ranges and builds PM4 sequences used for mid-command-buffer preemption state restore, including CLEAR_STATE emulation for GFX9/GFX10/GFX10.3.
- **Important symbols/config:** `ac_get_reg_ranges`, `ac_emulate_clear_state`, `ac_build_load_reg`, `ac_create_shadowing_ib_preamble`; large static `ac_reg_range` tables (`UCONFIG`, `CONTEXT`, `SH`, `CS_SH`) for GFX9/10/10.3/11 and family overrides (Raven2/Renoir).
- **Dependencies:** `sid.h` register defines and bitfield macros, `ac_pm4` command builder, `ac_debug` env option helpers, `ac_get_register_name`/`ac_register_exists`.
- **Integration role:** Supplies canonical shadow tables and preamble packets consumed by AMD driver command submission paths before/around preemption; ties HW generation/family selection to correct restore/load commands.
- **Risks:** Table drift vs. HW docs can silently break restore correctness; unsupported gfx/type combinations return empty ranges without hard failure; CLEAR_STATE emulation is only implemented for `< GFX11` (asserted), so newer paths must rely on different mechanisms.
- **Study notes:** Verify how shadow memory layout offsets (`SI_SHADOWED_*_OFFSET`) are allocated by caller; compare table coverage against firmware expectations (notably GFX11 comments marking non-RS64-shadowed regs).

### FILE: `sources/graphics/mesa/src/amd/common/ac_shadowed_regs.h`
- **Purpose:** Public interface for shadow-register range lookup, CLEAR_STATE emulation PM4 creation, debug printing, load-reg packet building, and preamble construction.
- **Important symbols/config:** `struct ac_reg_range`, `enum ac_reg_range_type`, APIs `ac_get_reg_ranges`, `ac_emulate_clear_state`, `ac_create_shadowing_ib_preamble`.
- **Dependencies:** `ac_gpu_info.h` for `radeon_info`, gfx/family enums; `ac_pm4_state` forward usage.
- **Integration role:** Contract layer between common AMD helpers and backend drivers (RADV/RadeonSI) for preemption-shadow setup.
- **Risks:** Enum/type additions must stay synchronized with `ac_shadowed_regs.c` switch handling or callers may get empty tables.
- **Study notes:** Good anchor file to trace call graph into queue preamble and context-control setup code.

### FILE: `sources/graphics/mesa/src/amd/common/ac_spm.c`
- **Purpose:** Implements SPM (streaming performance monitor) counter selection, muxsel RAM construction, command emission, and post-processing into derived metrics (cache hit rates, memory traffic, stalls, RT stats).
- **Important symbols/config:** `ac_init_spm`, `ac_emit_spm_setup/start/stop/reset`, `ac_spm_get_trace`, `ac_spm_get_derived_trace`; per-generation counter descriptor arrays (`gfx10/gfx103/gfx11/gfx12_*`); segment/muxsel layout logic.
- **Dependencies:** Perf-counter metadata (`ac_perfcounter.h`), command buffer register emit helpers (`ac_cmdbuf*`), GPU info topology (`num_se`, `max_sa_per_se`, WGP layout), util dynarray.
- **Integration role:** Bridges hardware perf blocks/events to user-facing derived counters and emits register programming needed to run SPM captures on graphics/compute queues.
- **Risks:** Memory management edge cases: `ac_spm_get_derived_trace` allocates many arrays without full failure cleanup checks; `ac_spm_destroy_derived_trace` frees dynarrays but not `timestamps` (leak risk); counter-slot pressure can fail at runtime (“No free slots available”).
- **Study notes:** Follow `ac_spm_map_counter` + `ac_spm_fill_muxsel_ram` first to understand physical wire packing; then inspect derived formulas for semantic correctness across generations (especially GFX12 differences).

### FILE: `sources/graphics/mesa/src/amd/common/ac_spm.h`
- **Purpose:** Declares SPM data model, enums for raw/derived counters, segment organization, and APIs for setup/capture/derivation.
- **Important symbols/config:** `struct ac_spm`, `struct ac_spm_counter_info`, `union ac_spm_muxsel` (gfx10 vs gfx11 bit layout), derived group/counter/component descriptors, constants like `AC_SPM_NUM_COUNTER_PER_MUXSEL`.
- **Dependencies:** `ac_perfcounter.h`, `util/u_dynarray.h`, `radeon_info`/IP enums via included headers.
- **Integration role:** Shared ABI for producers (command emission/configuration) and consumers (trace decoding + UI/export layers).
- **Risks:** Generation-specific assumptions are encoded in enums and muxsel bitfields; mismatches with hardware specs or source tables cause invalid traces.
- **Study notes:** Keep this open while reading `ac_spm.c`; it defines the conceptual taxonomy (raw IDs -> derived counters -> groups).

### FILE: `sources/graphics/mesa/src/amd/common/ac_sqtt.c`
- **Purpose:** Manages SQTT (shader queue thread trace) capture lifecycle: buffer layout, start/stop/wait PM4 programming, metadata record collection for RGP, completeness checks, and buffer resizing policy.
- **Important symbols/config:** `ac_sqtt_emit_start/stop/wait`, `ac_sqtt_get_trace`, `ac_is_sqtt_complete`, `ac_sqtt_get_ctrl`, `ac_sqtt_update_bo_size`; per-gen SQTT info register sets; environment-based buffer size (`<prefix>_THREAD_TRACE_BUFFER_SIZE`).
- **Dependencies:** `ac_pm4`, register macros from `sid.h`, `radeon_info` topology/quirk flags (`has_sqtt_*_bug`), RGP record structs, mutex/list utilities, `os_time_get_nano`.
- **Integration role:** Core low-level tracing backend used by higher-level profiling paths to produce RGP-consumable SQTT streams and correlation metadata (pipeline hashes, loader events, queue events, clocks).
- **Risks:** Hardware-specific quirks heavily condition behavior; wrong per-gen register order/fields can hang or produce invalid traces; completion heuristics on GFX10 rely on offset heuristic because dropped-counter reliability is known weak.
- **Study notes:** Read `emit_start` and `emit_wait` side-by-side for each gfx generation; then validate how `ac_sqtt_data_info` fields are interpreted in `ac_is_sqtt_complete`.

### FILE: `sources/graphics/mesa/src/amd/common/ac_sqtt.h`
- **Purpose:** Declares SQTT state structs, trace output structs, RGP marker packet formats, and public SQTT control/query APIs.
- **Important symbols/config:** `struct ac_sqtt`, `struct ac_sqtt_data_info`, `struct ac_sqtt_trace`, marker enums/structs (`rgp_sqtt_marker_*`), `SQTT_BUFFER_ALIGN_SHIFT`, `SQTT_MAX_TRACES`.
- **Dependencies:** `ac_pm4.h`, `ac_rgp.h`, `amd_family.h`, threading primitives.
- **Integration role:** Interface and on-wire-format definition layer between AMD tracing implementation and RGP export/instrumentation users.
- **Risks:** Bitfield marker structs must stay spec-accurate; static asserts catch size drift but not semantic field drift; `SQTT_MAX_TRACES` assumes current SE cap (needs revisit if future HW exceeds 6 SE traces in this path).
- **Study notes:** Useful as a schema reference when decoding emitted markers/events and checking compatibility with RGP table definitions.

