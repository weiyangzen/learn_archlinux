# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qwindow/tst_foreignwindow.cpp

Source group: `group-016224-6883f930dbbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qwindow/BLACKLIST`

**Purpose**
- Platform-specific expected failures/skips for `qwindow` auto tests.
- Encodes known instability/unsupported behavior by test function name section.

**Important symbols/configuration**
- INI-like sections map directly to test slot names (for example `[positioning]`, `[isActive]`, `[enterLeaveOnWindowShowHide]`).
- Platform selectors include `android`, `windows-10`, `windows-11`, `macos`, `macos-26`, `osx`, `ohos`.
- Inline bug anchors: `QTBUG-*`, `QT6HAROS-*`.

**Dependencies**
- Consumed by Qt test infrastructure during run selection/xfail handling.
- Coupled to exact test names in `tst_qwindow.cpp`.

**Integration role**
- Stabilizes CI by acknowledging known platform regressions while keeping tests active elsewhere.
- Documents current platform support gaps for input/focus/modal/positioning behaviors.

**Risks**
- Drift risk if test names change (blacklist entries silently stop matching).
- Stale bug IDs can mask fixes and keep coverage suppressed longer than necessary.
- Mixed platform labels (`osx` and `macos`) may indicate legacy naming complexity.

**Study notes**
- High concentration of Android and OHOS entries suggests persistent backend differences.
- Focus/mouse-enter/modal interactions are recurrent flaky areas across desktop/mobile platforms.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qwindow/CMakeLists.txt`

**Purpose**
- Defines build targets for `tst_qwindow` and conditional `tst_foreignwindow`.

**Important symbols/configuration**
- `qt_internal_add_test(tst_qwindow ...)` with `tst_qwindow.cpp`.
- `tst_foreignwindow` built only when `APPLE OR WIN32 OR QT_FEATURE_xcb`.
- Links private Qt libs: `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::TestPrivate`.
- Includes shared helper `nativewindow.cmake`; links `nativewindow`.
- Windows+dynamic GL extension: link `user32`.
- Apple bundle property for `tst_foreignwindow`.

**Dependencies**
- Qt internal build macros (`qt_internal_add_test`, `qt_internal_extend_target`).
- Private Qt modules and shared native window helper.
- Platform feature flags (`QT_FEATURE_xcb`, `QT_FEATURE_dynamicgl`).

**Integration role**
- Ensures platform-appropriate compilation of windowing tests, especially foreign/native window interop.
- Bridges common native helper code into this test group.

**Risks**
- Private API linkage increases sensitivity to internal Qt refactors.
- Conditional compilation can hide regressions on unsupported build matrices.
- Standalone-vs-in-tree branching (`Qt6BuildInternals`) adds configuration surface.

**Study notes**
- Build logic mirrors runtime capability checks in test code (compile-time + runtime gating).

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qwindow/tst_foreignwindow.cpp`

**Purpose**
- Validates `QWindow::fromWinId()` semantics and foreign window lifecycle/parenting behavior.

**Important symbols/configuration**
- `tst_ForeignWindow` test class with slots:
  - `fromWinId`, `initialState`
  - `embedForeignWindow`, `embedInForeignWindow`
  - `destroyExplicitly`, `destroyWhenParentIsDestroyed`
- `initTestCase()` gates on `QPlatformIntegration::ForeignWindows`.
- Uses `NativeWindow` abstraction from shared helper.
- Linux-specific flaky guard in `embedForeignWindow` (`#if !defined(Q_OS_LINUX)`).

**Dependencies**
- Qt GUI private internals: `QGuiApplicationPrivate`, `QPlatformIntegration`.
- Native window test shim (`nativewindow.h`) for cross-platform native operations.

**Integration role**
- Covers interop contract between Qt-managed `QWindow` wrappers and externally-owned native windows.
- Confirms ownership boundaries, reparenting behavior, and recreate-after-destroy handling.

**Risks**
- Platform timing/reparent races (explicitly noted flakiness on Linux).
- Semantics rely on backend-specific foreign-window implementations.
- Uses private APIs for capability probing.

**Study notes**
- Key invariant: `fromWinId` does **not** transfer native ownership.
- Distinguishes two modes: embedding foreign into Qt vs embedding Qt into foreign hierarchy.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qwindow/tst_qwindow.cpp`

**Purpose**
- Comprehensive behavioral test suite for `QWindow`: lifecycle, geometry, visibility, focus/activation, modality, input translation, event ordering, parent-child semantics, and platform-specific regressions.

**Important symbols/configuration**
- Core helper classes:
  - `Window`: captures event counts/order, frame positions, state tracking.
  - `ColoredWindow` / `PaintWindow` / `InputTestWindow`: targeted paint/input instrumentation.
  - `PlatformWindowFilter`, `EventWindow`, `ParentWindow`, `ParentEventTester`, tablet helpers.
- Key utility functions:
  - Platform predicates (`isPlatformWayland`, `isPlatformEglFS`, `isPlatformOffscreenOrMinimal`).
  - Fuzzy geometry comparators for HiDPI variance.
  - Synthetic input injectors via `QWindowSystemInterface`.
- Major test domains:
  - Creation/parenting/visibility (`create`, `setParent`, `setVisible*`).
  - Geometry/frame behavior (`positioning`, `framePositioning*`, reparent geometry).
  - Focus/activation/modality (`isActive`, modal dialog/window tests, transient children).
  - Input synthesis and sequencing (touch<->mouse, tablet, cancel/interruption, double-click sequence).
  - Event contract correctness (platform surface sync, enter/leave, child/parent events, destroy semantics).
- Heavy platform guards: Android, Wayland, Windows, macOS, QNX, eglfs, xcb.

**Dependencies**
- Public Qt GUI/Test APIs plus multiple private headers:
  - `qguiapplication_p.h`, `qhighdpiscaling_p.h`, `qwindow_p.h`
  - QPA interfaces (`qwindowsysteminterface.h`, `qplatformintegration.h`, `qplatformwindow.h`)
  - Qt Test private helpers (`qtesthelpers_p.h`)
- Optional OS APIs (`qt_windows.h`, `IsWindowVisible` on Windows).

**Integration role**
- Acts as a regression safety net for Qt’s window system abstraction and backend plugins.
- Encodes known bug reproductions (`QTBUG-*`) into executable specs across platforms.

**Risks**
- High flakiness potential due to async window manager/compositor behavior and timing-sensitive `QTRY_*`.
- Private/QPA dependency makes tests brittle under internal architecture changes.
- Platform-specific skips/expect-fails can reduce effective coverage on some CI lanes.
- Input synthesis global attributes (`AA_Synthesize*`) require careful reset to avoid cross-test interference.

**Study notes**
- This file is effectively a spec for cross-platform `QWindow` contracts, including edge cases around modality/focus and synthesized input.
- When debugging failures, first classify by backend (Wayland/X11/Windows/macOS/Android) and check related skip/xfail history in `BLACKLIST`.

