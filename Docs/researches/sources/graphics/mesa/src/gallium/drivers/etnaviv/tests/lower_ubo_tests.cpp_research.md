# Research: sources/graphics/mesa/src/gallium/drivers/etnaviv/tests/lower_ubo_tests.cpp

Source group: `group-021035-2e74a4073d1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/tests/lower_ubo_tests.cpp`

### Purpose
Unit tests (GoogleTest) for `etna_nir_lower_ubo_to_uniform(nir_shader*)`, validating when NIR `load_ubo` operations can or cannot be lowered into `load_uniform` for the etnaviv driver path.

### Important symbols and configuration
- `extern bool etna_nir_lower_ubo_to_uniform(nir_shader *shader);`
  - Declared manually in `extern "C"` to avoid including broader etnaviv headers.
- Test fixture: `class nir_lower_ubo_test : public ::testing::Test`
  - Owns `nir_builder b`.
  - Constructor:
    - `glsl_type_singleton_init_or_ref()`
    - `nir_builder_init_simple_shader(MESA_SHADER_VERTEX, &options, "ubo lowering tests")`
  - Destructor:
    - Dumps shader on failure via `nir_print_shader(...)`
    - Frees shader with `ralloc_free(...)`
    - `glsl_type_singleton_decref()`
- Helpers:
  - `intrinsic(nir_intrinsic_op op)`: returns first matching intrinsic instruction.
  - `count_intrinsic(nir_intrinsic_op op)`: counts matching intrinsics.

### Test coverage behavior
- `nothing_to_lower`: shader already uses `load_uniform`; lowering returns `false`.
- `basic`: create uniform load, run `nir_lower_uniforms_to_ubo(...)`, then expect lowering back to uniform succeeds; validates offset preserved (`4`) and no `load_ubo` remains.
- `index_not_null`: UBO index constant `1` (non-zero) should **not** lower.
- `indirect_index`: non-constant/computed index should **not** lower.
- `indirect_offset`: non-constant/computed offset should **not** lower.

### Dependencies
- External libs/frameworks:
  - `gtest/gtest.h`
- Mesa NIR APIs:
  - `nir.h`, `nir_builder.h`
  - Building and validating IR: `nir_load_uniform`, `nir_load_ubo`, `nir_validate_shader`
  - Passes: `nir_lower_uniforms_to_ubo`, `nir_opt_constant_folding`
  - Introspection macros: `nir_foreach_block`, `nir_foreach_instr`, `nir_instr_as_intrinsic`
- Etnaviv integration point:
  - `etna_nir_lower_ubo_to_uniform` implementation lives elsewhere in driver code.

### Integration role
This file is a regression/contract test for a driver-specific NIR lowering pass. It checks pass return value semantics (changed vs unchanged), structural IR outcomes (intrinsic type counts), and a concrete source operand value after lowering.

### Risks and gaps
- Focuses on simple scalar loads; no vectors, multiple loads, or mixed intrinsics in one shader.
- Assumes constant folding effects in `basic`; behavior may shift if pass ordering changes.
- Only vertex shader stage (`MESA_SHADER_VERTEX`) is covered.
- `intrinsic(...)` returns first match only; would miss ambiguity in multi-intrinsic scenarios.
- No explicit assertions on metadata preservation (alignment/range fields) post-transform.

### Study notes
- This is a good entry point for understanding etnaviv’s UBO-lowering constraints: likely requires UBO index `0` and constant offset.
- The `basic` round-trip (`uniform -> ubo -> uniform`) is useful to isolate this pass from frontend generation differences.
- Failure-path shader dump in fixture destructor is valuable for debugging transformed NIR IR.

