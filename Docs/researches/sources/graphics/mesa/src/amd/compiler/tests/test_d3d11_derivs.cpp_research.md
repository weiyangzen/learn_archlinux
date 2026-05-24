# Research: sources/graphics/mesa/src/amd/compiler/tests/test_d3d11_derivs.cpp

Source group: `group-020726-47daed4a7318`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/tests/README.md`
- **Purpose:** Defines the mini assertion DSL used inside `BEGIN_TEST`/`END_TEST` blocks to validate emitted test output.
- **Key syntax:** `!` exact-line match, `>>` search-forward match, `;` inline Python checks/extensions, optional `~regex` variant gating.
- **Pattern features:** Escapes, whitespace normalization, numeric capture (`#name`), token capture (`$name`), temp capture (`%name`), function expansion (`@func(args)`).
- **Built-in function model:** Pattern-expansion helpers (`s64`, `v2`, etc.), dynamic function injection (`match_func`), regex-on-line (`search_re`).
- **Integration role:** This document is the contract consumed by `check_output.py` and embedded throughout test sources as `//` directives.
- **Risks/study notes:** Behavior is powerful but nontrivial; correctness depends on understanding variable scoping and side effects of Python checks.

## `sources/graphics/mesa/src/amd/compiler/tests/check_output.py`
- **Purpose:** Implements the test checker engine that parses inline check directives and matches them against test output streams.
- **Important symbols:** `CodeCheck`, `PatternCheck`, `StringStream`, `MatchResult`, `do_match()`, `parse_test_source()`, `parse_and_check_test()`.
- **Core configuration:** `initial_code` seeds helper functions and pattern macros (`s64`, `v*`, `match_func`, `search_re`) into checker runtime state.
- **Dependencies:** Python stdlib (`re`, `struct`, `copy`, `string`, etc.); consumes binary packets produced by `main.cpp`.
- **Integration role:** Final oracle for pass/fail/todo/empty; compares observed outputs against expectations extracted from C++ test files.
- **Risks/study notes:** Executes arbitrary inline Python (`exec`) from test comments, so checker behavior is intentionally dynamic; matching semantics (skip vs strict) and variable rollback on failed search are key to debugging flaky checks.

## `sources/graphics/mesa/src/amd/compiler/tests/framework.h`
- **Purpose:** Declares shared unit-test framework types/macros and variant-selection API.
- **Important symbols:** `TestDef`, global `tests` registry, global `output`, `set_variant()`, `fail_test()`, `skip_test()`, `BEGIN_TEST` macros.
- **Configuration logic:** `set_variant(amd_gfx_level, rest)` maps GFX levels to canonical variant strings (`gfx10_3`, `gfx11_5`, etc.).
- **Dependencies:** ACO builder/types, AMD family enums, and constructor-based registration.
- **Integration role:** Macro-based auto-registration populates test map consumed by `main.cpp`.
- **Risks/study notes:** Constructor registration order and variant-string mapping are foundational; wrong mapping breaks variant-gated checks.

## `sources/graphics/mesa/src/amd/compiler/tests/glsl_scraper.py`
- **Purpose:** Scrapes GLSL macro invocations in C++ tests, compiles GLSL to SPIR-V with `glslangValidator`, and emits generated C headers.
- **Important symbols:** `Shader`, `Parser`, `match_decl_re`, `qoShaderModuleCreateInfoGLSL`/`qoCreateShaderModuleGLSL` token handling.
- **Configuration:** `--with-glslang` path override; stage mapping (`VERTEX`→`vert`, etc.); declaration regex extraction for bindings/IO metadata.
- **Dependencies:** Python stdlib + external `glslangValidator`; Meson generator in `meson.build`.
- **Integration role:** Produces `*-spirv.h` used by Vulkan-backed tests (notably `test_isel.cpp`, `test_d3d11_derivs.cpp`).
- **Risks/study notes:** Parsing is regex/token driven, not full GLSL/C parsing; macro/source formatting drift can silently break declaration extraction.

## `sources/graphics/mesa/src/amd/compiler/tests/helpers.cpp`
- **Purpose:** Central test utility implementation for ACO IR/program setup, pass finalization, Vulkan pipeline creation, and IR printing.
- **Important symbols:** global `program/bld/info/config/inputs/nb`, `setup_cs()`, `setup_nir_cs()`, `finish_*_test()` family, `PipelineBuilder`, `get_vk_device()`.
- **Dependencies:** ACO core, NIR, RADV/Vulkan, DRM shim, LLVM target init, AMD GPU info plumbing.
- **Integration role:** Bridges unit tests to real compiler paths (IR validation/optimization/lowering/RA/assembly) and to RADV executable IR queries.
- **Risks:** Heavy global mutable state and device lifecycle reuse; subtle correctness relies on proper block CFG wiring and explicit validation calls between passes.
- **Study notes:** This file defines the practical test harness API most test cases depend on; understanding `finish_*` variants is essential to read expected outputs.

## `sources/graphics/mesa/src/amd/compiler/tests/helpers.h`
- **Purpose:** Public header for test helpers, data structures, globals, and Vulkan pipeline utility class interface.
- **Important symbols:** `QoShaderDecl*` types, `QoShaderModuleCreateInfo`, helper function declarations, `PipelineBuilder` API.
- **Dependencies:** Vulkan headers, `framework.h`, NIR builder, ACO types.
- **Integration role:** Shared contract between tests and `helpers.cpp`; generated SPIR-V headers instantiate `QoShaderModuleCreateInfo` consumed here.
- **Risks/study notes:** Large mutable `PipelineBuilder` surface (fixed-size arrays, manual counters) requires careful usage; declaration metadata quality directly affects pipeline layout synthesis.

