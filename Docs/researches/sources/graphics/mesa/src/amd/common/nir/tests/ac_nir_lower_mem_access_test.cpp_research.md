# Research: sources/graphics/mesa/src/amd/common/nir/tests/ac_nir_lower_mem_access_test.cpp

Source group: `group-020709-e6e0f407bd64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/common/nir/tests/ac_nir_lower_mem_access_test.cpp`

- **Purpose**: Exhaustive unit-style regression coverage for `ac_nir_lower_mem_access_bit_sizes`, validating how AMD NIR memory intrinsics are rewritten across bit sizes, vector widths, alignments, access flags, and gfx levels.
- **Important symbols/config**:
  - `subtest`: parameter bundle (`gfx_level`, `use_llvm`, `op`, `num_components`, `bit_size`, `align_mul`, `align_offset`, `access`).
  - `create_shader(...)`: builds minimal compute shader with one chosen intrinsic (load/store SSBO/global/shared/scratch/push constants), sets align/access metadata.
  - `format_offset(...)` + `format_intrinsic(...)`: stringify intrinsic shape and derived offset algebra (`iadd`/`iand` chains with immediates) for debug/expected-output workflows.
  - `run_subtests(...)`: Cartesian sweep:
    - `bit_size`: 8,16,32,64
    - valid `num_components`
    - `align_mul`: powers of two up to element size
    - `align_offset`: `[0, align_mul)`
  - `print` flag in fixture: disabled by default; when enabled emits before/after lowering trace lines for manual golden updates.
- **Dependencies**:
  - GoogleTest (`gtest`), Mesa NIR builder/IR APIs, AMD compiler option plumbing (`ac_nir_set_options`), lowering pass (`ac_nir_lower_mem_access_bit_sizes`), Radeon gfx metadata structs.
- **Integration role**:
  - Sits in AMD common NIR test suite as a stability net for memory access legalization/splitting behavior.
  - Encodes architecture-sensitive expectations (e.g., GFX6/GFX11/GFX12, `ACCESS_SMEM_AMD`) without hardcoding exact transformed opcode text in assertions; mainly checks transformed intrinsic count/shape via traversal and optional textual diagnostics.
- **Risks / fragility**:
  - No explicit `EXPECT_*` assertions in `run_subtest`; current test mostly detects crashes/validation breaks and relies on optional print-based manual inspection.
  - `format_offset` only understands narrow offset expression forms; more complex offset DAGs print `unknown`, reducing diagnostic fidelity.
  - Gfx string formatting logic is custom and could drift from enum evolution.
- **Study notes**:
  - Good entry point for understanding AMD-side memory intrinsic lowering preconditions (alignment/access metadata handling).
  - To extend coverage, add explicit post-pass structural assertions (opcode/bit-size/component splits) rather than print-driven review.

## FILE: `sources/graphics/mesa/src/amd/common/nir/tests/ac_nir_lower_tex_coords_test.cpp`

- **Purpose**: Targeted regression test for `ac_nir_lower_tex_coords` in fragment shaders with divergent control flow (`terminate_if`) and multiple texture coordinate consumers, ensuring strict WQM coord insertion is correct and bounded.
- **Important symbols/config**:
  - `load_vec2_input(...)`: helper loading interpolated vec2 varyings from specific slots.
  - `create_shader(...)`: constructs fragment shader with:
    - barycentric pixel load,
    - divergent condition from interpolated input,
    - `nir_terminate_if(cond)`,
    - two separate `nir_tex_instr` samples (`u_tex0`, `u_tex1`) with distinct coords,
    - multiply sampled channels and store output to keep both tex ops live.
  - Lowering options:
    - `gfx_level = GFX8`
    - `lower_array_layer_round_even = true`
    - `fix_derivs_in_divergent_cf = true`
    - `max_wqm_vgprs = 64`
  - Assertions:
    - `progress == true`
    - exactly 2 `nir_intrinsic_strict_wqm_coord_amd`
    - exactly 1 `nir_intrinsic_terminate_if`
    - exactly 2 tex instructions
- **Dependencies**:
  - GoogleTest, Mesa NIR core/builder APIs, AMD lowering interface (`ac_nir_lower_tex_coords`), shader validation (`nir_validate_shader`).
- **Integration role**:
  - Guards a specific correctness contract: divergent kill/terminate flow should trigger strict WQM coord handling per texture coordinate use, without altering texture op count or removing terminate semantics.
  - Acts as a focused behavioral test complementing broader pass coverage elsewhere.
- **Risks / fragility**:
  - Count-based assertions are robust but not full semantic proof (doesn’t verify placement/dominance/dataflow of inserted intrinsics).
  - Hardcoded expected counts may need updates if pass intentionally changes strategy (e.g., coord dedup/merge).
- **Study notes**:
  - Useful minimal repro scaffold for WQM/divergence issues in AMD fragment lowering.
  - If debugging regressions, next step is asserting relative instruction ordering or source linkage between inserted `strict_wqm_coord_amd` and tex coord operands.

