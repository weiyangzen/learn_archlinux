# Research: sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_descriptors.xml

Source group: `group-020943-52099158f16c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a5xx.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a5xx.xml)
- **Purpose:** Master A5xx register DB: core register map (`domain A5XX`), typed bitfields, pipeline state, texture/sampler descriptors, SSBO/UBO layouts, and large perf counter/countable enums.
- **Important symbols/config:** `a5xx_color_fmt`, `a5xx_tex_fmt`, `a5xx_vtx_fmt`, `a5xx_depth_format`, many `*_perfcounter_select` enums, interrupt bitsets (`A5XX_INT0`, `A5XX_CP_INT`), descriptor domains (`A5XX_TEX_SAMP`, `A5XX_TEX_CONST`, `A5XX_SSBO_*`, `A5XX_UBO`).
- **Dependencies:** Imports `adreno_common.xml`, `adreno_pm4.xml`, and copyright XML; relies on shared types like `adreno_compare_func`, `a3xx_color_swap`, `waddress`.
- **Integration role:** Primary schema input for generated register helpers/headers and packet programming in freedreno for A5xx bring-up, rendering, blit, perf, and debug flows.
- **Risks/study notes:** Many reverse-engineered/uncertain fields (`UNKNOWN_*`, “always …?” comments). Some comments imply behavioral assumptions (LRZ/UBWC/blit paths) that should be validated against traces and newer chips.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a5xx_perfcntrs.json](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a5xx_perfcntrs.json)
- **Purpose:** Declarative mapping of A5xx perf counter groups to select registers and LO/HI counter registers.
- **Important symbols/config:** Group entries (`CP`, `SP`, `TP`, `RB`, etc.), `num`, optional `reserved`, `select`, `counter_lo`, `counter_hi`, `countable_type`.
- **Dependencies:** `countable_type` must match enum names in `a5xx.xml`; register name templates must match `A5XX` domain symbols.
- **Integration role:** Used by perf tooling/codegen to enumerate programmable counters without hardcoding each register tuple.
- **Risks/study notes:** Template/name drift versus XML breaks runtime programming silently; reserved slots (e.g., index 0 in some groups) must be respected by sampling tools.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_descriptors.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_descriptors.xml)
- **Purpose:** A6xx descriptor layout DB for sampler state, texture memory objects, and UBO descriptors.
- **Important symbols/config:** `A6XX_TEX_SAMP`, `A6XX_TEX_MEMOBJ` (with `varset="desctype"` and variant-overlapped fields), `A6XX_UBO`.
- **Dependencies:** Imports `a6xx_enums.xml` for enums (`a6xx_format`, `a6xx_tex_type`, filter/clamp/aniso/reduction/border modes) plus shared common/pm4 types.
- **Integration role:** Defines exact dword packing for texture/image/buffer descriptors emitted by driver command streams.
- **Risks/study notes:** Heavy field overlap by descriptor variant (`DESC_SINGLE_PLANE`, `DESC_MULTI_PLANE`, `DESC_BUFFER`, `DESC_WEIGHT`) is error-prone; study variant gating and buffer-vs-image reinterpretation carefully.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_enums.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_enums.xml)
- **Purpose:** Central A6xx enum catalog for formats, tiling, texture semantics, debugbus IDs, shader/debug identifiers, z-test/tessellation modes.
- **Important symbols/config:** `a6xx_format` (very broad, including YUV/compressed/depth/stencil/internal sentinel values), `a6xx_tex_type`, `a6xx_ztest_mode`, `a6xx_debugbus_id`, `a6xx_shader_id`.
- **Dependencies:** Imported by descriptor and register XMLs needing enum typing.
- **Integration role:** Keeps register XML compact/typed and provides shared semantic constants across driver and tooling.
- **Risks/study notes:** Mixes real HW values with driver-internal sentinels (e.g., `FMT6_NONE`, `R2D_NONE`, `A6XX_INVALID_ZTEST`); consumers must avoid programming sentinel values into HW.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_gmu.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_gmu.xml)
- **Purpose:** GMU/RSCC/power-management register DB for A6xx+ families with chip-variant-aware offsets/bitfields.
- **Important symbols/config:** OOB/IRQ bitsets (`A6XX_GMU_OOB`, `A6XX_HFI_IRQ`), firmware boot/HFI registers, power counter/control blocks, sleep/nap/RPMh control, RSCC sequence/status registers.
- **Dependencies:** Variant handling via `prefix="variant"` and `varset="chip"`; shared common types from `adreno_common.xml`.
- **Integration role:** Supports GMU firmware handshake, power collapse, interrupt handling, telemetry, and platform power sequencing.
- **Risks/study notes:** Same logical register names appear with variant-specific offsets; duplicated names/offset aliases require careful variant resolution to avoid wrong-chip access.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_perfcntrs.json](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_perfcntrs.json)
- **Purpose:** A6xx perf-group topology and register naming patterns.
- **Important symbols/config:** Group `num` counts (e.g., `SP` 24, `TP` 12, `UCHE` 12), `select` base name, `counter` base name, `countable_type`, optional `reserved`.
- **Dependencies:** Counter/select base names must align with register XML naming conventions; countable types map to enums in `a6xx_perfcntrs.xml`.
- **Integration role:** Drives automated counter programming/iteration for profiling infrastructure.
- **Risks/study notes:** Uses base-name style (`counter`) instead of explicit LO/HI templates seen in A5xx JSON; parser assumptions must match this schema version.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_perfcntrs.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a6xx_perfcntrs.xml)
- **Purpose:** Full A6xx perf countable enum definitions per hardware block.
- **Important symbols/config:** `a6xx_*_perfcounter_select` enums for CP/RBBM/PC/VFD/HLSQ/VPC/TSE/RAS/UCHE/TP/SP/RB/VSC/CCU/LRZ/CMP.
- **Dependencies:** Consumed by register DB fields and JSON `countable_type` references.
- **Integration role:** Canonical list of measurable events for tooling and driver perf APIs.
- **Risks/study notes:** Large evolving lists; mismatches between enum size and JSON `num`/group exposure are a common regression vector.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a7xx_enums.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a7xx_enums.xml)
- **Purpose:** A7xx-specific enum extensions, mainly state block IDs and debug topology.
- **Important symbols/config:** `a7xx_statetype_id`, `a7xx_state_location`, `a7xx_cluster`, and extensive `a7xx_debugbus_id` table.
- **Dependencies:** Shared imports from common/pm4; used by A7xx register/packet programming paths.
- **Integration role:** Enables correct state upload routing and debugbus selection on newer split-pipe hardware.
- **Risks/study notes:** Dense numeric IDs with sparse/non-sequential values; easy to mis-map during refactors or when adding new blocks.

### [sources/graphics/mesa/src/freedreno/registers/adreno/a7xx_perfcntrs.json](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a7xx_perfcntrs.json)
- **Purpose:** A7xx perf counter group map including BR/BV dual-pipe organization.
- **Important symbols/config:** Standard groups plus BV-prefixed groups (`BV_PC`, `BV_SP`, etc.), `pipe` tags (`BR`/`BV`), `select_offset`, mixed `num` counts, and extra groups like `CMP`, `UFC`.
- **Dependencies:** Requires A7xx register names and `a7xx_*_perfcounter_select` enums from corresponding XML definitions.
- **Integration role:** Encodes how profiling tools must program/select counters per pipeline and block on A7xx.
- **Risks/study notes:** `select_offset` and split BR/BV accounting are high-risk for off-by-N errors; profiling code must treat each pipe/group independently.

