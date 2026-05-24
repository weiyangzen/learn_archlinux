## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c` (chunk `8e7a40f020f9-00003-of-00003`)

### Purpose
This chunk covers late-stage HLSL codegen for two major areas:
- SM4/SM5 reflection metadata (`RDEF`) emission.
- IR lowering/normalization pipeline for entry functions, including loop unrolling, intrinsic emulation, semantic/resource wiring, and final VSIR emission orchestration.

### Important symbols and configuration
- `sm4_data_type()`, `sm4_resource_type()`, `sm4_class()`, `sm4_base_type()`
  - Map internal HLSL type model to D3D reflection enums.
- `struct rdef_ctx`, `rdef_write_type()`, `sm4_generate_rdef()`
  - Build bytecode reflection tables (resources, cbuffers, variables, type descriptors, creator string).
  - Handles SM5+ header extensions (`TAG_RD11`, `TAG_RD11_REVERSE`, extra descriptor sizes, register space/id for 5.1+).
- Loop unrolling stack:
  - `loop_unrolling_unroll_loop()`, `unroll_loops()`, `identify_loop_limiters()`, `loop_unrolling_execute()`.
  - Uses synthetic vars (`broken`, `continued`) and repeated simplification/copy-prop to flatten loops.
  - SM1-specific limiter detection logic via `identify_limiter_uniform()` and `is_instr_constant_lt_var()`.
- Intrinsic lowering helpers:
  - `lower_countbits`, `lower_ctz`, `lower_f16tof32`, `lower_f32tof16`, `lower_find_msb`, `lower_isinf`.
  - Implemented by compiling internal helper HLSL snippets and replacing IR ops with calls.
- Main pipeline:
  - `process_entry_function()` performs most lowering/validation/optimization/register-prep passes.
  - `hlsl_emit_vsir()` validates profile attributes, prepares globals/entry/patch functions, allocates resources/registers, emits reflection (`ctab`/`rdef`) and backend VSIR (`sm1`/`sm4`).

### Dependencies and collaborators
- Strongly coupled to HLSL IR infrastructure:
  - Node/block APIs (`hlsl_block_*`, `hlsl_ir_*`, `replace_ir`, `hlsl_transform_ir`, `compute_liveness`, `dce`).
- Reflection/bytecode utilities:
  - `vkd3d_bytecode_buffer`, `put_u32`, `put_string`, `bytecode_align`, `set_u32`.
- Profile/version gates:
  - `hlsl_version_ge/lt`, `ctx->profile->type`, shader model major/minor.
- Resource model and register allocation:
  - Buffer/object allocators, semantic register assignment, descriptor/signature generation.

### Integration role
This is the “final shaping + emit” path from processed HLSL IR to:
- Validated, profile-conformant entrypoint IR.
- Allocated descriptors/registers/signatures.
- Reflection blobs (`RDEF`/`CTAB`).
- Target-specific VSIR for SM1 or SM4+ backends.

### Risks and fragile points
- Multiple `vkd3d_unreachable()` sites assume exhaustive enum coverage; new enum values can hard-fail.
- Reflection writer has explicit `FIXME` fields (unknown values, compile flags, multisample count, double defaults), which may cause compatibility gaps.
- Loop unrolling is complex and pass-order-sensitive; small IR shape changes can alter unroll success and limiter detection behavior.
- Internal-string intrinsic lowering depends on successful internal compile and exact type/component formatting.
- Many profile-dependent branches (SM1/2/3/4/5/5.1, shader-stage constraints) increase regression surface.

### Study notes
- Read `process_entry_function()` as the canonical pass order reference.
- Trace `loop_unrolling_execute()` with a sample `for` loop to understand `continue`/`break` rewriting and limiter inference.
- For reflection debugging, follow `sm4_generate_rdef()` offsets in order: header -> resources -> buffers -> vars -> type records -> creator.
- If investigating old-SM behavior, focus on the `profile->major_version < 4` branches and SM1 loop limiter comments.
