# Research: sources/graphics/mesa/src/amd/compiler/tests/test_to_hw_instr.cpp

Source group: `group-020729-c34e529322c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/tests/test_sdwa.cpp`

- **Purpose**
  - Exhaustive unit coverage for ACO SDWA behavior: legality/validation (`validate.sdwa.*`) and optimizer rewrites (`optimize.sdwa.*`, `optimizer.sdwa.*`) around sub-dword extract/insert folding.

- **Important symbols/configuration**
  - Test harness macros: `BEGIN_TEST`, `END_TEST`, `setup_cs`, `finish_validator_test`, `finish_opt_test`, `writeout`.
  - Builder APIs: `bld.vop*_sdwa`, `bld.vop2_e64`, `bld.pseudo(p_extract/p_insert/p_extract_vector)`, `fneg`, `fabs`, helpers like `ext_ubyte/ext_sbyte/ext_ushort/ext_sshort`.
  - SDWA fields validated/optimized: `sel[]`, `neg[]`, `abs[]`, `clamp`, `omod`, VCC constraints.
  - Architecture gating is core: loops over `GFX7..GFX11`, with many expected-output guards (`~gfx...`).

- **Dependencies**
  - `helpers.h` test DSL/harness + ACO IR builder/types (`aco_opcode`, `Temp`, `Operand`, `SDWA_instruction`, `VALU_instruction`).

- **Integration role**
  - Locks down correctness of SDWA validation rules and peephole-style lowering/folding from pseudo ops into hardware-friendly forms.
  - Serves as regression net between IR construction, validator, and optimization/lowering passes.

- **Risks**
  - Very architecture-fragile: backend instruction selection changes can break many golden expectations.
  - Dense expected-string matching can create high maintenance churn for benign codegen shifts.
  - Literal/SGPR position constraints are subtle; easy source of silent regressions without these tests.

- **Study notes**
  - Read in clusters: `validate.*` first (rules), then `optimize.sdwa.extract/insert*`, then special-case tests (`special_case_valu`, `lanemask_extract`).
  - Focus on why some folds are blocked on specific GFX generations (especially GFX8 vs GFX9+ and GFX11 behavior changes).

---

## `sources/graphics/mesa/src/amd/compiler/tests/test_tests.cpp`

- **Purpose**
  - Harness self-tests: verifies the test framework’s expected-output matching, variant selection, TODO/fail semantics, and inline templating hooks.

- **Important symbols/configuration**
  - `BEGIN_TEST_TODO`, `BEGIN_TEST_FAIL`, regular `BEGIN_TEST`.
  - `set_variant()` used with class ranges (`GFX6..GFX7`) and string variants (`"gfx8"`, `"gfx9"`).
  - Annotation syntax exercised: unconditional `//!`, variant-conditional `~gfx...!`, and script macro substitution (`//; funcs[...]` + `@test(...)`).

- **Dependencies**
  - `helpers.h` and stdio (`fprintf(output, ...)`) only; this file is intentionally lightweight.

- **Integration role**
  - Sanity-checks the DSL used by all other backend tests; if this fails, broader test reliability is suspect.

- **Risks**
  - Minimal functional coverage by design; only validates harness mechanics, not compiler semantics.
  - Easy to overlook when changing parser behavior for annotations/templates.

- **Study notes**
  - Treat this as documentation-by-example for annotation grammar and variant behavior.

---

## `sources/graphics/mesa/src/amd/compiler/tests/test_to_hw_instr.cpp`

- **Purpose**
  - Validates lowering from ACO pseudo instructions to concrete HW instructions in the `to_hw_instr` stage, especially parallel copy resolution and sub-dword operations.

- **Important symbols/configuration**
  - Core pseudo ops: `p_parallelcopy`, `p_extract`, `p_insert`, `p_extract_vector`, `p_split_vector`, `p_unit_test`.
  - Register modeling: `PhysReg`, `RegClass` (`v1`, `v2b`, `v1b`, linear classes like `lv1`), byte/halfword lane offsets via `reg_b`.
  - GFX-conditional expected forms: XOR-swap vs `v_swap_b32`, SDWA `dst_sel/src_sel`, `v_perm_b32`, `v_mov_b16`, `v_pack_b32_f16`.
  - Scratch/linear VGPR behavior: `instr->pseudo().needs_scratch_reg`, `scratch_sgpr`, exec/scc save-restore patterns.
  - Includes a post-pass structural check ensuring `v_mov_b16` is emitted in VOP3 format.

- **Dependencies**
  - `helpers.h` plus ACO IR/program internals (`program->blocks[...]`, instruction formats/opcodes).

- **Integration role**
  - Regression anchor for final codegen shaping/legalization before emission; ensures architecture-specific lowering choices remain valid across GFX8–GFX12 paths.

- **Risks**
  - Extremely sensitive to instruction-selection heuristics and legalization changes; expected text can break from intentional micro-optimizations.
  - Complex swap/cycle tests (self-intersections, subdword overlaps) are correctness-critical and hard to reason about without lane-level tracing.
  - Multi-generation matrix increases chance of incomplete updates when adding new ISA behavior.

- **Study notes**
  - Best read by test family: `swap_subdword`, `subdword_constant`, `extract/insert`, `linear_vgpr_*`, `pack*`.
  - For each family, compare how the same pseudo op maps differently on GFX9/10/11/12 to understand backend decision boundaries.

