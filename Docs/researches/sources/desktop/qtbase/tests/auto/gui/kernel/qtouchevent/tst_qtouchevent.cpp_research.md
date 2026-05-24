# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qtouchevent/tst_qtouchevent.cpp

Source group: `group-016223-56e7508bced4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qtouchevent/BLACKLIST`
- **Purpose:** Declares platform-specific expected failures/skips for `tst_qtouchevent`.
- **Important configuration:**
  - `multiPointRawEventTranslationOnTouchPad` blacklisted on `windows-11`, `android`, `wayland` (linked comment: `QTBUG-101519`).
  - `touchBeginWithGraphicsWidget` blacklisted on `android`.
- **Dependencies:** Consumed by Qt test infrastructure (`ctest`/Qt test runner blacklist handling).
- **Integration role:** Shields CI from known platform regressions while preserving test coverage elsewhere.
- **Risks:** Blacklist entries can hide regressions if not periodically revalidated; issue reference exists for only one case.
- **Study notes:** Track status of `QTBUG-101519`; verify whether `wayland/android` behavior is still divergent in current input stack.

---

### `sources/desktop/qtbase/tests/auto/gui/kernel/qtouchevent/CMakeLists.txt`
- **Purpose:** Builds and registers the `tst_qtouchevent` auto test.
- **Important symbols/configuration:**
  - Standalone-test bootstrap path when not building inside full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `qt_internal_add_test(tst_qtouchevent ...)` with source `tst_qtouchevent.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
- **Dependencies:** Public GUI/widgets APIs plus private Qt internals (explicit `GuiPrivate` dependency).
- **Integration role:** Hooks this test into QtBase GUI/kernel test suite in both monorepo and standalone modes.
- **Risks:** Private library dependency means tighter coupling to internal API changes.
- **Study notes:** If porting outside QtBase, private headers/libs are the main blocker.

---

### `sources/desktop/qtbase/tests/auto/gui/kernel/qtouchevent/tst_qtouchevent.cpp`
- **Purpose:** Comprehensive behavioral test suite for touch event lifecycle, routing, translation, device separation, grabbers, and velocity across widgets/graphics/window paths.
- **Important symbols/configuration:**
  - Helper receivers:
    - `tst_QTouchEventWidget` (`QWidget`): records begin/update/end points, acceptance flags, optional self-delete during handlers.
    - `tst_QTouchEventGraphicsItem` (`QGraphicsItem`): similar tracking plus counters and weak-pointer nulling checks.
    - `GrabberWindow` (`QWindow`): validates exclusive/passive grabber APIs and velocity/timestamp propagation.
    - `WindowTouchEventFilter`: aggregates touch streams per `QPointingDevice*`.
  - Fixture devices:
    - `touchScreenDevice`, `secondaryTouchScreenDevice`, `touchPadDevice` via `QTest::createTouchDevice`.
    - Touchpad virtual geometry configured through `QInputDevicePrivate`.
  - Key test areas:
    - `state`, `qPointerUniqueId` basic invariants.
    - Acceptance/propagation semantics (`touchDisabledByDefault`, `touchBeginPropagatesWhenIgnored`, `touchUpdateAndEndNeverPropagate`).
    - Raw QPA translation via `QWindowSystemInterface::handleTouchEvent` and `QWindowSystemInterfacePrivate::toNativeTouchPoints`.
    - Multi-point/multi-device behavior (`multiPoint...`, `touchOnMultipleTouchscreens`, `testMultiDevice`).
    - Robustness under object deletion during dispatch.
    - Graphics-scene regression coverage (`crashInQGraphicsSceneAfterNotHandlingTouchBegin`, `touchBeginWithGraphicsWidget`).
    - Grabber persistence and cleanup (`grabbers`), event-point velocity/timestamp evolution (`velocity`).
- **Dependencies:**
  - Qt public modules: Gui, Widgets, Core, Test.
  - Qt private/QPA internals: `qwindowsysteminterface_p.h`, `qeventpoint_p.h`, `qpointingdevice_p.h`, `qguiapplication_p.h`, `qhighdpiscaling_p.h`, etc.
- **Integration role:** Acts as a regression net around Qt’s input pipeline from low-level platform event injection to high-level delivery semantics.
- **Risks:**
  - Platform sensitivity (window activation, cursor behavior, DPI scaling, compositor differences) creates flakiness/skips.
  - Heavy reliance on private internals may require frequent updates when input stack evolves.
  - Some assertions document known inconsistencies (e.g., synth-mouse side effects on ellipse data), indicating unresolved architectural edge cases.
- **Study notes:**
  - For deeper debugging, follow paths around `QGuiApplicationPrivate::processTouchEvent`, synth-mouse generation, and `QApplicationPrivate::translateRawTouchEvent`.
  - Correlate blacklist entries with `multiPointRawEventTranslationOnTouchPad` and `touchBeginWithGraphicsWidget` conditions (`WindowActivation`, `QHighDpiScaling`, platform cursor behavior).