## `sources/graphics/mesa/src/amd/compiler/tests/main.cpp`
- **Purpose:** Entry-point test runner: discovers registered tests, runs selected tests/variants, and optionally delegates output checking to Python.
- **Important symbols:** `tests` map, `set_variant()`, `run_test()`, `write_test()`, `check_output()`, CLI parsing (`--list`, `--no-check`).
- **Dependencies:** framework globals/macros, LLVM AMDGPU init, external Python checker (`check_output.py`) via `ACO_TEST_PYTHON_BIN`.
- **Integration role:** Produces structured binary packets of per-variant outputs and expected-status overrides for checker consumption.
- **Risks:** Fork/pipe/execlp orchestration is sensitive; large buffered outputs and nonstandard exit-code conventions (`99` in several flows) may surprise tooling.
- **Study notes:** Variant filtering is implemented at runtime via `set_variant()` callbacks, not static test enumeration.

## `sources/graphics/mesa/src/amd/compiler/tests/meson.build`
- **Purpose:** Build/test wiring for ACO unit tests and SPIR-V header generation.
- **Important symbols/config:** `aco_tests_files`, `spirv_files`, `gen_spirv` generator invoking `glsl_scraper.py`, compile defs (`ACO_TEST_SOURCE_DIR`, `ACO_TEST_BUILD_ROOT`, `ACO_TEST_PYTHON_BIN`).
- **Dependencies:** LLVM, ACO/NIR/Mesa libs, RADV, noop DRM shim, Vulkan util headers, Python + glslang.
- **Integration role:** Ensures generated shader headers are built before test executable; sets `LD_PRELOAD` for DRM shim test environment.
- **Risks/study notes:** Test behavior depends on toolchain versions (LLVM/glslang) and preload environment; generated files are part of the ABI between tests and harness.

## `sources/graphics/mesa/src/amd/compiler/tests/test_assembler.cpp`
- **Purpose:** Extensive assembler/disassembler golden tests for ACO instruction lowering/encoding across GPU generations.
- **Important coverage:** Branch range/long-jump rewriting, SMEM/MUBUF/MTBUF/MIMG/FLAT encodings, cache/scope flags, DPP/VOPD/VINTERP/EXP behavior, new ISA paths (e.g., gfx11_7 ops).
- **Dependencies:** `helpers.h`, `amdgfxregs.h`, LLVM version macros, checker DSL (`//~`, `//;`, variable functions).
- **Integration role:** High-signal regression suite for textual asm and binary encoding stability, including LLVM-version-conditional expectations.
- **Risks:** Expected strings are brittle against disassembler wording/version changes; heavy variant-gating logic can mask real regressions if conditions drift.
- **Study notes:** Use as canonical reference for instruction syntax differences by `gfx` and LLVM major version.

## `sources/graphics/mesa/src/amd/compiler/tests/test_builder.cpp`
- **Purpose:** Validates `Builder::v_mul_imm` optimization strategy selection across architectures.
- **Important symbols:** `BEGIN_TEST(builder.v_mul_imm)`, `setup_cs("v1 v1 s1 s1", ...)`, `writeout()`, `finish_opt_test()`.
- **Coverage:** Constant-multiply lowering into zero/identity, shifts, shift-add/sub chains, literal vs inline constant tradeoffs.
- **Dependencies:** ACO builder, optimization pass pipeline, variant checks for `gfx8/9/10`.
- **Integration role:** Ensures front-end builder canonicalization feeds optimizer with expected IR patterns.
- **Risks/study notes:** Pattern expectations are architecture-specific and can change with peephole policy updates.

## `sources/graphics/mesa/src/amd/compiler/tests/test_d3d11_derivs.cpp`
- **Purpose:** Regression tests for derivative/WQM handling around texture operations, especially D3D11-style behavior in fragment shaders.
- **Important symbols:** inline GLSL macros (`qoShaderModuleCreateInfoGLSL`), `PipelineBuilder`, `print_ir(..., "ACO IR"/"Assembly")`.
- **Coverage:** simple/constant coords, discard/demote, bias/offset, array/cube/cube-array, `dFdx/dFdy`, `textureQueryLod`, NSA constraints, cube `txd` to `tex` transform behavior.
- **Dependencies:** generated `test_d3d11_derivs-spirv.h`, Vulkan device setup from helpers, RADV internal IR introspection.
- **Integration role:** End-to-end shader path test (GLSL→SPIR-V→pipeline compile→IR dump) validating compiler lowering decisions, not just standalone ACO building.
- **Risks/study notes:** Highly sensitive to backend scheduling/SSA naming changes; assertions intentionally focus on semantic patterns and control-flow landmarks.

## `sources/graphics/mesa/src/amd/compiler/tests/test_hard_clause.cpp`
- **Purpose:** Tests hard-clause formation pass behavior (grouping memory/image instructions into `s_clause` regions).
- **Important symbols:** helper creators (`create_mubuf`, `create_mimg`, `create_smem`, etc.), tests for type restrictions, size limits, NSA interactions, descriptor heuristics, store handling.
- **Dependencies:** ACO builder/opcodes, `helpers.h`, architecture variants (`GFX10`, `GFX10_3`, `GFX11`).
- **Integration role:** Verifies clause formation heuristics and hardware-specific constraints in post-lowering optimization/scheduling stages.
- **Risks/study notes:** Some expectations are explicitly heuristic/“unclear best behavior”; tests may require updates when clause cost model evolves.

