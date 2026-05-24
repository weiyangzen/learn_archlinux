# Research: sources/graphics/mesa/src/amd/common/ac_perfcounter_gfx103.c

Source group: `group-020697-8c327713f3d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/ac_parse_ib.c`
- **Purpose:** Debug parser/disassembler for AMD command streams (IBs) across GFX/Compute (`PKT3`), SDMA, and VCN decode/encode engines.
- **Important symbols/configuration:** `ac_parse_ib` / `ac_parse_ib_chunk` (entry points), `ac_ib_get`/`ac_ib_get64` (stream reader), `ac_parse_packet3`, `parse_sdma_ib`, `parse_vcn_ib`, `parse_vcn_enc_ib`, `ac_dump_reg`; `AMD_COLOR` controls ANSI colors; `HAVE_VALGRIND` adds undefined-data checks.
- **Dependencies:** SID register/field tables (`sid_tables.h`), generated packet printers (`amd_cp_print_packet_gfx11/12.h`), VCN protocol structs/constants (`ac_vcn*.h`), Mesa util helpers (`hash_table`, `memstream`, `u_math`, `u_string`).
- **Integration role:** Central diagnostics path for command submission debugging, hang analysis, and trace-point reachability checks; supports nested IB recursion and optional GPU-address validation via callback.
- **Risks:** Very large version-gated parser surface (GFX/VCN generations) is drift-prone; many manual field decodes can become stale; relies on callback-provided CPU mappings for deep decode; `exit(1)` on parse overrun is harsh for library-style code.
- **Study notes:** Read flow in order: `ac_parse_ib` -> `ac_parse_ib_chunk` -> per-IP parser; then drill into `ac_parse_packet3` switch and VCN op tables. Pay attention to `trace_ids`, `addr_callback`, and VCN-version branches (`VCN_2/3/4/5`) since they change layout interpretation.

## `sources/graphics/mesa/src/amd/common/ac_perfcounter.c`
- **Purpose:** Core runtime assembly of AMD perf-counter block metadata and naming; includes legacy (CIK/VI/GFX9) block tables and generic initialization/lookup helpers.
- **Important symbols/configuration:** `groups_CIK/groups_VI/groups_gfx9`, `ac_init_perfcounters`, `ac_init_block_names`, `ac_lookup_counter`, `ac_lookup_group`, `ac_pc_get_block`; options `separate_se` / `separate_instance` shape group exposure.
- **Dependencies:** `ac_perfcounter.h` (data model/flags), `ac_gpu_info.h` (chip topology), `ac_spm.h` (SPM block mapping), util alloc/macros.
- **Integration role:** Bridges per-generation static descriptors (including GFX10+) into runtime block/group/selector lists used by query and profiling layers.
- **Risks:** Heavy chip-specific heuristics for instance counts (including family special-cases) are maintenance-sensitive; legacy string-based block-name checks are brittle; allocation-failure paths return `false` without local rollback (caller must destroy/cleanup).
- **Study notes:** Verify `distribution` + `flags` + topology (`num_se`, `max_sa_per_se`, `num_rb`, `num_tcc_blocks`) interactions first; then inspect how `num_groups` and selector names are derived.

## `sources/graphics/mesa/src/amd/common/ac_perfcounter.h`
- **Purpose:** Public schema/API for AMD perf-counter blocks, group derivation, and per-generation descriptor providers.
- **Important symbols/configuration:** `enum ac_pc_gpu_block`, `enum ac_pc_block_flags`, `enum ac_pc_distribution`; structs `ac_pc_block_base`, `ac_pc_block_gfxdescr`, `ac_pc_block`, `ac_perfcounters`; shader suffix/bit tables (`ac_pc_shader_type_suffixes`, `ac_pc_shader_type_bits`).
- **Dependencies:** `amdgfxregs.h` register-field macros; `ac_gpu_info.h`.
- **Integration role:** Shared contract between generator files (`ac_perfcounter_gfx*.c`) and runtime logic (`ac_perfcounter.c`).
- **Risks:** Enum IDs and shader ordering are compatibility-sensitive (GPUPerfStudio expectations); header-level static arrays duplicate per TU (intentional but worth knowing).
- **Study notes:** Understand `ac_pc_block_has_per_se_groups` and `ac_pc_block_has_per_instance_groups` first; they drive most grouping behavior.

