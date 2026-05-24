# Research: sources/graphics/mesa/src/amd/common/ac_rgp_elf_object_pack.c

Source group: `group-020698-8ae57b50e6f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/ac_pm4.c`
- **Purpose:** Builds and finalizes AMD PM4 command packets, especially register write packets (`SET_*_REG`, `*_PAIRS`, `*_PAIRS_PACKED`), then emits them to command buffers.
- **Important symbols/config:** `ac_pm4_finalize`, `ac_pm4_set_reg_custom`, `ac_pm4_cmd_begin/end`, `regular_opcode_to_pairs`, packed helpers (`get_packed_reg_*`), `need_reset_filter_cam`, privileged-register path via `PKT3_COPY_DATA`.
- **Dependencies:** `ac_pm4_state`/`ac_pm4.h`, GPU feature flags in `radeon_info`, register/opcode macros from `sid.h`, debug register naming via `ac_get_register_name`.
- **Integration role:** Core low-level packet encoder used by higher AMD driver layers to program registers safely and compactly across GFX generations; also feeds SQTT debug metadata (`spi_shader_pgm_lo_reg`).
- **Risks:** Complex packed/unpacked rewrite logic is stateful and easy to break; privileged-reg handling is generation-specific; `ac_pm4_finalize` sets `last_opcode = PKT3_SET_SH_REG` after packed-to-regular rewrite (worth validating intent for non-SH paths).
- **Study notes:** Trace call flow: `ac_pm4_set_reg` → opcode selection/pairs conversion → `ac_pm4_set_reg_custom` → `ac_pm4_cmd_end` → `ac_pm4_finalize` at next command boundary.

## `sources/graphics/mesa/src/amd/common/ac_pm4.h`
- **Purpose:** Declares PM4 state container and API for command construction/emission.
- **Important symbols/config:** `struct ac_pm4_state` fields (`last_reg`, `last_opcode`, `packed_is_padded`, `debug_sqtt`, flexible `pm4[]` tail), creation/destruction and emit entry points.
- **Dependencies:** `ac_gpu_info.h` for `radeon_info`; forward-declared `ac_cmdbuf`.
- **Integration role:** Shared contract between packet-encoding code and users in AMD common/radeon drivers.
- **Risks:** Struct layout assumptions are critical (tail array extension); misuse of `max_dw`/`ndw` can overflow packet buffer.
- **Study notes:** Keep mental model of `last_*` fields as incremental packet-builder state, not just metadata.

## `sources/graphics/mesa/src/amd/common/ac_rgp.c`
- **Purpose:** Serializes SQTT/RGP capture files (`.rgp`) including header, ASIC/CPU/API metadata, SQTT traces, code objects, queue timings, clock calibration, and SPM/derived-SPM data.
- **Important symbols/config:** SQTT chunk/file structs, `ac_sqtt_fill_*` helpers, GFX/VRAM enum translation functions, `ac_sqtt_dump_data`, `ac_dump_rgp_capture`, derived-SPM selection (`ac_use_derived_spm_trace`).
- **Dependencies:** `ac_rgp.h` data model, `ac_spm.h`, `ac_sqtt.h`, `ac_shader_util.h`, `ac_gpu_info.h`, util list/time/process helpers, `libelf`-guarded code path.
- **Integration role:** End-of-pipeline profiler export bridge: converts internal trace/correlation structures into RGP-consumable binary format.
- **Risks:** Binary format correctness depends on strict struct sizes/offset math and `fseek` ordering; Linux-specific CPU parsing (`/proc/cpuinfo`); many `UNREACHABLE` mappings require up-to-date enum coverage; provided snippet shows unusual `switch` formatting in queue-event write path, worth compile-checking in-source.
- **Study notes:** Read in order: file/chunk headers → per-chunk fill funcs → `ac_sqtt_dump_data` write sequence → public `ac_dump_rgp_capture`.

