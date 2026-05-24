### Chunk Notes: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c` (chunk `...00003-of-00003`)

- **Purpose**
  - Implements late-stage VSIR validation and core optimization/transformation orchestration.
  - Validates instruction typing, control-flow structure, shader-stage constraints, declaration correctness, SSA usage, and operand ownership.
  - Runs iterative optimization passes (copy propagation, output copy hoisting, CSE, DCE) and high-level transform pipelines for early/lowering/full program transforms.

- **Important symbols / configuration**
  - `vsir_program_validate()` is the central validator entrypoint; gated by `VKD3D_SHADER_CONFIG_FLAG_FORCE_VALIDATION`.
  - `vsir_validator_instructions[]` maps opcodes to expected dst/src arity and per-op validator callbacks.
  - Type-check helpers: `vsir_validate_elementwise_operation()`, `vsir_validate_comparison_operation()`, `vsir_validate_cast_operation()`, `vsir_validate_shift_operation()`.
  - CF validators: `vsir_validate_if/else/endif/loop/endloop/rep/endrep/switch/endswitch/label/branch`.
  - Ownership safety: `vsir_program_validate_src_operands_owners()` ensures each `vsir_src_operand` node is owned once.
  - Transform wrapper: `vsir_transform_()` runs a pass, then re-validates immediately.
  - Optimization passes:
    - `vsir_program_copy_propagation()`
    - `vsir_program_output_copy_hoisting()`
    - `vsir_program_cse()`
    - `vsir_program_dce()`
  - Fixed-point optimizer: `vsir_optimize()` loops while `ctx->progress`.
  - Pipeline entrypoints:
    - `vsir_program_transform_early()`
    - `vsir_program_lower_d3dbc()`
    - `vsir_program_transform()`
    - `vsir_program_optimize()`

- **Dependencies**
  - IR/program model types (`vsir_program`, `vkd3d_shader_instruction`, operand/register/data-type enums).
  - Program iterator API (`vsir_program_iterator_*`), instruction builders/mutators (`vsir_instruction_init_with_params`, `vkd3d_shader_instruction_make_nop`).
  - Validation/logging/error infra (`validator_error`, `TRACE/WARN`, location tracking).
  - Utility/data-structure helpers (`vkd3d_array_reserve`, `vkd3d_calloc/free`, RB-tree, bitmap helpers, liveness tracker).

- **Integration role**
  - Sits at the boundary between parsed/lowered VSIR and backend-target emission.
  - Enforces IR invariants after each transform pass, making pipeline failures local and diagnosable.
  - Encodes backend-conditional behavior (e.g., different flattening/materialization decisions for `GLSL`/`MSL`, SM6 vs pre-SM6 branches).

- **Risks / maintenance hot spots**
  - Large opcode switch tables (`side effects`, validation dispatch) are drift-prone when new opcodes are added.
  - Control-flow depth tracking in optimization passes is selective; assumptions about which CF opcodes appear at that stage must stay true.
  - Ownership/lifetime assumptions around embedded operand pointers are strict; malformed sharing can trigger subtle validation failures.
  - Re-validation after every transform improves safety but can amplify compile-time cost on large shaders.

- **Study notes**
  - Read this chunk as “contract + optimizer core”: validator defines legal VSIR, transforms rely on those guarantees.
  - Pass ordering matters: copy-prop/hoisting/CSE create opportunities, DCE cleans up; loop-to-fixed-point is key.
  - For debugging regressions, inspect `vsir_transform_()` warnings plus post-pass validation failure to identify the first bad pass quickly.
