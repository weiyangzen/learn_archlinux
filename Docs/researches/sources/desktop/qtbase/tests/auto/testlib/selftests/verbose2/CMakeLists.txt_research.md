# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/verbose2/CMakeLists.txt

Source group: `group-016558-d8fbb39b1271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/verbose2/CMakeLists.txt`

**Purpose**
- Defines a Qt selftest executable target `verbose2` for TestLib verbosity behavior, reusing `tst_counting.cpp` from a sibling test area.
- Configures this variant to run with verbosity level 2 via a compile-time define.

**Important symbols / configuration**
- `qt_internal_add_executable(verbose2 ...)`: internal Qt build macro creating the test binary.
- `NO_INSTALL`: prevents installation; test-only artifact.
- `EXCEPTIONS`: enables C++ exceptions for this target.
- `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: places binary in the current build dir.
- `SOURCES ../counting/tst_counting.cpp`: shared test source; indicates this target is a parameterized build variant.
- `DEFINES TESTLIB_VERBOSITY_ARG=-v2`: key knob controlling expected runtime argument/behavior in the test source.
- `LIBRARIES Qt::Test`: links against Qt Test framework.
- `qt_internal_apply_testlib_coverage_options(verbose2)`: applies coverage-related options consistently with other TestLib selftests.

**Dependencies**
- Build-system dependency on Qt internal CMake API (`qt_internal_*` macros/functions).
- Runtime/test dependency on `Qt::Test`.
- Source-level dependency on `../counting/tst_counting.cpp` semantics expecting `TESTLIB_VERBOSITY_ARG`.

**Integration role**
- Acts as one member of a matrix of verbosity selftests (this one targeting `-v2`), likely validating output/detail level handling in TestLib.
- Reuses common test logic while varying compile definitions to avoid duplicate source files.

**Risks**
- Relative source path (`../counting/tst_counting.cpp`) is fragile if directory layout changes.
- Coupling to internal Qt CMake helpers can break if internal macro contracts change.
- Compile-time define approach may hide runtime argument-path issues if not paired with complementary runtime-driven tests.

**Study notes**
- Compare with sibling verbosity test CMake files (e.g., likely `verbose1`, `verbose3`) to understand the full test matrix pattern.
- Inspect `tst_counting.cpp` for how `TESTLIB_VERBOSITY_ARG` is consumed and what assertions differ by level.
- Check how `qt_internal_apply_testlib_coverage_options` modifies flags to ensure coverage consistency across selftests.

