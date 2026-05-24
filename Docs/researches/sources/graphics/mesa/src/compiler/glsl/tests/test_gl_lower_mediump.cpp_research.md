# Research: sources/graphics/mesa/src/compiler/glsl/tests/test_gl_lower_mediump.cpp

Source group: `group-020851-4cd5af13208f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/glsl/tests/builtin_variable_test.cpp`
- **Purpose:** Verifies GLSL built-in variable initialization metadata per shader stage (vertex/fragment/geometry), including naming, storage mode, and location semantics.
- **Important symbols/config:**
  - `common_builtin` fixture sets up `gl_context`, `gl_shader`, parse state, and built-in variable IR via `_mesa_glsl_initialize_variables`.
  - Shared checks: `names_start_with_gl()`, `uniforms_and_system_values_dont_have_explicit_location()`, `constants_are_constant()`, `no_invalid_variable_modes()`.
  - Stage fixtures: `vertex_builtin`, `fragment_builtin`, `geometry_builtin` with stage-specific assertions on `ir_var_shader_in/out` locations.
- **Dependencies:** GoogleTest, Mesa GLSL parser/types (`glsl_parser_extras.h`, `ir.h`, `main/mtypes.h`, `standalone_scaffolding.h`), varying/location enums/macros.
- **Integration role:** Guards compiler front-end assumptions used by later IR/NIR/linking passes: built-ins must be in expected modes/slots and correctly qualified.
- **Risks:**
  - Hard-coded slot expectations can break when built-in slot policy evolves.
  - Geometry interface-instance handling (`gl_in`) is special-case and easy to regress.
- **Study notes:** Good entry point for understanding Mesa’s built-in variable contracts and stage-specific varying constraints.

### `sources/graphics/mesa/src/compiler/glsl/tests/general_ir_test.cpp`
- **Purpose:** Tests `ir_variable` construction behavior for interface block instances and arrays of interface blocks.
- **Important symbols/config:**
  - Fixture `ir_variable_constructor` manages `glsl_type_singleton_*`.
  - Uses `glsl_interface_type(...)`, `glsl_array_type(...)`, and `ir_variable(..., ir_var_uniform)`.
  - Checks `get_interface_type()` returns underlying interface for both direct and arrayed interface types.
- **Dependencies:** GoogleTest, Mesa IR/type system (`ir.h`, `util/compiler.h`, `main/macros.h`), `ralloc`/`linear_context`.
- **Integration role:** Protects IR invariants relied on by uniform/interface handling and reflection/linking logic.
- **Risks:** Narrow scope; does not cover qualifiers/layout interactions for interfaces.
- **Study notes:** Useful minimal example of constructing interface-related GLSL types and IR variables in tests.

### `sources/graphics/mesa/src/compiler/glsl/tests/list_iterators.cpp`
- **Purpose:** Validates intrusive list iteration macros in `ir_list.h` for inherited-node and embedded-node patterns.
- **Important symbols/config:**
  - Node styles: `test_node_inherite : ir_exec_node` and `test_node_embed` with embedded `ir_exec_node node`.
  - Parameterized sizes: `0, 1, 10`.
  - Iterator families tested: forward/reverse, safe removal variants, typed embed variants, and `*_use_after`.
  - Structural check: `ir_exec_list_validate`.
- **Dependencies:** GoogleTest, Mesa list utilities (`ir_list.h`), `ralloc`.
- **Integration role:** Ensures core list traversal/removal macros are reliable; many IR/NIR passes depend on these patterns.
- **Risks:**
  - Reverse tests use `size_t i = GetParam() - 1`; for `0` this underflows, but loop body won’t execute. Safe in practice, but subtle.
  - Only basic behavior tested; no concurrent mutation complexity beyond simple removal.
- **Study notes:** Strong reference for correct macro usage with both inheritance and composition layouts.

### `sources/graphics/mesa/src/compiler/glsl/tests/lower_precision_test.py`
- **Purpose:** Legacy Python regression suite for `--lower-precision`, matching dumped GLSL IR text against regexes.
- **Important symbols/config:**
  - `Test = namedtuple("Test", "name source match_re")`.
  - Large `TESTS` table spanning arithmetic, arrays, structs, function args/returns, builtins, texture/image ops, bit ops, loops, constructors.
  - Runs standalone compiler with `--version 300 --lower-precision --dump-lir`.
- **Dependencies:** Python stdlib (`subprocess`, `tempfile`, `re`), external standalone GLSL compiler binary.
- **Integration role:** End-to-end textual oracle for mediump lowering behavior in GLSL IR; complements C++ unit tests.
- **Risks:**
  - Marked deprecated; new tests should go to `test_gl_lower_mediump.cpp`.
  - Regex-on-IR is brittle to harmless IR-printing/format changes.
  - Some cases explicitly document known TODO/incorrect behavior; can normalize failures if not interpreted carefully.
