# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/tst_qtextedit.cpp

Source group: `group-016840-bd40b151eafc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/.gitignore`
- **Purpose**: Keeps local/generated test artifacts out of version control.
- **Ignored outputs**:
  - `tst_qtextedit`: compiled test binary.
  - `foo.png`: temporary image file created by clipboard/image-related tests.
- **Integration role**: Prevents noisy diffs from normal test runs in this directory.
- **Risk note**: If new generated artifacts are introduced and not ignored, CI/dev trees may accumulate untracked files.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/CMakeLists.txt`
- **Purpose**: Defines build and test registration for the `tst_qtextedit` autotest.
- **Important configuration/symbols**:
  - Standalone-test bootstrap when not building inside full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `test_data` includes `fullWidthSelection` reference images.
  - `qt_internal_add_test(tst_qtextedit ...)` with source `tst_qtextedit.cpp`.
  - Links both public and private Qt libs: `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::WidgetsPrivate` (plus public Core/Gui/Widgets).
  - macOS extension links `${FWAppKit}`.
- **Dependencies**:
  - Qt internal test infrastructure and private APIs.
  - Platform-conditional AppKit linkage on macOS.
- **Integration role**: Wires this test into QtBase’s widgets autotest suite and ensures test image assets are available at runtime.
- **Risk note**: Private-library coupling means internal API changes can break test builds.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/tst_qtextedit.cpp`
- **Purpose**: Comprehensive regression/behavioral test suite for `QTextEdit`, covering editing, formatting, cursor movement, clipboard/mime, IME, bidi, wrapping, undo/redo, rendering, and known bug regressions.
- **Important symbols and structure**:
  - Main test class: `tst_QTextEdit : QObject` with `initTestCase/init/cleanup/...` and a very large set of `private slots` test cases.
  - Shared state:
    - `QTextEdit *ed`
    - `PlatformInputContext m_platformInputContext` injected through `QInputMethodPrivate::testContext`.
    - `m_fullWidthSelectionImagesFolder` from `QFINDTESTDATA("fullWidthSelection")`.
  - Helper/test doubles:
    - `QtTestDocumentLayout` (custom `QAbstractTextDocumentLayout`) for layout-loop regression behavior.
    - `CursorPositionChangedRecorder`, `UndoRedoRecorder`, `SignalReceiver`.
    - `MyTextEdit` (counts mime override calls), `TestEdit`, `CountingTextEdit`, wheel-event subclass `TextEdit`.
    - Custom paint capture path: `MyPaintEngine` + `MyPaintDevice` to assert preedit text formatting.
  - Visual-golden helpers:
    - `compareWidgetAndImage()` does per-pixel comparison with RGB tolerance and writes `failed_*.png` on mismatch.
    - `fullWidthSelection*` tests gated by `QT_BUILD_INTERNAL`.
  - Entry point: `QTEST_MAIN(tst_QTextEdit)`.
- **Dependencies**:
  - Qt Test (`QTest`, `QSignalSpy`) plus Qt Widgets/Gui/Text internals (`QWidgetTextControl`, `QApplicationPrivate`, `QInputMethodPrivate`).
  - Shared platform test helpers (`platformclipboard.h`, `platforminputcontext.h`).
  - Optional feature gates (`QT_NO_CLIPBOARD`, `QT_NO_CONTEXTMENU`, `QT_CONFIG(textmarkdownreader)`, `QT_CONFIG(regularexpression)`, etc.).
- **Integration role**:
  - Acts as a high-value safety net for `QTextEdit` behavior across user interaction paths and historical QTBUG regressions.
  - Exercises both public API contracts and internal text-control behavior that affects platform/editor correctness.
- **Risks / fragility hotspots**:
  - **Platform variance**: multiple OS-specific branches and skips (clipboard availability, macOS behavior, window-grab capability).
  - **Rendering sensitivity**: pixel/image-based checks can be brittle with DPI/font/style changes; code explicitly mitigates with test fonts and DPI attribute handling.
  - **Private API reliance**: internal headers/classes increase break risk during refactors.
  - **Async/UI timing**: uses `qWaitForWindowExposed`, `QTRY_*`, event-loop timing; potential intermittent failures in headless or constrained CI.
  - **Known expected failure**: `copyAvailable` includes explicit `QEXPECT_FAIL` for unresolved behavior.
- **Study notes**:
  - Good map of `QTextEdit` contract boundaries: formatting persistence, selection semantics, undo/redo signal correctness, IME query/commit semantics, and wrap/cursor movement edge cases.
  - Data-driven tests (`*_data`) are key for separators, bidi paths, and format-after-enter scenarios.
  - If debugging regressions, start from targeted helper classes and the feature-gated blocks (`#ifdef`/`QT_CONFIG`) to understand environment-dependent outcomes.

