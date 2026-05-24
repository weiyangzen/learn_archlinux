# Research: sources/graphics/mesa/src/compiler/spirv/vtn_structured_cfg.c

Source group: `group-020884-261433a2109b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/spirv/vtn_opencl.c`

- **Purpose**
  - Translates `OpenCL.std` extended instructions and a small set of OpenCL core SPIR-V ops into NIR.
  - Uses three paths: direct NIR ALU mapping, hand-written special lowering, and libclc function-call fallback (via mangled names).

- **Important symbols/config**
  - `vtn_opencl_mangle`, `mangle_and_find`, `call_mangled_function`: C++-ABI-like mangling + lookup in current shader / `options->clc_shader`.
  - `fp16_lowering_supported`: per-op bitmask of params allowed for fp16->fp32 upcast fallback.
  - `handle_alu`, `handle_special`, `handle_clc_fn`, `handle_core`: layered lowering strategy.
  - `_handle_v_load_store`: implements `vload*`/`vstore*`/`vstore*_r` including half conversions and alignment behavior.
  - `handle_printf` + `vtn_add_printf_string`: builds `nir_printf` payload + string table.
  - Entry points: `vtn_handle_opencl_instruction`, `vtn_handle_opencl_core_instruction`.
  - Config-sensitive behavior: `b->options->clc_shader`, `b->options->printf`, `nb->shader->options->has_ldexp`.

- **Dependencies**
  - NIR builder/intrinsics, Mesa GLSL type utilities, `vtn_private.h` helpers, `OpenCL.std.h`, `util/u_printf.h`.

- **Integration role**
  - Extension-opcode handler plugged into SPIR-V front-end dispatch; produces SSA values or side effects (barriers, stores, printf).

- **Risks**
  - Mangling/name-lookup fragility across libclc/clang ABI quirks.
  - Many hard failures (`vtn_fail`) for unsupported op/type combinations.
  - fp16 fallback wrapper generation is complex and type-assumption heavy.
  - `vload/vstore` conversion path intentionally narrow (half<->float/double only).

- **Study notes**
  - Read flow in this order: opcode switch -> `handle_alu`/`handle_special` -> `handle_clc_fn`.
  - Track where dest values are pointer-return (`ret_deref`) vs direct SSA.

---

## `sources/graphics/mesa/src/compiler/spirv/vtn_private.h`

- **Purpose**
  - Core private interface for SPIR-V-to-NIR translation (`vtn_*`): shared data structures, error model, helpers, and cross-file APIs.

- **Important symbols/config**
  - Error/logging: `vtn_logf`, `vtn_warn`, `vtn_fail`, `vtn_fail_if`, `vtn_assert`.
  - Non-local error control: `vtn_setjmp`/`vtn_longjmp` portability path (MinGW special-case).
  - Lifetime macros: `vtn_alloc*` (linear allocator) vs NIR/ralloc allocations.
  - Core IR-ish structs: `vtn_value`, `vtn_type`, `vtn_pointer`, `vtn_variable`, `vtn_ssa_value`, `vtn_builder`, CFG structs.
  - Dispatch/prototypes for opcode families (`vtn_handle_alu`, `vtn_handle_subgroup`, `vtn_handle_opencl_instruction`, etc.).
  - Debug flags: `MESA_SPIRV_DEBUG_*` and `MESA_SPIRV_DEBUG(flag)`.

- **Dependencies**
  - NIR core/builder, SPIR-V headers/metadata, Mesa util containers (`u_dynarray`, hash/set/list idioms via included headers).

- **Integration role**
  - Contract layer used by all `vtn_*.c` modules; defines state threading and utility primitives that make translation code uniform.

- **Risks**
  - Longjmp-based failure model requires strict resource/lock discipline (documented in comments).
  - Large unions/bitfields and many inline validators make misuse easy if invariants drift.
  - Transitional `vtn_assert` usage can hide weak diagnostics vs targeted `vtn_fail_if`.

- **Study notes**
  - Treat this file as schema + API map first; then dive into implementation units referenced by prototypes.

---

## `sources/graphics/mesa/src/compiler/spirv/vtn_structured_cfg.c`

- **Purpose**
  - Converts SPIR-V structured control flow into valid NIR control flow, including emulation patterns when SPIR-V structure is richer than direct NIR constructs.

- **Important symbols/config**
  - Construct model: `vtn_construct_type_*` (`function`, `selection`, `loop`, `continue`, `switch`, `case`).
  - Branch model: `vtn_branch_type_*` (forward, breaks/continues/fallthrough, return/discard/ray/task terminators).
  - Pipeline:
    1. `sort_blocks` / `structured_post_order_traversal`
    2. `create_constructs`
    3. `find_innermost_constructs`
    4. `find_merge_pos` (early-merge detection)
    5. `set_branch_types`
    6. `vtn_emit_cf_func_structured`
  - Propagation helpers: `break_var`, `continue_var`, `fallthrough_var`, `vtn_emit_control_flow_propagation`.
  - Debug dump path gated by `MESA_SPIRV_DEBUG(STRUCTURED)`.

- **Dependencies**
  - `vtn_private.h`, SPIR-V op info, NIR CF builder APIs, `util/u_math.h`.

- **Integration role**
  - Core stage between parsed SPIR-V blocks and final NIR function bodies; enforces structured semantics and legal NIR CFG.

- **Risks**
  - High invariant density (parenting, block order, merge/continue positions); many assertions.
  - Early-merge and fallthrough handling are subtle; regressions can miscompile control flow.
  - Workarounds for invalid producer output (e.g., old dxil-spirv patterns) increase complexity.

- **Study notes**
  - Follow one function end-to-end with debug dumps enabled; verify how a branch type maps to emitted NIR jumps/ifs/loops.

---

## `sources/graphics/mesa/src/compiler/spirv/vtn_subgroup.c`

- **Purpose**
  - Lowers SPIR-V subgroup/ballot/shuffle/quad/reduction instructions to corresponding NIR intrinsics.

- **Important symbols/config**
  - `vtn_build_subgroup_instr`: common builder for intrinsic op + optional index + const indices.
  - `vtn_handle_subgroup`: opcode switch mapping many SPIR-V variants (core/KHR/AMD/INTEL aliases) onto NIR.
  - Validation/examples:
    - `OpGroupNonUniformElect` must return bool.
    - Ballot ops enforce `uvec4` where required.
    - Rotate checks `ClusterSize` power-of-two rule.
    - Quad ops set `fs.require_full_quads` for fragment shaders.
  - Group-operation mapping handles reduce/inclusive/exclusive/clustered modes.

- **Dependencies**
  - `vtn_private.h`, NIR subgroup intrinsics, SPIR-V opcode/group-op enums.

- **Integration role**
  - Subgroup-specific branch of SPIR-V opcode handling; returns SSA results inserted into builder state.

- **Risks**
  - Large opcode matrix with extension aliases can drift from spec/backend support.
  - Hard failures (`vtn_fail`, `UNREACHABLE`, asserts) on unexpected enum/count/type.
  - Clustered reduce path assumes specific word layout (`count` checks).

- **Study notes**
  - Best read by opcode families: ballots/votes, broadcasts/shuffles, quad ops, arithmetic/logical reductions/scans.

