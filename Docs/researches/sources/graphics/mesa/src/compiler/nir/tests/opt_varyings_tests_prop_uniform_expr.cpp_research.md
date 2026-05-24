# Research: sources/graphics/mesa/src/compiler/nir/tests/opt_varyings_tests_prop_uniform_expr.cpp

Source group: `group-020880-6fff78e282a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/nir/tests/opt_varyings_tests_prop_uniform.cpp`

- **Purpose**: Parameterized-by-macro GTest coverage for `nir_opt_varyings` when producer outputs are plain uniforms. Verifies when varyings are eliminated and replaced by uniform loads in the consumer, and when they must be kept.
- **Important symbols/configuration**:
  - `SHADER_UNIFORM_OUTPUT`: builds producer/consumer shaders, writes a varying from `load_uniform`, and normalizes slot expectations after varying compaction rules.
  - `TEST_UNIFORM_PROP`: expects propagation (`nir_progress_producer | nir_progress_consumer`), producer store removal (unless sysval output), consumer input removal, and `shader_contains_uniform(...)`.
  - `TEST_UNIFORM_PROP_XFB`: same but with transform feedback (`nir_io_xfb`) set; expects producer output metadata retained with `no_varying`.
  - `TEST_UNIFORM_KEPT[_DIFF]`: negative cases (different values/indices etc.) where optimization must not run (`opt_varyings()==0`).
  - Slot remap logic for fragment consumers (`BFC* -> COL*`, `COL1 -> COL0`, some slots compacted to `VAR0`) and non-fragment compaction to `POS`.
- **Dependencies**:
  - `nir_opt_varyings_test.h` test harness helpers (`create_shaders`, `store_output`, `load_input`, `load_uniform`, `shader_contains_*`, `opt_varyings`).
  - NIR/Mesa enums/macros: `MESA_SHADER_*`, `VARYING_SLOT_*`, `BITFIELD*`, `nir_intrinsic_*`.
- **Integration role**: Regression net for cross-stage IO optimization semantics across VS/TCS/TES/GS/MESH to FS and tessellation links, including 16-bit paths and patch varyings.
- **Risks**:
  - Heavy macro metaprogramming hides per-test intent and can obscure failures.
  - Expectations are tightly coupled to current slot compaction behavior; upstream compaction changes can cause broad test churn.
- **Study notes**:
  - Read macro bodies before individual test lists; the long tail of `TEST_*` lines is a coverage matrix, not unique logic.
  - Compare with `_expr` variant to isolate “uniform value” vs “uniform expression” behavior.

## `sources/graphics/mesa/src/compiler/nir/tests/opt_varyings_tests_prop_uniform_expr.cpp`

- **Purpose**: Same matrix as above, but sources are uniform-derived expressions (`build_uniform_expr`) instead of direct uniform loads.
- **Important symbols/configuration**:
  - `SHADER_UNI_EXPR_OUTPUT`: analogous setup using `build_uniform_expr`.
  - `TEST_UNI_EXPR_PROP` / `_XFB` / `_KEPT[_DIFF]`: same success/failure structure as uniform tests, but asserting `shader_contains_uniform_expr(...)`.
  - Kept-case assertion checks expression presence with non-propagated expectations (`shader_contains_uniform_expr(..., false)`).
- **Dependencies**:
  - Same harness and NIR infrastructure as uniform test file.
  - Expression-specific helper predicates from harness.
- **Integration role**: Guards that `nir_opt_varyings` can safely propagate compile-time uniform expressions through varyings, not only raw uniform loads.
- **Risks**:
  - Near-duplication with uniform file can drift if one side is updated without the other.
  - Same remap/compaction coupling risk as uniform tests.
- **Study notes**:
  - Best diff target is `opt_varyings_tests_prop_uniform.cpp`; semantic delta is mainly in source construction and postcondition helper.

## `sources/graphics/mesa/src/compiler/nir/tests/range_analysis_tests.cpp`

- **Purpose**: Unit tests for NIR range/bit-usage analysis routines, chiefly `nir_def_bits_used` and one `nir_unsigned_upper_bound` loop/phi case.
- **Important symbols/configuration**:
  - Fixtures: `ssa_def_bits_used_test`, `unsigned_upper_bound_test`.
  - Helpers: `build_alu_instr`, `is_used_once`.
  - Bit-usage coverage includes `iand/ior` with vectors/swizzles, `extract_{i,u}{8,16}`, `ubfe/ibfe`, shifts, casts (`u2u/i2i`), `bcsel`, `mov`.
  - Range test `loop_phi_bcsel`: ensures upper-bound analysis looks through `bcsel` involving loop phi.
