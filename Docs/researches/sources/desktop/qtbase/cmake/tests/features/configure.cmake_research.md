# Research: sources/desktop/qtbase/cmake/tests/features/configure.cmake

Source group: `group-013361-8583de698b8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/cmake/tests/features/CMakeLists.txt`

**Purpose**
- Defines a standalone CMake test project (`FeaturesTest`) to validate Qt feature-system behavior at configure time.
- Sets up a `GlobalConfig` interface target as the feature module container, then runs assertions on expected `QT_FEATURE_*` values.

**Important Symbols / Configuration**
- `project(FeaturesTest ... LANGUAGES CXX C)`: test scope and language enablement.
- `CMAKE_MODULE_PATH` append: adds Qt-local module roots plus extra/kwin find-modules for custom CMake includes.
- `include(QtSetup)`, `include(QtPostProcess)`: Qt-specific pre/post configure hooks.
- `add_library(GlobalConfig INTERFACE)`: feature carrier target without compiled objects.
- `qt_feature_module_begin(... PUBLIC_FILE ... PRIVATE_FILE ...)` / `qt_feature_module_end(GlobalConfig)`: binds feature declarations to generated config headers (`qconfig.h`, `qconfig_p.h`).
- `include(configure.cmake)`: pulls feature declarations.
- `assert(...)` checks:
  - expected `ON`: `top_a`, `top_enabled`
  - expected `OFF`: `top_b`, `top_disabled`, `top_disabled_enabled`, `top_not_emitted`
- `include(FeatureSummary)` + `feature_summary(...)`: package-detection summary and fatal behavior for missing required packages.
- `add_subdirectory(src)`: delegates deeper test targets/cases.

**Dependencies**
- Qt CMake infrastructure/macros: `QtSetup`, `QtPostProcess`, `qt_feature_module_*`, `assert`, `qt_feature` family (from included modules).
- CMake `FeatureSummary` module.
- Local `configure.cmake` and `src/` subtree.

**Integration Role**
- Acts as the top-level orchestration test for Qt feature declaration/evaluation pipeline.
- Verifies that feature metadata from `configure.cmake` propagates into canonical `QT_FEATURE_*` variables before downstream subdirectory processing.

**Risks / Fragility**
- Heavy reliance on Qt custom macros and include path correctness; path-separator formatting in `CMAKE_MODULE_PATH` list append is nonstandard-looking and could be platform-sensitive.
- Assertions are strict string comparisons; macro behavior changes in Qt feature logic can break tests quickly.
- Requires expected module files to exist in relative locations.

**Study Notes**
- Good entry point for understanding Qt’s configure-time feature flow: module begin/end, declaration include, assertion phase, post-process, summary.
- Compare with `src/` tests to see how top-level feature state is consumed by concrete targets.

---

### `sources/desktop/qtbase/cmake/tests/features/configure.cmake`

**Purpose**
- Declares a focused set of test features to exercise enable/disable, autodetect, emission, and definition behavior in Qt’s feature DSL.

**Important Symbols / Configuration**
- `qt_feature("top_a" PRIVATE ... CONDITION ON)`: unconditional private feature enabled via condition.
- `qt_feature("top_b" PUBLIC PRIVATE ... AUTODETECT OFF)`: both visibility tags present; autodetect disabled, expected off unless forced elsewhere.
- `qt_feature_definition("top_a" "top_defa")`: binds feature to preprocessor definition token.
- `qt_feature("top_enabled" ... ENABLE ON)`: explicit enable.
- `qt_feature("top_disabled" ... DISABLE ON)`: explicit disable.
- `qt_feature("top_disabled_enabled" ... DISABLE ON ENABLE ON)`: conflicting directives, used to validate precedence/resolution behavior (asserted OFF upstream).
- `qt_feature("top_not_emitted" ... EMIT_IF OFF)`: feature should not be emitted to outputs/vars as active (upstream expects OFF).
- `qt_extra_definition("top_extra" "PUBLIC_FOO" PUBLIC)`: extra public definition injection independent of the main feature declarations.

**Dependencies**
- Qt feature macros (`qt_feature`, `qt_feature_definition`, `qt_extra_definition`) provided by previously included Qt CMake modules.
- Consumed by top-level `CMakeLists.txt` through `include()` within a feature-module context.

**Integration Role**
- Serves as the test data/specification layer for top-level assertions.
- Supplies feature declarations that drive generated config headers and `QT_FEATURE_*` variable values.

**Risks / Fragility**
- Semantics of conflicting flags (`DISABLE` + `ENABLE`) depend on macro implementation details; behavior may change across Qt revisions.
- `PUBLIC PRIVATE` combined visibility on one feature is unusual and may be intentionally edge-case coverage.
- `EMIT_IF OFF` behavior can be misread: tests assume resulting observable state is OFF.

**Study Notes**
- Useful minimal catalog of Qt feature DSL knobs.
- Pair each declaration with matching asserts in parent `CMakeLists.txt` to infer precedence and defaulting rules without needing full macro source.