## `sources/graphics/mesa/src/amd/common/ac_rgp.h`
- **Purpose:** Defines in-memory RGP capture model (code objects, loader events, PSO correlation, queue timing, calibration) and dump API.
- **Important symbols/config:** `rgp_code_object_record`, `rgp_shader_data`, record list containers with `simple_mtx_t`, queue/event enums, `ac_rgp_capture_info`.
- **Dependencies:** shader stage enums, Mesa intrusive lists, mutex utility.
- **Integration role:** Shared schema between runtime trace collection and file-serialization code (`ac_rgp.c`, ELF packer).
- **Risks:** Thread-safe record mutation depends on correct external lock usage; many fixed-size fields (`rt_shader_name[32]`, object name[64]) can truncate silently.
- **Study notes:** Map each `*_record` struct to the corresponding SQTT chunk writer in `ac_rgp.c`.

## `sources/graphics/mesa/src/amd/common/ac_rgp_elf_object_pack.c`
- **Purpose:** Builds 64-bit AMDGPU ELF code-object blobs embedded in RGP captures, including `.text`, `.symtab`, and msgpack metadata in `.note`.
- **Important symbols/config:** `ac_rgp_file_write_elf_object`, `ac_rgp_write_msgpack`, stage-name tables, `get_lowest_shader`, ELF string table constants, section header index assumptions.
- **Dependencies:** `libelf` types, `ac_msgpack`, `ac_rgp.h`, bit-scan/math utils.
- **Integration role:** Converts collected shader binaries + metadata into profiler-friendly per-pipeline code object records.
- **Risks:** Hardcoded ELF section ordering/index constants and manual offset accounting are fragile; large base-address gaps inflate files; global non-const tables are mutable.
- **Study notes:** Verify invariants around alignment (`4`, `256`) and `record->num_shaders_combined` consistency with filtered shader mask.

## `sources/graphics/mesa/src/amd/common/ac_rtld.c`
- **Purpose:** Lightweight runtime ELF linker/loader for AMD shader parts: opens in-memory ELFs, computes section layout, uploads code, resolves symbols, applies relocations.
- **Important symbols/config:** `ac_rtld_open/close/upload`, `ac_rtld_read_config`, `apply_relocs`, `resolve_symbol`, debug markers and optional `halt_at_entry`/`waitcnt_wa`.
- **Dependencies:** `libelf/gelf`, shader config parser (`ac_binary`), GPU info/options in `ac_rtld.h`, endian helpers.
- **Integration role:** Bridges compiler-produced ELF objects to executable GPU memory images with relocations and optional multi-part composition.
- **Risks:** Supports `SHT_REL` only (rejects `SHT_RELA`); requires correct external symbol callback for unresolved refs; strict section flag/type expectations can reject unexpected ELF variants.
- **Study notes:** Two-pass design is key: pass 1 layout, pass 2 upload+relocate. Track `is_pasted_text` behavior for `.text` concatenation.

## `sources/graphics/mesa/src/amd/common/ac_rtld.h`
- **Purpose:** Public interface/types for runtime shader ELF loading/uploading.
- **Important symbols/config:** `ac_rtld_binary`, `ac_rtld_open_info`, `ac_rtld_upload_info`, options (`halt_at_entry`, `waitcnt_wa`), external symbol callback typedef.
- **Dependencies:** AMD family/gfx enums, shader stage enums, stdint/bool.
- **Integration role:** Contract used by compiler/runtime components to prepare code objects for GPU execution.
- **Risks:** Lifetime rule is strict: input ELF memory must remain valid until `ac_rtld_close`; callback misuse can break relocation correctness.
- **Study notes:** `rx_size` is required allocation size; `exec_size` is informational (not full allocated footprint).

