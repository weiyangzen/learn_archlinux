# Research: sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_split_address_loads_test.cpp

Source group: `group-021116-d1bf087973e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/meson.build`
- **Purpose:** Defines the r600 SFN test build graph and registers GTest executables under suite `r600`.
- **Important symbols/config:** `r600_test_lib` (static helper lib from `sfn_test_shaders.cpp`), `r600_test_dep` (aggregate dependency with link set), `with_tests` gate, per-test loop over names (`valuefactory`, `instr`, `optimizer`, etc.).
- **Dependencies:** GTest (`idep_gtest`), threading, NIR libs/headers, mesautil, plus core driver libs (`libr600`, `libmesa`, `libgallium*`, `libradeonwinsys`).
- **Integration role:** Central wiring that lets each test TU link against real r600/SFN implementation and shared shader fixtures.
- **Risks:** Link fragility if driver library composition changes; duplicate `idep_mesautil` appears in both `r600_test_dep` and executable deps (usually harmless but can mask dep hygiene issues).
- **Study notes:** Start here to understand which test files are active and how common fixtures are injected.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_instr_test.cpp`
- **Purpose:** Unit-tests instruction object semantics (construction, flags, equality/inequality, split behavior, and validation errors).
- **Important symbols/config:** `InstrTest` fixture with `init_pool()/release_pool()`, classes tested: `AluInstr`, `TexInstr`, `ExportInstr`, `FetchInstr`, `AluGroup`, `ValueFactory`.
- **Dependencies:** Instruction headers (`sfn_instr_*`), gtest, memory pool lifecycle.
- **Integration role:** Guards low-level IR correctness relied on by parser, optimizer, scheduler, and RA.
- **Risks:** Heavy reliance on `operator==`; if equality semantics evolve, many tests can fail simultaneously with broad blast radius. Some commented-out texture comparisons indicate known unfinished coverage.
- **Study notes:** Key behavioral contracts include source-mod encoding, grouped DOT4 split into multiple ALU ops, and exception paths under `__cpp_exceptions`.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_instrfromstring_test.cpp`
- **Purpose:** Verifies text-to-IR parsing (`InstrFactory::from_string`) across ALU/TEX/EXPORT/FETCH/LDS/MEM/scratch forms.
- **Important symbols/config:** `TestInstrFromString` fixture, `from_string`, `add_dest_from_string`, `add_dest_vec4_from_string`, round-trip checks via ostream in some ALU tests.
- **Dependencies:** `sfn_instrfactory.h`, many `sfn_instr_*` types, memory pool init/free in fixture.
- **Integration role:** Regression net for assembler-like textual format used by fixture shaders and many optimizer/scheduler expected outputs.
- **Risks:** Parser grammar drift can break many seemingly unrelated tests; formatting-sensitive string checks make benign printer changes appear as regressions.
- **Study notes:** Good map of canonical textual syntax: flags (`{WL}` etc.), swizzles, bank-swizzles, CF tags, offsets, sampler offsets, LDS op encodings.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_liverange_test.cpp`
- **Purpose:** Tests live-range computation for scalar/vector registers and arrays on synthetic shader programs.
- **Important symbols/config:** `LiveRangeTests` (extends `TestShader`), `LiveRangeMap`, `LiveRangeEvaluator`, helper `check(shader, expect)`.
- **Dependencies:** `sfn_liverangeevaluator.h`, shader parser fixture from `sfn_test_shaders.h`.
- **Integration role:** Validates RA input quality (liveness intervals), including array element lifetimes and pinning scenarios.
- **Risks:** Compares serialized maps (`ostringstream`) rather than structured diffs; output format changes can cause false negatives.
- **Study notes:** The expected maps are built using `ValueFactory::prepare_live_range_map()`, useful for understanding register indexing assumptions.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_optimizer_test.cpp`
- **Purpose:** Broad functional test suite for SFN optimization/scheduling pipeline and architecture-specific scheduling behavior.
- **Important symbols/config:** Passes `copy_propagation_fwd/backward`, `dead_code_elimination`, `optimize`, `schedule`, `split_address_loads`, `register_allocation`.
- **Dependencies:** optimizer/RA/scheduler/shader/split headers plus large shader fixtures in `sfn_test_shaders.h`.
- **Integration role:** End-to-end correctness envelope from unscheduled textual shader IR through optimized/scheduled/RA-checked forms.
- **Risks:** Very large string golden outputs are brittle to intentional formatting or canonicalization changes; typoed test names (`FullOPtimize`) suggest older incremental edits but not functional risk.
- **Study notes:** Especially valuable for chip-family hazard behavior (R600/R700/EG/CAYMAN), NOP insertion around indirect array hazards, and source-mod peephole folding.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_regression_test.cpp`
- **Purpose:** Contains a focused regression scenario that previously triggered failures in split/schedule flow.
- **Important symbols/config:** Single `CombineRegisterToTexSrc` test builds a complex loop/array shader and runs `split_address_loads` + `schedule` (no explicit expected string).
- **Dependencies:** same core pipeline headers and fixture base class.
- **Integration role:** Smoke test for “does not crash/assert” style regression on complex control flow with arrays and loop-carried values.
- **Risks:** No `check()` assertion means behavior drift can go undetected if output changes but still parses/schedules.
- **Study notes:** Useful as a minimization seed for debugging scheduler robustness under mixed CFG + indirect array writes.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_shaderfromstring_test.cpp`
- **Purpose:** Tests line-by-line instruction parsing into a simple instruction list outside full shader object context.
- **Important symbols/config:** `TestShaderFromString` fixture, local `from_string` that skips blanks/comments and calls `InstrFactory::from_string`.
- **Dependencies:** ALU/EXPORT/TEX instruction headers, `InstrFactory`, memory pool helpers.
- **Integration role:** Validates lightweight parser behavior used in instruction-level tests and helper tooling.
- **Risks:** Only one scenario (`test_simple_fs`); limited coverage for malformed lines and multi-block/control-flow syntax.
- **Study notes:** Demonstrates expected defaults for export done flag and group pinning when parsing literal MOV sequences.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_split_address_loads_test.cpp`
- **Purpose:** Tests transformation that materializes address/index loads (`MOVA_INT`, `IDX0/IDX1`, `SET_CF_IDX0`) before indirect accesses.
- **Important symbols/config:** Calls `split_address_loads` alone and in combo with `optimize`/`schedule`; validates EG vs CAYMAN differences and interaction with TEX/non-ALU blocks.
- **Dependencies:** split pass, optimizer, scheduler, fixture shader parser.
- **Integration role:** Critical correctness for hardware addressing constraints and hazard-safe scheduling around indirect array/const-buffer accesses.
- **Risks:** Architecture-conditional expectations are fragile when backend legality rules change; golden strings include block partitioning details likely to churn.
- **Study notes:** Good reference for where address-splitting must introduce extra ALU groups and when index registers are reused vs duplicated.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_test_shaders.cpp`
- **Purpose:** Core shared fixture implementation plus a large corpus of NIR input strings and expected SFN textual IR snapshots.
- **Important symbols/config:** `TestShader::from_string`, `TestShaderFromNir::check`, `ra_check`, many `const char*` fixtures for FS/VS/GS/TCS/TES and multiple pipeline stages.
- **Dependencies:** shader subclasses (`FragmentShaderEG`, `VertexShader`, `GeometryShader`, `TCSShader`, `TESShader`), memory pool.
- **Integration role:** Canonical test data backbone consumed by optimizer/scheduler/live-range/split/RA tests.
- **Risks:** Massive fixture file is difficult to review and maintain; subtle parser/printer changes can cascade failures across many suites.
- **Study notes:** `from_string` is the key parser entry for full shader text. It consumes header/info lines until `SHADER`, then emits instructions line-wise.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_test_shaders.h`
- **Purpose:** Declares shared shader fixture strings and base test classes.
- **Important symbols/config:** `extern const char*` declarations for all fixture texts; classes `TestShader` and `TestShaderFromNir`.
- **Dependencies:** gtest, `sfn_shader.h`.
- **Integration role:** Single include point that standardizes fixture access across test translation units.
- **Risks:** Manual sync required with `.cpp`; missing declaration/definition mismatches will surface at link time.
- **Study notes:** Quickly reveals fixture catalog and which scenarios are already modeled (optimization, scheduling, TES/TCS, array hazards, etc.).

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_value_test.cpp`
- **Purpose:** Unit-tests virtual value model (`Register`, `UniformValue`, `LiteralConstant`, `InlineConstant`, `LocalArray`) and parsing helpers.
- **Important symbols/config:** `ValueTest` fixture with pool lifecycle; checks pinning rules, virtual-vs-physical selector semantics, indirect/direct array element resolution.
- **Dependencies:** `sfn_virtualvalues.h`, ALU defines/debug headers, gtest.
- **Integration role:** Enforces foundational invariants for all IR instructions and analysis passes.
- **Risks:** Exception-based checks compile only with `__cpp_exceptions`; behavior under no-exception builds is less covered.
- **Study notes:** `from_string` tests are a compact reference for register/value textual tokens (`R...`, `L[...]`, `I[...]`).

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/tests/sfn_valuefactory_test.cpp`
- **Purpose:** Tests `ValueFactory` mapping between NIR defs/srcs and SFN virtual values, including constants/sysvalues.
- **Important symbols/config:** `ValuefactoryTest` fixture builds tiny NIR with `nir_builder`; verifies `dest`, `src`, `allocate_const`, `inline_const`.
- **Dependencies:** `sfn_valuefactory.h`, NIR headers (`nir_builder.h`), ralloc, GLSL type singleton init/decref.
- **Integration role:** Bridge validation between NIR frontend and SFN IR register/value allocation.
- **Risks:** Fixture init pattern calls `init_pool()` in constructor and `release_pool()` in `TearDown`; if fixture lifecycle changes, pool-state coupling can become brittle.
- **Study notes:** The tests clarify selector numbering convention (first SSA mapped to sel `1024`) and pin propagation from dest creation to later src lookup.

