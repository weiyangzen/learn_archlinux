# Research: sources/desktop/qtbase/tests/auto/cmake/test_config_expressions/CMakeLists.txt

Source group: `group-014950-97853d44d3fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_config_expressions/CMakeLists.txt`

**Purpose**
- Defines a CMake-side unit test for `qt_evaluate_config_expression` from Qt’s `QtFeature` module.
- Verifies boolean logic, string operations, list membership, target existence, parentheses precedence, and selected real-world-style feature gate expressions.
- Explicitly documents unsupported expression forms via negative tests (`expect_failure_*`).

**Important Symbols / Configuration**
- `find_package(Qt6 REQUIRED)` + `include(QtFeature)`: pulls in Qt CMake API under test.
- Helper functions:
  - `assert(expected_value ...)`: evaluates expression and fails if result differs.
  - `assert_T(...)` / `assert_F(...)`: convenience wrappers for `ON` / `OFF`.
  - `expect_failure(expected_value ...)`: fails if expression *does* evaluate to expected value (used to validate known limitations).
  - `expect_failure_T(...)` / `expect_failure_F(...)`: wrappers for failure expectation.
- Test variables:
  - General logic vars: `A`, `B`, `C`.
  - String/list vars: `str1`, `str2`, `empty_string`, `processor`, `primary_colors`.
  - Feature-style vars: `INPUT_xcb`, `INPUT_xkbcommon`, `FEATURE_*`, `TEST_separate_debug_info`.
- Target test setup:
  - Writes `lib1.cpp` at configure time and creates `lib1` static target to test `TARGET <name>` expressions.

**Dependencies**
- CMake minimum `3.16`.
- Qt6 CMake package and specifically `QtFeature` (for `qt_evaluate_config_expression`).
- Standard CMake commands: `file(WRITE)`, `add_library`, conditional/message handling.

**Integration Role**
- Acts as a focused regression guard for Qt’s configuration-expression evaluator used in feature logic across Qt modules.
- Helps ensure expression parsing/evaluation behavior remains stable when updating Qt CMake internals.

**Risks / Fragility**
- Negative tests encode current parser limitations (e.g., variable on RHS of `STREQUAL`, literal on LHS); behavior changes could flip these expectations and require intentional test updates.
- Uses configure-time assertions (`message(FATAL_ERROR)`), so failures stop configuration immediately.
- Hardcoded assumptions about truthy/falsey tokens (`ON/OFF`, `TRUE/FALSE`) and expression grammar may be sensitive to parser evolution.

**Study Notes**
- This file doubles as executable documentation of supported expression grammar.
- Real-value learning points are:
  - Operator precedence and parentheses handling.
  - What `qt_evaluate_config_expression` accepts vs rejects.
  - How feature flags (`FEATURE_*`, `INPUT_*`) are composed into multi-clause gating logic similar to production Qt feature checks.

