# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_nir_analyze_boolean_resolves.c

Source group: `group-021500-a55737510886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir.h`
- **Purpose:** Central ELK↔NIR interface header for pass declarations, helper inlines, and compile-time options shared across Intel backend stages.
- **Important symbols/configuration:** Boolean resolve flags in `instr->pass_flags` (`ELK_NIR_BOOLEAN_*`), `elk_nir_compiler_opts`, UBO helper inlines (`*_is_pushable`, `*_get_push_block`, `*_get_bti`), fragment output packing masks/shifts, and pass entry points like `elk_preprocess_nir`, `elk_postprocess_nir`, `elk_nir_optimize`.
- **Dependencies:** NIR core (`nir.h`, `nir_builder.h`), ELK compiler structs (`elk_compiler.h`), Intel device info/prog-data types via included headers.
- **Integration role:** Defines the NIR pipeline contract used by stage compilers and lowering/analysis passes before EU codegen.
- **Risks:** Boolean resolve semantics are Gen<=5-sensitive; UBO source interpretation depends on `nir_intrinsic_resource_intel` shape; misuse of helper assumptions (e.g., “only call on src[0] of load_ubo”) can miscompile.
- **Study notes:** Use this as the index for pass order and capabilities; map each declared pass to its `.c` implementation.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_analyze_boolean_resolves.c`
- **Purpose:** NIR analysis pass to mark where boolean values must be “resolved” for older Intel hardware boolean encoding behavior.
- **Important symbols/configuration:** `get_resolve_status_for_src`, `src_mark_needs_resolve`, ALU-op-specific handling in `analyze_boolean_resolves_block`, exported `elk_nir_analyze_boolean_resolves`.
- **Dependencies:** NIR IR traversal APIs; resolve-state bit definitions from `elk_nir.h`.
- **Integration role:** Annotates instructions for later codegen/lowering so unresolved CMP-style booleans are only resolved when required.
- **Risks:** Correctness depends on op classification; missing an op or wrong status propagation can produce invalid truth values in arithmetic/control-flow consumers.
- **Study notes:** Focus on the 3-step ALU logic and the special-case treatment of `b32csel` and bitwise boolean ops.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_analyze_ubo_ranges.c`
- **Purpose:** Heuristically selects best UBO ranges to push as constants instead of pull loads.
- **Important symbols/configuration:** `ubo_block_info` bitfield/usage counters, range scoring `score() = 2*benefit - length`, sort comparator, top-N selection based on `constant_buffer_0_is_relative` and `uses_regular_uniforms`.
- **Dependencies:** NIR intrinsic scanning, Mesa hash table, `util_dynarray`, ELK UBO helper inlines.
- **Integration role:** Produces `elk_ubo_range out_ranges[4]` consumed by backend push-constant setup.
- **Risks:** 32-byte granularity and 64-bit offset bitmask can underrepresent large offsets; heuristic may be suboptimal for loop-heavy or sparse access patterns.
- **Study notes:** Good target for tuning experiments (range merge TODO, loop weighting TODO).

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_attribute_workarounds.c`
- **Purpose:** Injects shader-side fixes for legacy vertex attribute formats (GL_FIXED, 2_10_10_10_REV, BGRA/normalize/sign quirks).
- **Important symbols/configuration:** `apply_attr_wa_instr`, flag-driven transforms (`ELK_ATTRIB_WA_*`), pass wrapper `elk_nir_apply_attribute_workarounds`.
- **Dependencies:** NIR builder utilities and attribute workaround flags provided externally per attribute index.
- **Integration role:** Runs over `load_input` intrinsics to materialize hardware-missing conversions prior to main optimization/codegen.
- **Risks:** Wrong per-attribute flagging yields silent value corruption; signed normalization math is spec-sensitive.
- **Study notes:** Trace flag composition at caller sites to understand when each conversion path is active.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_lower_alpha_to_coverage.c`
- **Purpose:** Lowers alpha-to-coverage by explicitly computing dither mask and combining it with sample mask writes in FS.
- **Important symbols/configuration:** `build_dither_mask`, relocation/reordering of sample-mask store, optional runtime toggle via `ELK_SOMETIMES` and `INTEL_FS_CONFIG_ALPHA_TO_COVERAGE`.
- **Dependencies:** FS output conventions (`store_output` encoding via `ELK_NIR_FRAG_OUTPUT_*`), NIR builder/intrinsics.
- **Integration role:** Ensures deterministic alpha-to-coverage behavior in NIR before final backend emission.
- **Risks:** Assumes presence/order of final output stores and vec4 color; stale `shader_info` handled defensively but still fragile around unusual output lowering.
- **Study notes:** Verify interaction with passes that rewrite FS outputs to temporaries.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_lower_cs_intrinsics.c`
- **Purpose:** Rewrites compute/workgroup system-value intrinsics (`local_invocation_id/index`, `num_subgroups`) into explicit arithmetic.
- **Important symbols/configuration:** `compute_local_index_id` (multiple lane-order strategies), derivative-group-specific mappings, `lower_intrinsics_state`.
- **Dependencies:** NIR builder + compute shader metadata (`workgroup_size_variable`, `derivative_group`, textures/images counts).
- **Integration role:** Normalizes CS intrinsics to forms backend can reliably handle across hardware capabilities.
- **Risks:** Complex ID mapping logic has many mode-dependent branches; derivative-group constraints enforced by asserts and can break if front-end invariants change.
- **Study notes:** Compare X-major/Y-major/1x4/quad layouts to memory-access patterns and derivative requirements.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_lower_storage_image.c`
- **Purpose:** Lowers storage image ops (load/store/atomic/size) for unsupported typed formats/hardware by conversion and raw-addressed access.
- **Important symbols/configuration:** Image param loads (`image_deref_load_param_intel`), address computation `image_address`, format conversion helpers (`convert_color_for_load/store`), per-op lowering functions, options struct `elk_nir_lower_storage_image_opts`.
- **Dependencies:** ISL format/layout APIs, NIR format conversion helpers, Intel device info, NIR image lowering infra.
- **Integration role:** Bridges API-level image semantics to hardware message capabilities, including fallback raw paths and bounds checks.
- **Risks:** High complexity in tiling/swizzle math and legacy platform quirks (IVB/VLV hangs on non-RAW untyped access); conversion mismatches can cause subtle format bugs.
- **Study notes:** Start with typed-path vs raw-path decision tree, then deep-dive `image_address` and per-format pack/unpack.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_options.c`
- **Purpose:** Defines NIR compiler option presets for ELK scalar and vec4 backends.
- **Important symbols/configuration:** `COMMON_OPTIONS`, `COMMON_SCALAR_OPTIONS`, exported `elk_scalar_nir_options` and `elk_vector_nir_options`; knobs for lowering, scalarization, indirect IO support, unroll limits.
- **Dependencies:** NIR `nir_shader_compiler_options` structure and Mesa shader stage bitfields.
- **Integration role:** Front-door policy that shapes NIR form before ELK-specific passes/backend selection.
- **Risks:** Option drift can cause backend regressions or missed optimizations; scalar/vector divergence must stay intentional.
- **Study notes:** Cross-check with backend capabilities when changing any lowering flag.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_options.h`
- **Purpose:** Public declarations for ELK NIR option presets.
- **Important symbols/configuration:** `extern` declarations of scalar/vector `nir_shader_compiler_options`.
- **Dependencies:** `nir.h`.
- **Integration role:** Allows stage compilers to select option profile without coupling to implementation file.
- **Risks:** Minimal; mostly linkage/interface consistency.
- **Study notes:** Useful as the stable include point for option consumers.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_private.h`
- **Purpose:** Internal NIR-related ELK helper declarations for opcode/type mapping.
- **Important symbols/configuration:** `elk_cmod_for_nir_comparison`, `elk_lsc_aop_for_nir_intrinsic`, `elk_type_for_nir_type`.
- **Dependencies:** `elk_reg.h`, `nir.h`, Intel device info.
- **Integration role:** Shared private bridge between NIR semantics and ELK/EU encoding decisions.
- **Risks:** Mapping mismatch directly affects emitted instruction semantics.
- **Study notes:** Pair with implementation files when auditing atomic/compare lowering.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_nir_trig_workarounds.py`
- **Purpose:** Codegen script producing algebraic NIR passes for trig hardware workarounds.
- **Important symbols/configuration:** `TRIG_WORKAROUNDS` (scale sin/cos by `0.99997`), `LIMIT_TRIG_INPUT_RANGE_WORKAROUND` (modulo `2π`), generated pass names `elk_nir_apply_trig_workarounds` and `elk_nir_limit_trig_input_range_workaround`.
- **Dependencies:** `nir_algebraic` generator module (import path supplied via CLI).
- **Integration role:** Generates C pass code included in build to patch pre-KBL trig behavior.
- **Risks:** Pattern matching excludes constants by design; numeric workaround is approximate and hardware-era specific.
- **Study notes:** Track generated output in build artifacts when debugging trig behavior differences.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_packed_float.c`
- **Purpose:** Converts between 32-bit float and Intel packed VF 8-bit float-like immediate encoding.
- **Important symbols/configuration:** `elk_float_to_vf`, `elk_vf_to_float`, `union fu` bitfield decomposition.
- **Dependencies:** `elk_reg.h` (type declarations/prototypes).
- **Integration role:** Supports VF immediates used by EU instruction encoding paths.
- **Risks:** Bitfield and edge-case handling (`±0`, rejected values, range/precision checks) are delicate and architecture-assumption dependent.
- **Study notes:** Good candidate for targeted unit tests around boundaries (`0.125`, exponent overflow, signed zero).

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_predicated_break.cpp`
- **Purpose:** CFG/peephole optimization replacing `IF + BREAK + ENDIF` with predicated jump, and sometimes predicating `WHILE`.
- **Important symbols/configuration:** Loop `continue` tracking via `loop_continue_tracking`, main pass `elk_opt_predicated_break`.
- **Dependencies:** ELK backend CFG/block/instruction utilities.
- **Integration role:** Reduces loop instruction count and control-flow overhead in backend IR.
- **Risks:** CFG relinking is subtle; correctness relies on control-flow assumptions and `has_continue` guard for WHILE predication.
- **Study notes:** Audit block-link updates and the documented FIXME around physical loop links.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_private.h`
- **Purpose:** Internal shared C++ declarations for SIMD compile-selection policy and a few platform workarounds/utilities.
- **Important symbols/configuration:** `elk_simd_selection_state`, `elk_simd_*` helpers, `elk_needs_unlit_centroid_workaround`, `SIMD_COUNT`.
- **Dependencies:** `elk_compiler.h`, `std::variant`, device/prog-data types.
- **Integration role:** Coordinates multi-SIMD compile attempts and final mode choice in CS/BS paths.
- **Risks:** Selection heuristics affect performance/fallback behavior; error tracking arrays depend on consistent SIMD index semantics.
- **Study notes:** Follow call chain of `elk_simd_should_compile`/`elk_simd_select` in stage compilers.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_reg.h`
- **Purpose:** Core EU register abstraction (`struct elk_reg`) plus extensive constructors/utilities for types, swizzles, regions, immediates, and addressing.
- **Important symbols/configuration:** Register-file constants (`ELK_MAX_GRF`, `GFX7_MRF_HACK_START`), swizzle macros/helpers, `type_sz`, register constructors (`elk_vec*`, `elk_imm_*`, `retype`, `stride`, `subscript`), equality/negation checks.
- **Dependencies:** ELK EU defines/types, utility macros, Intel device info.
- **Integration role:** Fundamental API used by instruction selection, optimization, and code emission.
- **Risks:** Inline-heavy bitfield math is error-prone; immediate/type corner cases and XE2 GRF addressing helpers require careful platform awareness.
- **Study notes:** Treat as the “register DSL”; understand regioning and swizzle composition first.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_reg_type.c`
- **Purpose:** Maps abstract `elk_reg_type` to/from generation-specific hardware encodings, including 3-src forms and size/string helpers.
- **Important symbols/configuration:** per-gen lookup tables (`gfx4/6/7/8_hw_type`, `gfx*_hw_3src_type`), conversion APIs (`elk_reg_type_to_hw_type`, inverse mappings), `elk_reg_type_to_size`, `elk_reg_type_to_letters`.
- **Dependencies:** `elk_reg.h`, EU defines, Intel device info.
- **Integration role:** Central compatibility layer between backend IR typing and EU binary encoding fields.
- **Risks:** Wrong per-gen table entry causes invalid instruction encoding; assertions catch some but not all integration misuse.
- **Study notes:** Verify any new type/hardware support by extending all forward/reverse tables consistently.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_reg_type.h`
- **Purpose:** Declares register type enum/classification helpers and conversion API surface.
- **Important symbols/configuration:** `enum elk_reg_type`, predicates (`*_is_floating_point`, `*_is_integer`, `*_is_unsigned_integer`), `elk_reg_type_from_bit_size`, invalid sentinels.
- **Dependencies:** C/C++ compatibility wrappers; forward decls for device info/reg file.
- **Integration role:** Shared type contract consumed throughout frontend/backend lowering and encode logic.
- **Risks:** Inline conversion helper uses `UNREACHABLE` on unsupported combos; callers must enforce valid domains.
- **Study notes:** Keep in sync with `elk_reg_type.c` when adding type variants.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_schedule_instructions.cpp`
- **Purpose:** Implements list scheduling for FS/vec4 backend instructions with dependency DAGs, latencies, issue-time modeling, and heuristics (including pre/post-RA modes).
- **Important symbols/configuration:** `elk_schedule_node`, `elk_instruction_scheduler` base, FS and vec4 derived schedulers, dependency builders (`RAW/WAW/WAR`, barriers, cross-lane deps), latency models (`set_latency_gfx4/gfx7`), candidate selection heuristics, register-pressure-aware pre-RA scheduling.
- **Dependencies:** Backend IR (`elk_fs`, `elk_vec4`), CFG, liveness analysis, ISA/device info, allocator utilities.
- **Integration role:** Major performance pass between optimization and final emission; also affects spill pressure pre-RA.
- **Risks:** Very high complexity and hardware-tuned constants; subtle dependency mistakes can break correctness, while heuristic changes can cause large perf regressions.
- **Study notes:** Start with DAG construction and `choose_instruction_to_schedule`; separate correctness deps from heuristic ordering logic.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_shader.cpp`
- **Purpose:** Shared backend utility implementations (type/opcode mappings, immediate transforms, instruction metadata helpers, CFG mutation helpers) plus TES compile entrypoint.
- **Important symbols/configuration:** `elk_type_for_base_type`, `elk_math_function`, `elk_instruction_name`, immediate ops (`elk_saturate_immediate`, `elk_negate_immediate`, `elk_abs_immediate`), backend instruction capability predicates, block/IP mutation methods, `elk_compile_tes`.
- **Dependencies:** Broad backend stack (`elk_cfg`, `elk_eu`, FS/vec4 visitors, NIR lowering, debug utilities, compiler/prog-data structs).
- **Integration role:** Glue layer between NIR-stage preparation and backend IR/codegen; central utility code used across many passes.
- **Risks:** Huge opcode switch surfaces are easy to desync when adding opcodes; instruction removal/insert IP accounting is delicate.
- **Study notes:** For feature work, trace through `elk_compile_tes` pipeline and corresponding helper predicates used by optimization passes.

---

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_shader.h`
- **Purpose:** Main backend shader interface header for C++ compiler classes and C-callable helpers.
- **Important symbols/configuration:** `elk_backend_shader` base class, scheduler mode enum, utility APIs (`elk_instruction_name`, immediate transforms, `elk_opt_predicated_break`, `elk_texture_offset`), indirect-lowering policy helper `elk_nir_no_indirect_mask`, scratch-size helper.
- **Dependencies:** CFG/compiler/NIR headers; C++ analysis/allocator headers when in C++ mode.
- **Integration role:** Defines cross-module contracts for backend construction, analysis invalidation, scheduling entrypoints, and shared compile helpers.
- **Risks:** Policy helpers (indirect mask, scratch sizing) encode hardware constraints; mismatches with pass behavior can trigger unsupported accesses/spills.
- **Study notes:** Use as the architectural map for backend class responsibilities and externally visible utility hooks.

