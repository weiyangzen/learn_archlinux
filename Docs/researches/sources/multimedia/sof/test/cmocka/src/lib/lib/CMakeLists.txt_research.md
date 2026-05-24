# Research: sources/multimedia/sof/test/cmocka/src/lib/lib/CMakeLists.txt

Source group: `group-026113-8178e488a95c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/test/cmocka/src/lib/lib/CMakeLists.txt`
- **Purpose**: Defines two CMocka test executables for SOF `lib.c` string helpers (`rstrcmp`, `rstrlen`).
- **Important symbols/configuration**:
  - `cmocka_test(rstrcmp ...)`
  - `cmocka_test(rstrlen ...)`
  - Both targets compile their test source plus `${PROJECT_SOURCE_DIR}/src/lib/lib.c` directly.
- **Dependencies**:
  - Build-time CMake macro `cmocka_test` (provided by project test infra).
  - Source dependency on `src/lib/lib.c`.
- **Integration role**:
  - Wires unit tests into the SOF CMocka test suite so CI can validate core string utility behavior.
- **Risks**:
  - Tests are tightly coupled to direct compilation of `lib.c`; refactors splitting symbols across files may silently break linkage/setup.
  - No explicit per-target compile options shown here (relies on inherited defaults).
- **Study notes**:
  - This file is minimal orchestration; functional coverage lives entirely in `rstrcmp.c` and `rstrlen.c`.

### FILE: `sources/multimedia/sof/test/cmocka/src/lib/lib/rstrcmp.c`
- **Purpose**: Unit-test behavioral contract of `rstrcmp` across equality, lexical ordering, length mismatch, embedded-`NUL`, and long-string cases.
- **Important symbols/configuration**:
  - Test functions `test_lib_lib_rstrcmp_*`.
  - `cmocka_unit_test(...)` array in `main`.
  - `cmocka_set_message_output(CM_OUTPUT_TAP)` selects TAP output for CI parsing.
  - Assertions: `assert_int_equal`, `assert_true(r < 0)`, `assert_true(r > 0)`.
- **Dependencies**:
  - CMocka (`<cmocka.h>`) and harness headers (`stdarg.h`, `setjmp.h`, `stdint.h`).
  - `rstrcmp` symbol resolved from linked `src/lib/lib.c`.
  - Includes `<rtos/alloc.h>` (likely for project-wide test compile consistency, not directly used here).
- **Integration role**:
  - Guards low-level string compare semantics used by runtime/lib code paths; helps detect regressions in signed comparison behavior and terminator handling.
- **Risks**:
  - No test for `NULL` pointer arguments; API precondition remains implicit.
  - Expects only sign (`<0`, `>0`), not exact delta value; good for portability but may miss value-specific regressions if callers depend on magnitude.
  - Embedded-`NUL` tests confirm C-string stop-at-first-`NUL`; does not validate behavior on non-terminated buffers.
- **Study notes**:
  - Case-sensitivity is explicitly validated (`"abc"` vs `"aBc"` expected positive due to ASCII ordering).
  - Long-string tests (2048 bytes) act as basic scale/sanity checks but are not performance benchmarks.

### FILE: `sources/multimedia/sof/test/cmocka/src/lib/lib/rstrlen.c`
- **Purpose**: Unit-test `rstrlen` length computation for empty, single-char, normal, long, and embedded-`NUL` inputs.
- **Important symbols/configuration**:
  - Test functions `test_lib_lib_rstrlen_*`.
  - Local macros in `main`:
    - `#define c_u_t(x) cmocka_unit_test(x)`
    - `#define c_m_unit_test CMUnitTest`
  - Comment indicates style/lint workaround: `// CHECK: Avoid CamelCase: <CMUnitTest>`.
  - TAP output via `cmocka_set_message_output(CM_OUTPUT_TAP)`.
- **Dependencies**:
  - CMocka harness headers and framework.
  - `rstrlen` implementation from linked `src/lib/lib.c`.
  - `<rtos/alloc.h>` included but not directly used by test logic.
- **Integration role**:
  - Verifies foundational string-length utility behavior used across SOF components; especially confirms C-string semantics at first `NUL`.
- **Risks**:
  - No `NULL` pointer test; robustness/contract for null input is unspecified by this suite.
  - Long-string test validates correctness only, not overflow behavior for very large sizes beyond `int`.
  - Macro aliasing in `main` improves lint compliance but may reduce readability for new maintainers.
- **Study notes**:
  - `"Lorem\0Ipsum\0"` expecting `5` reinforces that `rstrlen` must stop at first terminator, matching standard `strlen` behavior.

