# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qproperty/tst_qproperty.cpp

Source group: `group-015294-8c02b6bb97f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/kernel/qproperty/CMakeLists.txt`

- **Purpose:** Defines the `tst_qproperty` auto-test target for Qt Core property/binding behavior.
- **Build configuration:**  
  - In standalone mode (not `QT_BUILDING_QT` and not `QT_BUILD_STANDALONE_TESTS`), it bootstraps a minimal CMake project (`cmake_minimum_required(3.16)`, `project(tst_qproperty)`), then loads `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Always registers the test via `qt_internal_add_test`.
- **Important symbols/config:** `QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`, `qt_internal_add_test`, `Qt6BuildInternals`.
- **Dependencies:** Links against private Qt modules: `Qt::CorePrivate`, `Qt::TestPrivate`.
- **Integration role:** This file is the test harness entrypoint for CI/buildsystem integration of the QProperty regression and behavior suite.
- **Risks:** Reliance on private modules means internals/API churn can break test build; standalone-vs-internal build paths can drift if flags/macros change.
- **Study notes:** If test discovery/build fails, first verify which build mode is active and whether `Qt6BuildInternals` is available for standalone execution.

## `sources/desktop/qtbase/tests/auto/corelib/kernel/qproperty/tst_qproperty.cpp`

- **Purpose:** Comprehensive behavioral and regression test suite for `QProperty`, `QBindable`, `QUntypedBindable`, compat/bindable QObject properties, notification semantics, and binding engine edge cases.
- **Core test coverage themes:**
  - Binding lifecycle: creation, replacement, `takeBinding`, sticky bindings, uninstall behavior.
  - Dependency tracking: single/multiple/recursive deps, deleted deps, fake-dependency avoidance, unchanged-value suppression.
  - Notification semantics: `onValueChanged`, `subscribe`, `addNotifier`, grouped updates (`QScopedPropertyUpdateGroup`), no double notifications.
  - Error handling: binding loops, explicit binding errors, source-location capture (`QT_PROPERTY_COLLECT_BINDING_LOCATION`).
  - QObject integration: `Q_OBJECT_BINDABLE_PROPERTY`, `Q_OBJECT_COMPAT_PROPERTY`, `QMetaProperty::bindable`, adaptor bindings for non-`BINDABLE` properties.
  - Thread aspects: binding status across thread moves/restarts (`QT_CONFIG(thread)` guarded tests).
  - Memory/reallocation safety: binding storage reallocation, observer list mutation during iteration, observer lifetime/deref behavior.
- **Important symbols/classes/macros:**
  - Test class: `tst_QProperty` with many `private slots`.
  - Helper/fixture types: `DtorCounter`, `ChangeDuringDtorTester`, `BindingLoopTester`, `ReallocTester`, `MyQObject`, `CompatPropertyTester`, `PropertyAdaptorTester`, `TestObject`, others.
  - Internal/private APIs heavily used: `QPropertyBindingPrivate`, `QPropertyBindingDataPointer`, `QObjectPrivate`, `qGetBindingStorage`, `QBindingObserverPtr`.
  - Qt property macros: `Q_OBJECT_BINDABLE_PROPERTY`, `Q_OBJECT_COMPAT_PROPERTY`, `_WITH_ARGS`, `Q_OBJECT_COMPUTED_PROPERTY`.
- **Dependencies:** `QObject`, `QSignalSpy`, `qtest`, `qproperty`, private headers `qproperty_p.h`, `qobject_p.h`, `qcomparisontesthelper_p.h`, optional `source_location` / `experimental/source_location`.
- **Integration role:** Acts as a high-signal regression net for Qt Core binding internals; protects API contracts and subtle runtime guarantees across direct `QProperty` and QObject-property pathways.
- **Risks/fragility points:**
  - Uses private internals and warning-message string matching (`QTest::ignoreMessage`), both brittle under refactors.
  - Some tests assume internal storage behavior/capacity patterns (reallocation-focused cases), which can fail on implementation changes without semantic regressions.
  - Complex side-effectful bindings and destruction-time mutation tests are sensitive to ordering and may expose flaky behavior if engine scheduling changes.
- **Study notes:** Best read by feature cluster (lifecycle, deps, notifications, QObject bridge, threading) rather than function order; many tests encode invariants of the binding engine that are not obvious from public API docs alone.

