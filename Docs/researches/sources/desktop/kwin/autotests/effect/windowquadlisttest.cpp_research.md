# Research: sources/desktop/kwin/autotests/effect/windowquadlisttest.cpp

Source group: `group-010887-495e5d31b920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/autotests/effect/CMakeLists.txt`

- **Purpose**: Defines and registers effect-related unit tests in KWin’s autotest suite.
- **Important symbols/configuration**:
  - `KWINEFFECTS_UNIT_TESTS` macro auto-generates executables and `add_test(...)` entries for each test name.
  - `kwineffects_unit_tests(windowquadlisttest timelinetest)` builds two standard tests linked against `Qt::Test` and `kwin`.
  - `kwinglplatformtest` is built explicitly with extra sources (`glplatform.cpp`, `version.cpp`) and links `Qt::Gui` + `KF6::ConfigCore` in addition to `Qt::Test`.
  - `ecm_mark_as_test(...)` tags each target as a test (ECM/KDE test metadata).
- **Dependencies**: KDE ECM (`ECMMarkAsTest`), CMake test framework (`add_test`), Qt Test, KWin core library, KF6 Config for config-backed GL platform detection tests.
- **Integration role**: This file is the test entry-point for the `autotests/effect` subtree; CI/distribution test runners depend on these registrations.
- **Risks**:
  - `kwinglplatformtest` compiles implementation `.cpp` files directly, which can drift from normal library link paths and hide/introduce ODR/build-scope differences.
  - Adding new tests via macro is easy, but forgetting required link libs per test can cause subtle build failures.
- **Study notes**: If test behavior changes unexpectedly, verify whether it comes from the `kwin` linked library or the inlined `glplatform.cpp`/`version.cpp` used only by `kwinglplatformtest`.

## FILE: `sources/desktop/kwin/autotests/effect/kwinglplatformtest.cpp`

- **Purpose**: Validates `KWin::GLPlatform` string mapping and GPU/driver detection logic from synthetic config fixtures.
- **Important symbols/configuration**:
  - `Q_DECLARE_METATYPE(KWin::Driver)` and `Q_DECLARE_METATYPE(KWin::ChipClass)` enable typed Qt test data columns.
  - `testDriverToString_*` and `testChipClassToString_*` assert enum→human-readable-string mappings for many driver/chip variants.
  - `testDetect_data()` enumerates files under `data/glplatform`; each file becomes one detection scenario.
  - `readVersion(...)` parses comma-separated version entries into `Version(major, minor, patch)`, defaulting missing/invalid parts to `0`.
  - `QEXPECT_FAIL("amd-catalyst-radeonhd-7700M-3.1.13399", ...)` documents one known failing detection case.
- **Dependencies**: `opengl/glplatform.h`, `glplatform.cpp` implementation behavior, Qt Test data-driven framework, `KConfig`/`KConfigGroup` fixture loading, `Version` utility.
- **Integration role**: Regression guard for compositor capability/driver classification that influences runtime graphics behavior (e.g., compositor recommendation, feature flags, VM detection).
- **Risks**:
  - Test matrix is fixture-driven; missing real-world GPUs/vendors can leave detection gaps.
  - String-based detection is brittle to upstream driver/vendor string format changes.
  - The explicit expected failure can normalize a real bug if it should later be fixed.
- **Study notes**: Focus on how `GLPlatform` derives booleans (`isMesaDriver`, `isVirtualMachine`, vendor flags) and `recommendedCompositor`; these are likely high-impact decision points.

## FILE: `sources/desktop/kwin/autotests/effect/timelinetest.cpp`

- **Purpose**: Exercises `KWin::TimeLine` progression semantics across direction, completion, retargeting, and redirect modes.
- **Important symbols/configuration**:
  - Uses `std::chrono::milliseconds` heavily; test metadata declares it via `Q_DECLARE_METATYPE`.
  - Core behavior tests: `advance(...)`, `done()`, `running()`, `reset()`, `setElapsed()`, `setDuration()`, `toggleDirection()`.
  - Redirect behavior split by source vs target modes, each with `Strict` and `Relaxed`.
  - `QEasingCurve::Linear` is set in most tests to keep value expectations deterministic.
- **Dependencies**: `effect/timeline.h`, Qt Test (`QTEST_MAIN`), chrono literals, Qt easing curves.
- **Integration role**: Protects animation timing guarantees used by effects/transitions; especially important for consistent UX and avoiding state machine glitches.
- **Risks**:
  - Many comparisons use exact `qreal` values (`0.999`, `0.4`), which can be sensitive to implementation/precision changes.
  - Coverage is strong for linear easing but limited for non-linear curve correctness.
  - Redirect mode semantics are subtle; refactors can easily regress edge-state transitions.
- **Study notes**: The redirect mode tests are the most conceptually dense and best entry point for understanding timeline state transitions under direction changes.

## FILE: `sources/desktop/kwin/autotests/effect/windowquadlisttest.cpp`

- **Purpose**: Verifies geometry subdivision behavior of `KWin::WindowQuadList` for both size-based and regular-grid splitting.
- **Important symbols/configuration**:
  - `makeQuad(RectF)` constructs deterministic quads with matching position and UV coordinates.
  - `testMakeGrid_*` validates `makeGrid(quadSize)` under empty, regular, irregular, and multi-quad inputs.
  - `testMakeRegularGrid_*` validates `makeRegularGrid(xSubdivisions, ySubdivisions)` including mixed-size multi-quad input.
  - Matching logic compares all four vertices (`x`, `y`, `u`, `v`) and checks count separately.
- **Dependencies**: `scene/itemgeometry.h` (quad/vertex/rect types), Qt Test, fuzzy float comparison (`qFuzzyIsNull`) for UV deltas.
- **Integration role**: Guards core mesh subdivision used by effect rendering paths; incorrect splitting can produce visual artifacts or wrong texture mapping.
- **Risks**:
  - Tests compare quads by search in expected set (order-insensitive), which is good for nondeterministic ordering but may miss ordering regressions if ordering matters elsewhere.
  - Position checks use exact equality (non-fuzzy), so integer-like geometry assumptions are embedded.
  - Coverage is focused on positive subdivision behavior; invalid parameter handling (e.g., zero/negative subdivisions) is not shown here.
- **Study notes**: The expected quad sets encode intended partition rules; they effectively document how remainder regions are handled in irregular splits.