- **Study notes:** Valuable behavior catalog of mediump expectations and known gaps despite deprecation.

### `sources/graphics/mesa/src/compiler/glsl/tests/meson.build`
- **Purpose:** Build/test wiring for GLSL compiler test targets and Python-based test runners.
- **Important symbols/config:**
  - `general_ir_test` executable includes `builtin_variable_test.cpp`, `general_ir_test.cpp`, and conditionally `test_gl_lower_mediump.cpp` when `with_gles2`.
  - Additional targets: `sampler_types_test`, `list_iterators`.
  - Python tests: `warnings_test.py` (when `meson.can_run_host_binaries()`), `lower_precision_test.py` (when `with_tools.contains('glsl') && with_gles2`).
  - Uses gtest protocol and compiler/glsl suites.
- **Dependencies:** Meson build options (`with_gles2`, `with_tools`), Mesa internal libs (`libglsl*`) and deps (`idep_gtest`, `idep_nir`, etc.).
- **Integration role:** Defines which validation layers run in CI/build matrix and under what feature/toolchain gates.
- **Risks:**
  - Feature gating can silently skip precision tests in some configurations.
  - Python wrapper tests depend on host-run capability and wrapper correctness.
- **Study notes:** Key file for understanding why certain tests may be absent in a given build.

### `sources/graphics/mesa/src/compiler/glsl/tests/sampler_types_test.cpp`
- **Purpose:** Verifies built-in sampler type descriptors (dimension, sampled type, array/shadow flags, coordinate arity).
- **Important symbols/config:**
  - Macro-driven test generator `T(...)` over `glsl_type_builtin_*`.
  - Checks: `base_type == GLSL_TYPE_SAMPLER`, `sampler_dimensionality`, `sampled_type`, `sampler_array`, `sampler_shadow`, `glsl_get_sampler_coordinate_components(type)`.
- **Dependencies:** GoogleTest, Mesa type metadata (`ir.h`).
- **Integration role:** Prevents regressions in static sampler type tables used by parser/type-checking/builtin resolution.
- **Risks:** Coverage depends on enumerated list; newly added sampler built-ins need explicit additions.
- **Study notes:** Compact map of expected sampler taxonomy across float/int/uint, shadow, array, MS, buffer, rect, external.

### `sources/graphics/mesa/src/compiler/glsl/tests/test_gl_lower_mediump.cpp`
- **Purpose:** Modern C++ unit/integration tests for mediump lowering, validating both GLSL IR evidence and final NIR bit sizes.
- **Important symbols/config:**
  - Fixture `gl_nir_lower_mediump_test` compiles/links a minimal ES 3.1 program and inspects fragment NIR.
  - Enables 16-bit capability via `nir_shader_compiler_options.support_16bit_alu = true` and `ctx->screen->shader_caps[*].fp16/int16 = true`.
  - Introspection helpers: `find_op`, `op_dest_bits`, `op_src_bits`.
  - Optional GLSL IR substring checks via `glsl_ir_contains`; tests gated by `#ifdef HAVE_FMEMOPEN`.
- **Dependencies:** GoogleTest(+SPI for expected failures), Mesa standalone scaffolding, GLSL compile/link path, GL->NIR pipeline headers, NIR APIs, pipe screen caps.
- **Integration role:** High-value guard for precision propagation semantics across parsing, lowering, linking, and NIR generation; successor to legacy Python test intent.
- **Risks:**
  - Some tests intentionally encode known bugs with `EXPECT_NONFATAL_FAILURE`; these can mask real shifts if not revisited.
  - `fmemopen` dependency means partial coverage on unsupported platforms.
  - Relies on specific op presence/order (first matching op), which can be optimization-sensitive.
- **Study notes:** Best source for current expected mediump behavior and known unresolved precision issues.

### `sources/graphics/mesa/src/compiler/glsl/tests/warnings_test.py`
- **Purpose:** Runs warning-output golden tests by compiling `.vert` files and byte-comparing stdout to `.expected`.
- **Important symbols/config:**
  - CLI args: `--glsl-compiler`, `--test-directory`.
  - `get_test_runner()` respects `MESON_EXE_WRAPPER` for cross/exe-wrapper environments.
  - Invokes compiler with `--just-log --version 150 --link <file>`.
  - Exit semantics include `77` for skip-like conditions (general error/missing linker or non-executable host binary).
- **Dependencies:** Python stdlib, optional Meson `split_args`, standalone GLSL compiler.
- **Integration role:** Regression net for diagnostics text and warning behavior, tied to Meson wrapper test entry.
- **Risks:**
  - Exact-output matching is brittle to benign formatting/message changes.
  - Uses only `.vert` discovery; shader-stage coverage is intentionally limited.
- **Study notes:** Important for toolchain-facing stability (warning text contracts), not just semantic compile correctness.