## `sources/graphics/mesa/src/amd/common/ac_perfcounter_gfx10.c`
- **Purpose:** GFX10-specific perf-counter block register maps and selector inventory.
- **Important symbols/configuration:** `gfx10_*` block definitions with `distribution`, `flags`, select/counter regs, SPM wiring; `groups_gfx10`; `ac_gfx10_get_perfcounters`.
- **Dependencies:** `ac_perfcounter.h`, `ac_spm.h`, register constants.
- **Integration role:** Supplies GFX10 descriptor table consumed by `ac_init_perfcounters`.
- **Risks:** Large repetitive tables are copy/paste error-prone; selector counts/instance defaults can diverge from specific ASIC variants.
- **Study notes:** Compare high-impact blocks (`SQ`, `PA_*`, `GL*`, `DB/CB`, `RMI`, `TCP`) and verify `distribution` assumptions against runtime instance math in `ac_perfcounter.c`.

## `sources/graphics/mesa/src/amd/common/ac_perfcounter_gfx103.c`
- **Purpose:** GFX10.3-specific variant of perf-counter descriptors.
- **Important symbols/configuration:** `gfx103_*` block set, `groups_gfx103`, `ac_gfx103_get_perfcounters`; notable deltas vs gfx10 include selector counts and some block distributions/regs (e.g., `GE1`-style mappings, expanded GDS select1 usage).
- **Dependencies:** Same pattern as gfx10 (`ac_perfcounter.h`, `ac_spm.h`, register defs).
- **Integration role:** Hardware-generation override table for Navi2x-class path in `ac_init_perfcounters`.
- **Risks:** Subtle per-block differences from gfx10 are easy to miss and can silently skew counter programming.
- **Study notes:** Diff this file against gfx10 to identify intentional generation changes before touching shared logic.

## `sources/graphics/mesa/src/amd/common/ac_perfcounter_gfx11.c`
- **Purpose:** GFX11 perf-counter descriptors, including newer config-style counter blocks.
- **Important symbols/configuration:** Added/expanded blocks like `DMA`, `MCVML2`, `RPB`, `GUS`, `GEDIST`, `GESE`, `SQ_WGP`, `PC`; mixed programming styles (`select0/select1` plus `cfg_cntl/cfg_regs/cfg_counter_lo`); `groups_gfx11`.
- **Dependencies:** `ac_perfcounter.h`, `ac_spm.h`.
- **Integration role:** Descriptor source for GFX11/11.5/11.7 in runtime init.
- **Risks:** Mixed counter programming paths increase complexity; comments like `/* Seems inverted */` on `PC` counter base indicate hardware quirks and potential misread risk.
- **Study notes:** Track which blocks use config registers vs classic select registers; that distinction matters in counter programming code outside this snippet.

## `sources/graphics/mesa/src/amd/common/ac_perfcounter_gfx12.c`
- **Purpose:** GFX12 perf-counter descriptor set, extending GFX11 model with new blocks and updated wiring.
- **Important symbols/configuration:** New blocks (`GL1XA`, `GL1XC`, `WGS`, `GCEA_CPWD`, `GCEA_SE`, `RLC_USER`), broader `select1` usage, `SQ` forced to 32-bit SPM counters, `groups_gfx12` with some multi-instance entries and `RLCUSER` selector count `0`.
- **Dependencies:** `ac_perfcounter.h`, `ac_spm.h`.
- **Integration role:** Latest generation table returned by `ac_gfx12_get_perfcounters`, consumed by generic init/group logic.
- **Risks:** Newest generation has highest churn risk; raw numeric register literals in a few blocks (e.g., `WGS`, `RPB`) reduce self-documentation; zero-selector blocks can expose edge cases in lookup/UI assumptions.
- **Study notes:** Validate behavior for blocks with unusual shapes (`RLC_USER`, forced 32-bit `SQ`) when auditing higher-level counter enumeration and SPM pipelines.

