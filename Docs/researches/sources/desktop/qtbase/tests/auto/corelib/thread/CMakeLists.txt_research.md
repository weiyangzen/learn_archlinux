# Research: sources/desktop/qtbase/tests/auto/corelib/thread/CMakeLists.txt

Source group: `group-016004-b45b2b97ea81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/CMakeLists.txt`

**Purpose**
- Top-level test registration for `corelib/thread` auto-tests in QtBase.
- Gates which thread/concurrency test subdirectories are built based on platform/build features.

**Important symbols/configuration**
- `QT_BUILD_WASM_BATCHED_TESTS`: switches to a reduced WebAssembly-safe test subset, then early `return()`.
- `QT_FEATURE_thread`: master gate for most thread primitives/tests.
- `QT_FEATURE_future`: enables future/promise-related tests.
- `QT_FEATURE_concurrent`: enables `qfuture` test path when available.
- `INTEGRITY`: excludes several tests on Integrity OS (e.g., `qfuture`, `qpromise`, `qfuturewatcher`).
- `TARGET Qt::Concurrent`: additional guard before adding `qfuturewatcher`.
- `CMAKE_CROSSCOMPILING`: skips `qthread` test when cross-compiling.
- Inline bug references: `QTBUG-87431`, `QTBUG-85364` document historical platform/test constraints.

**Dependencies**
- CMake/Qt feature-detection variables are primary inputs.
- Depends on presence of test subdirectories (e.g., `qatomic*`, `qthreadpool`, `qwaitcondition`, etc.).
- Indirect dependency on Qt Concurrent target for watcher tests.

**Integration role**
- Acts as orchestration layer for thread-related test coverage in CI/builds.
- Encodes platform/feature compatibility policy, ensuring unsupported tests are not built.
- Separates normal builds from wasm-batched mode with different coverage breadth.

**Risks**
- Conditional fragmentation can hide regressions (tests silently omitted on some configs).
- Early `return()` in wasm mode makes test matrix behavior easy to misread.
- Feature/target drift (renamed variables/targets) could disable tests without obvious failure.
- Cross-compile exclusion of `qthread` may reduce confidence for toolchain-targeted builds.

**Study notes**
- Compare wasm subset vs normal path to identify deliberate coverage gaps.
- Track why `INTEGRITY` exclusions remain and whether bug references are still current.
- Verify CI reports explicitly list skipped/omitted test dirs per config to avoid false confidence.