- **Dependencies**:
  - `nir_test.h`, `nir_range_analysis.h`, builder APIs, hash table utilities (`_mesa_pointer_hash_table_create`).
- **Integration role**: Protects analysis correctness that downstream optimization passes rely on (constant folding, masking simplification, dead code elimination quality).
- **Risks**:
  - Many tests assume single-use SSA (`is_used_once`) to isolate behavior; refactors adding uses may invalidate test intent.
  - One loop/phi test is narrow; broader control-flow corner cases may remain uncovered.
- **Study notes**:
  - The expected masks (`BITFIELD_RANGE/BITFIELD_BIT`) encode the real contract; those constants are the quickest way to audit regressions.

## `sources/graphics/mesa/src/compiler/nir/tests/serialize_tests.cpp`

- **Purpose**: Validates NIR serialization/deserialization preserves ALU swizzle/component semantics across vector widths.
- **Important symbols/configuration**:
  - Fixture `nir_serialize_test` sets up compute shader builder and clone path via `nir_serialize` / `nir_deserialize`.
  - Parameterized suites:
    - `nir_serialize_all_test` for sizes `{1,2,3,4[,8,16]}`.
    - `nir_serialize_all_but_one_test` for `{2,3,4[,8,16]}`.
  - Key helpers: `get_last_alu`, `ASSERT_SWIZZLE_EQ`.
  - Tests cover single-value source swizzles, `nir_vec` swizzles, full swizzle on ops with 2-component sources, and `nir_channel`.
- **Dependencies**:
  - GTest param framework, `nir.h`, `nir_builder.h`, `nir_serialize.h`, GLSL singleton lifetime helpers.
- **Integration role**: Ensures binary shader caching / transport of NIR IR does not corrupt swizzle metadata.
- **Risks**:
  - `serialize()` validates original twice (`"original"` then `"cloned"` but still passes `b->shader`), so clone validation may be weaker than intended in this snippet.
  - `get_last_alu` assumes tested instruction is last; future test edits can accidentally break that assumption.
- **Study notes**:
  - Focus on swizzle arrays and `num_components` mutations; that is the core invariance under test.

## `sources/graphics/mesa/src/compiler/nir/tests/vars_tests.cpp`

- **Purpose**: Broad regression suite for variable/deref optimization passes: copy-prop of vars, redundant-load elimination, dead-write removal, store combining, array/struct var splitting, dead variable removal.
- **Important symbols/configuration**:
  - Base fixture `nir_vars_test` with creation/counting/introspection helpers (`count_intrinsics`, `count_derefs`, `get_intrinsic`, `get_deref`).
  - Sub-fixtures group pass families:
    - `nir_redundant_load_vars_test`
    - `nir_copy_prop_vars_test`
    - `nir_dead_write_vars_test`
    - `nir_combine_stores_test`
    - `nir_split_vars_test`
    - `nir_remove_dead_variables_test`
  - Volatile helpers: `nir_load_var_volatile`, `nir_store_var_volatile`.
  - Strong emphasis on memory semantics: volatile access, scoped barriers (`ACQUIRE/RELEASE/ACQ_REL`), aliasing/restrict SSBO behavior.
  - Includes explicit `DISABLED_` dead-write tests documenting known multi-block limitations.
- **Dependencies**:
  - `nir_test.h`, `nir_deref.h`, NIR builder/intrinsic APIs, GLSL type constructors (`glsl_array_type`, `glsl_struct_type`, interface types).
- **Integration role**: Core safety net for transformation legality around memory aliasing, control flow, deref precision, and store/load rewrite correctness.
- **Risks**:
  - File is large and pass-interleaved; future failures can be hard to localize quickly.
  - Some comments note intentionally conservative behavior (“scorched-earth” around volatile), so optimization opportunities are knowingly sacrificed.
  - Disabled tests mark capability gaps (cross-block dead-write reasoning).
- **Study notes**:
  - Read by pass family, not top-to-bottom.
  - Barrier tests encode exact policy boundaries; use them as authoritative behavior when changing memory-model handling.