## `sources/graphics/mesa/src/amd/common/ac_shader_args.c`
- **Purpose:** Utility routines to define shader ABI argument/return layouts and post-process PS VGPR argument compaction.
- **Important symbols/config:** `ac_add_arg`, `ac_add_return`, `ac_add_preserved`, `ac_compact_ps_vgpr_args`, `ac_get_color_interp_arg`.
- **Dependencies:** `ac_shader_args.h`, NIR component validation.
- **Integration role:** Central helper used during shader ABI construction before LLVM/ACO emission.
- **Risks:** Relies on caller discipline for argument ordering and validity; compaction must stay consistent with compiler-emitted `spi_ps_input_addr`.
- **Study notes:** `ac_compact_ps_vgpr_args` mirrors LLVM’s elimination of unused FS inputs; mismatch here can misbind VGPRs.

## `sources/graphics/mesa/src/amd/common/ac_shader_args.h`
- **Purpose:** Declares comprehensive AMD shader argument schema across graphics/compute/mesh/task/RT stages.
- **Important symbols/config:** `struct ac_shader_args` with per-argument descriptors + named semantic slots, `AC_MAX_ARGS`, inline push constant limits, arg type/regfile enums.
- **Dependencies:** basic C types and C++ guards.
- **Integration role:** Shared ABI map across frontend lowering, backend codegen, and driver runtime setup.
- **Risks:** Large static schema is easy to desync with actual calling conventions across GFX generations; bitfield comments encode critical hardware semantics.
- **Study notes:** Treat as canonical ABI catalog; check stage-specific comments for generation differences (notably GS, CS GFX12, RT fields).

## `sources/graphics/mesa/src/amd/common/ac_shader_debug_info.h`
- **Purpose:** Defines lightweight mapping from shader binary offsets to debug metadata (currently source-location info).
- **Important symbols/config:** `enum ac_shader_debug_info_type`, `struct ac_shader_debug_info` with `src_loc` union member and `offset`.
- **Dependencies:** stdint only.
- **Integration role:** Debug/profiling plumbing for associating hardware instruction ranges with source/SPIR-V locations.
- **Risks:** `file` is raw `char*` with ownership/lifetime unspecified in this header.
- **Study notes:** Current extensibility point is the `type` + union pattern; only one type exists now.

## `sources/graphics/mesa/src/amd/common/ac_shader_util.c`
- **Purpose:** Broad collection of AMD shader/hardware utility logic: format mappings, shader export config, workgroup/LDS sizing, cache flag translation, NGG/GS/tess tuning, debug printers.
- **Important symbols/config:** `ac_get_tbuffer_format`, vertex format tables (`vb_formats_*`), `ac_get_safe_fetch_size`, `ac_choose_spi_color_formats`, `ac_compute_num_tess_patches`, `ac_ngg_compute_subgroup_info`, `ac_get_hw_cache_flags`.
- **Dependencies:** GPU info (`radeon_info`, gfx level), register format macros (`amdgfxregs.h`), pipe format enums, compiler info.
- **Integration role:** Shared policy layer encoding hardware constraints/workarounds used by multiple AMD drivers and shader backends.
- **Risks:** Highly generation-dependent branches; many assertions/`UNREACHABLE` paths can become stale as new formats/features appear; performance-sensitive heuristics (late alloc, NGG sizing, tess patch count) can regress behavior if changed casually.
- **Study notes:** Break into themes when studying: export formats, buffer/vertex formats, image dims, workload sizing, cache/coherency semantics, debug-print helpers.

## `sources/graphics/mesa/src/amd/common/ac_shader_util.h`
- **Purpose:** Declares shader utility APIs/types/constants for AMD common code, including memory/cache semantics and subgroup info structs.
- **Important symbols/config:** `enum ac_access_type`, `enum ac_cache_flags`, GFX12 scope/temporal enums, `union ac_hw_cache_flags`, `ac_vtx_format_info`, subgroup info structs, inline LDS helpers.
- **Dependencies:** shader/binary/family headers, pipe formats, math helpers.
- **Integration role:** Public interface layer for the logic implemented in `ac_shader_util.c`; central shared include for shader/backend code.
- **Risks:** API breadth is large; subtle semantic contracts (especially cache flags and GFX12 scope behavior) are easy to misuse.
- **Study notes:** For memory semantics, read header comments first, then confirm implementation in `ac_get_hw_cache_flags` for each gfx generation.

