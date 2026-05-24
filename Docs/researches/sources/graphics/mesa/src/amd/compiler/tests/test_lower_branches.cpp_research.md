# Research: sources/graphics/mesa/src/amd/compiler/tests/test_lower_branches.cpp

Source group: `group-020727-fb116c75c949`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/compiler/tests/test_insert_nops.cpp`

- **Purpose**: Exhaustive unit coverage for the `insert_nops` hazard-mitigation pass in ACO, verifying when the compiler inserts `s_nop`, `v_nop`, or `s_waitcnt_depctr`-style waits across many AMD GPU generations.
- **Important symbols/configuration**:
  - Helper builders: `create_mubuf()`, `create_mubuf_store()`, `create_mimg()`, `create_bvh()`.
  - Test entrypoints: many `BEGIN_TEST(insert_nops.*)` blocks, each targeting one hazard family.
  - Architecture gates: `setup_cs(..., GFX6..GFX12)` and mixed per-GFX expected output (`~gfx11!`, `~gfx12!`).
  - Export-priority controls: `StageInfoFlags`, `StageInfo`, `program->stage`, prolog/epilog/separate flags.
- **Dependencies**:
  - `helpers.h` test harness/macros (`BEGIN_TEST`, `finish_insert_nops_test`, block creation/reset).
  - `common/amdgfxregs.h` and ACO IR builder/types/opcodes.
- **Integration role**:
  - Locks down codegen correctness for hazard handling around VMEM/LDS/VALU/WMMA/export/setpc interactions.
  - Serves as regression suite for architecture-specific scheduling/wait logic changes.
- **Risks**:
  - Very brittle to intentional backend changes (exact instruction order/wait encoding).
  - Heavy cross-GFX branching means easy accidental coverage gaps when adding new opcodes/hazard rules.
- **Study notes**:
  - Read by hazard family (`nsa_to_vmem_bug`, `valu_partial_forwarding`, `valu_read_sgpr`, `setpc_*`) rather than top-to-bottom.
  - Track expected comments as behavioral spec for pass output, not just test annotations.

## FILE: `sources/graphics/mesa/src/amd/compiler/tests/test_insert_waitcnt.cpp`

- **Purpose**: Validates automatic wait insertion (`insert_waitcnt`) for memory/data hazards and memory-ordering semantics, including new split counters on newer hardware.
- **Important symbols/configuration**:
  - Tests cover DS/GDS, VMEM/MIMG/BVH, FLAT, SMEM, barriers, divergent CFG joins.
  - Key helpers: local `barrier()`, `load_global()`, `store_global()`, `load_shared()`, `store_shared()`.
  - Variant matrix: `barrier_test_variants` (`workgroup_size`, `wgp_mode`) to verify scope-sensitive behavior.
- **Dependencies**:
  - `helpers.h`, ACO builder ops (`mubuf`, `mimg`, `ds`, `smem`, `flat`, `p_barrier`).
  - Memory metadata: `memory_sync_info`, storage/semantic/scope enums.
- **Integration role**:
  - Encodes the compiler contract for choosing correct wait primitive/counter (`vmcnt`/`lgkmcnt` vs `s_wait_*cnt` on GFX12).
  - Verifies correctness across control-flow merges and divergent branches.
- **Risks**:
  - Semantics-heavy tests can fail from small metadata changes (storage flags, scope, atomic/release/acquire).
  - Cross-generation expectation split is complex and prone to stale assertions.
- **Study notes**:
  - Group reading by topic: `waw.*`, `flat.*`, `barrier.release/acquire`.
  - Pay attention to comments that note intentional non-optimizations (useful for future cleanup work).

## FILE: `sources/graphics/mesa/src/amd/compiler/tests/test_isel.cpp`

- **Purpose**: End-to-end instruction-selection tests from GLSL/NIR to ACO IR/assembly, with emphasis on control-flow lowering corner cases and architecture-specific codegen behavior.
- **Important symbols/configuration**:
  - Frontends used: `qoShaderModuleCreateInfoGLSL(...)` and direct NIR builder (`nir_push_if`, `nir_push_loop`, `nir_jump_*`).
  - Output checks via printed IR/assembly and inline expected snippets.
  - Notable domains: interpolation, sparse texture clause generation, discard early-exit export target (`mrtz` vs `mrt0`), deep CF transforms, empty-exec handling.
- **Dependencies**:
  - `nir_builder.h`, `helpers.h`, `test_isel-spirv.h`, LLVM version macro checks.
  - `PipelineBuilder`, `setup_nir_cs`, `finish_isel_test`.
- **Integration role**:
  - Regression shield for isel + CF sanitization/lowering interactions.
  - Confirms legal and stable backend behavior under tricky unreachable/break/continue/phi patterns.
- **Risks**:
  - Block numbering/kind expectations are sensitive to pass pipeline edits.
  - Mixed GLSL/NIR style increases maintenance load but broadens coverage.
- **Study notes**:
  - For CF tests, compare source pseudo-program comments to expected BB graph to understand transformed structure.
  - `empty_exec.*` tests are key for correctness around `discard` and potentially empty `exec`.

## FILE: `sources/graphics/mesa/src/amd/compiler/tests/test_lower_branches.cpp`

- **Purpose**: Focused tests for `lower_branches` block-removal behavior in CFG simplification, especially partial-removal edge cases.
- **Important symbols/configuration**:
  - Manual CFG setup with explicit `logical_preds`/`linear_preds`, block kinds (`branch`, `invert`, `merge`, `top_level`).
  - Two scenarios:
    - Skip removal when a block has one linear successor but multiple logical successors.
    - Ensure predecessor vectors are updated correctly when only some predecessor rewrites succeed.
- **Dependencies**:
  - `helpers.h`, ACO `Block`/branch pseudo ops, `finish_lower_branches_test()`.
- **Integration role**:
  - Protects branch-lowering correctness and CFG consistency invariants.
- **Risks**:
  - Hand-crafted CFG is easy to mis-specify; subtle pred/succ mismatch bugs can hide if assertions are weak.
- **Study notes**:
  - Treat this file as algorithmic “edge-case spec” for `try_remove_simple_block()` behavior.

## FILE: `sources/graphics/mesa/src/amd/compiler/tests/test_lower_subdword.cpp`

- **Purpose**: Tests lowering of pseudo sub-dword vector ops (`p_extract_vector`, `p_split_vector`, `p_create_vector`) into legal GFX6-era instructions.
- **Important symbols/configuration**:
  - Scenarios: extraction, splitting, vector creation, and constant/undef composition.
  - Core lowered ops: `v_lshrrev_b32`, `v_lshlrev_b32`, `v_alignbyte_b32`, `p_split_vector`, `p_parallelcopy`.
  - Register-class-driven cases (`v1b`, `v2b`, `v3b`, `v4`, scalar-to-vector handling).
- **Dependencies**:
  - `helpers.h`, ACO builder pseudo ops, register classes/types.
- **Integration role**:
  - Verifies canonical lowering patterns for byte/halfword packing/unpacking before later backend stages.
- **Risks**:
  - Sensitive to register-class and lane-offset assumptions; small legalization strategy changes can invalidate many exact-match expectations.
- **Study notes**:
  - Good reference for expected lowering recipes when debugging sub-dword regressions in older-GFX paths.

