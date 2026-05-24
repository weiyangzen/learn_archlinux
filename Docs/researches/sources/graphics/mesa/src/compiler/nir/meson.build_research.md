# Research: sources/graphics/mesa/src/compiler/nir/meson.build

Source group: `group-020855-547a3057229d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/nir/.clang-format`

**Purpose**
- Local formatting override for the NIR subtree, inheriting parent style but relaxing a few rules.

**Important configuration**
- `BasedOnStyle: InheritParentConfig`: keeps global Mesa style as base.
- `ColumnLimit: 0`: disables line-length wrapping in this subtree.
- `Cpp11BracedListStyle: false`: adjusts braced-list formatting behavior.
- `SpaceBeforeParens: ControlStatementsExceptControlMacros`: specific spacing policy around control statements.

**Dependencies**
- Implicitly depends on parent `.clang-format` resolution and clang-format tool behavior/version.

**Integration role**
- Keeps generated-heavy and switch-heavy NIR code readable without aggressive wrapping; supports deliberate style blocks (`clang-format off/on`) in source.

**Risks**
- `ColumnLimit: 0` can allow very long lines, reducing readability in reviews.
- Style drift possible if parent config changes significantly.

**Study notes**
- If formatting anomalies appear, inspect parent config and clang-format version first; this file is mostly a targeted override layer.

---

## `sources/graphics/mesa/src/compiler/nir/README`

**Purpose**
- High-level architecture doc for NIR: a flat, typeless, instruction-based IR with optional SSA, designed below GLSL/Mesa IR.

**Important concepts/symbols**
- IR model: variables, lightweight registers, SSA values, function/overload structure, intrinsics, texture instruction class, CFG + CF tree dual representation.
- Design intent: optimization-friendly use-def structure, progressive lowering (variables/functions/intrinsics), and backend-oriented texture/intrinsic handling.

**Dependencies**
- Conceptual dependency on Mesa shader pipeline stages and earlier IRs (GLSL IR, Mesa IR), plus backend lowering passes.

**Integration role**
- Serves as mental model for understanding NIR passes listed in build files and implemented in `nir.c`/other pass files.

**Risks**
- Doc appears foundational but potentially historical; specific implementation details may evolve faster than this README.
- Readers may over-assume strict SSA everywhere; README explicitly says SSA is supported but not always required.

**Study notes**
- Pair this README with concrete APIs in `nir.c` and specific pass files (`nir_lower_*`, `nir_opt_*`) to map theory to current implementation.

---

## `sources/graphics/mesa/src/compiler/nir/meson.build`

**Purpose**
- Build orchestration for NIR library, generated sources/headers, and NIR tests.

**Important symbols/configuration**
- Generated artifacts via Python `custom_target`s:
  - opcode/intrinsic metadata and codegen (`nir_opcodes*`, `nir_intrinsics*`, `nir_builder_opcodes.h`, `nir_constant_expressions.c`, `nir_opt_algebraic.c`).
- `with_nir_headers_only` gate:
  - builds stub-only NIR in narrowly constrained d3d12-header use case.
- `files_libnir`:
  - large curated source list of core IR, lowering, optimization, analysis, serialization, validation.
- Compiler-specific knobs:
  - GCC workaround for `-Wmisleading-indentation` on huge generated algebraic file.
  - MSVC compatibility (`cpp_std`, `/bigobj`) and split algebraic pattern tests into 8 static libs.
- Dependencies exported:
  - `idep_nir_headers` (headers-only) vs `idep_nir` (headers + static `libnir`).

**Dependencies**
- Python runtime (`prog_python`) for codegen.
- Mesa internal deps (`idep_compiler`, `idep_mesautil`, `dep_valgrind`), and test deps (`gtest`, threads).

**Integration role**
- Central linker between declarative IR metadata (Python specs) and compiled NIR runtime/passes.
- Defines whether downstream components consume NIR as header-only or full static library.

**Risks**
- Generated-source pipeline is fragile to Python script/schema changes.
- Headers-only mode can hide runtime issues if mistakenly assumed equivalent to full NIR availability.
- Massive source list is maintenance-heavy; easy to omit new pass files accidentally.

**Study notes**
- Start from `custom_target` generators to understand opcode/intrinsic tables used throughout `nir.c`.
- Track option matrix (`with_tests`, d3d12 toggles) when reproducing CI/build-only bugs.

---

## `sources/graphics/mesa/src/compiler/nir/nir.c`

**Purpose**
- Core NIR runtime/utility implementation: object creation, IR mutation, def-use maintenance, CFG/CF traversal helpers, indexing/metadata updates, typing/util mappings, and assorted shader/intrinsic/texture helpers.

**Important symbols and subsystems**
- Debug control:
  - `nir_debug`, `nir_debug_control[]`, `nir_process_debug_variable()` parse `NIR_DEBUG` and shader-stage print toggles.
- IR object creation:
  - `nir_shader_create`, variable creators, function/function_impl/block/if/loop/instruction constructors (`nir_*_create` family).
- Def-use and mutation correctness:
  - `nir_instr_insert/remove/move/free`, `nir_instr_init_src/move_src/clear_src`, `nir_def_init/rewrite_uses*`.
  - DCE utility: `nir_instr_free_and_dce`.
- CFG/CF traversal and indexing:
  - `nir_block_cf_tree_next/prev`, `nir_index_blocks`, `nir_index_ssa_defs`, `nir_index_instrs`.
- Uniformity/speculation/reorder checks:
  - `nir_src_is_always_uniform`, `nir_intrinsic_can_reorder`, `nir_instr_can_speculate`.
- Intrinsic/system-value mapping:
  - Large bidirectional maps: `nir_intrinsic_from_system_value`, `nir_system_value_from_intrinsic`.
- Texture/image helpers:
  - `nir_tex_instr_*` (src typing/sizing/result sizing/query classification).
  - `nir_rewrite_image_intrinsic`, `nir_image_intrinsic_coord_components`.
- Slot/varying/sysval policy:
  - `nir_slot_is_sysval_output`, `nir_slot_is_varying`, output-demotion helpers.
- Binding/resource chasing:
  - `nir_chase_binding`, `nir_get_binding_variable`.

**Dependencies**
- Mesa util stack (`util/*` headers, ralloc/gc alloc, bit helpers, sort, math/half-float, debug option infra).
- NIR metadata tables generated elsewhere (`nir_op_infos`, `nir_intrinsic_infos`) from Meson custom targets.
- NIR CF/private helpers and worklist support.

**Integration role**
- Acts as foundational “glue” layer used by almost all lowering/optimization passes and by backends manipulating NIR IR.
- Encodes invariants every pass depends on: valid use-lists, metadata invalidation rules, block/instr ordering semantics.

**Risks**
- High invariant density: incorrect use-list or metadata handling can cause subtle pass miscompilations.
- Very large switch maps (system values, texture ops, type mappings) are drift-prone when new enums are added.
- Some behavior is conservative-by-design (uniformity/speculation checks); changing it risks unsafe motion/reordering.
- Manual memory/context handling (ralloc/gc) requires discipline when moving/freeing dynamic instruction parts.

**Study notes**
- For pass authoring, master these first: `nir_instr_insert/remove`, `nir_def_rewrite_uses*`, metadata/indexing helpers.
- Validate changes against assumptions in `nir_intrinsic_infos`/`nir_op_infos` (generated artifacts).
- Use debug flags (`NIR_DEBUG=print`, `extended_validation`, `progress_validation`) to catch IR invariant breakage early.

