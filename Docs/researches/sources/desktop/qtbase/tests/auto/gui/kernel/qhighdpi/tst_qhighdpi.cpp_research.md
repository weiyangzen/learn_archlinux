# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qhighdpi/tst_qhighdpi.cpp

Source group: `group-016209-1f048cf878a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qhighdpi/CMakeLists.txt`

**Purpose**
- Defines the `tst_qhighdpi` auto test target for Qt GUI high-DPI behavior.

**Important symbols / configuration**
- Conditional standalone setup:
  - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, creates project, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
- `qt_internal_add_test(tst_qhighdpi ...)`:
  - Source: `tst_qhighdpi.cpp`
  - Links: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`

**Dependencies**
- Qt internal build macros (`qt_internal_add_test`)
- Private Qt modules (`CorePrivate`, `GuiPrivate`) indicate internal API testing.

**Integration role**
- Hooks this test into Qt’s auto-test matrix for GUI/kernel high-DPI logic; supports both in-tree and standalone test execution.

**Risks**
- Reliance on private libraries makes this test sensitive to internal API refactors.
- Build behavior differs by standalone/in-tree mode; CI coverage should include both modes if relevant.

**Study notes**
- This file is mostly wiring; substantive behavior and risk live in `tst_qhighdpi.cpp`.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qhighdpi/tst_qhighdpi.cpp`

**Purpose**
- Comprehensive high-DPI regression test suite for Qt GUI behavior across:
  - DPI-to-DPR mapping
  - Runtime DPI changes
  - Env-var overrides
  - Coordinate transforms across multi-screen and mixed-DPI setups
  - Mouse events/velocity and cursor positioning
  - Signal emissions on scaling-factor changes

**Important symbols / configuration**
- Test class: `tst_QHighDpi : QObject` with many `private slots` as test cases.
- Offscreen platform harness:
  - `createStandardScreens(...)` builds 3-screen JSON topology.
  - `createOffscreenApplication(...)` writes `qt-offscreen-test-config.json`, launches `QGuiApplication` with `-platform offscreen:configfile=...`.
  - `setOffscreenConfiguration(...)` / `offscreenConfiguration()` use `QPlatformNativeInterface::nativeResourceForIntegration(...)` and reinterpret-cast function pointers to mutate/read plugin config at runtime.
- Constants:
  - `standardScreenWidth=640`, `standardScreenHeight=480`, `standardBaseDpi=96`, `standardScreenCount=3`.
- Data-driven helpers:
  - `standardScreenDpiTestData()` feeds common DPI profiles (96, 192, mixed, Android-normalized values).

**Dependencies**
- Private/internal APIs:
  - `<private/qhighdpiscaling_p.h>`
  - QPA headers (`qplatformscreen.h`, `qplatformnativeinterface.h`)
- Qt test/runtime:
  - `QTest`, `QSignalSpy`, `QGuiApplication`, `QWindow`, `QScreen`, `QCursor`
  - JSON/CBOR (`QJson*`, `QCborMap`) for offscreen plugin config manipulation.

**Integration role**
- Validates contract between Qt high-DPI scaling internals and GUI-facing behavior under the offscreen QPA backend.
- Exercises env var policy surface (`QT_SCALE_FACTOR`, `QT_SCREEN_SCALE_FACTORS`, `QT_USE_PHYSICAL_DPI`, `QT_SCALE_FACTOR_ROUNDING_POLICY`) and app-level rounding policy APIs.
- Acts as a guardrail for multi-screen coordinate mapping semantics and event coordinate correctness.

**Risks**
- Heavy dependence on offscreen platform plugin internals (`setConfiguration` / `configuration` native resources); fragile if plugin integration keys/signatures change.
- Uses private APIs and reinterpret-cast function pointers, increasing ABI/refactor fragility.
- Global process state mutation:
  - Env vars and static app argv storage; cleanup unsets env vars but failures mid-test can still cascade.
- Timing/simulation sensitivity:
  - Mouse velocity assertions depend on synthetic event timing and filtering behavior (Kalman mention), potentially flaky across backend/runtime changes.
- Notable code smell:
  - `createOffscreenApplication()` open/truncate block is suspicious (`if (!open()) configFile.resize(0);`) and may not do what comment implies.
- Minor typo-level issues (`expexted*`, `defualt`, `non-intuitivly`) reduce readability but not behavior.

**Study notes**
- Key behavioral invariants this suite enforces:
  - DPR scales from `dpi / baseDpi`, clamped to minimum 1.
  - Environment and app policy precedence for scale/rounding.
  - Mapping round-trips (`mapToGlobal`/`mapFromGlobal`, `QHighDpi::toNativePixels`/`fromNativePixels`) should be stable, including edge/off-screen cases.
  - Geometry change signals should emit when global/screen factors are changed.
- The test intentionally documents ambiguous behavior for spanning windows and out-of-window coordinate mapping; treat those comments as known boundary semantics, not strict linear-space guarantees.

