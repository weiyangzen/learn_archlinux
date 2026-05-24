# Research: sources/desktop/qtbase/tests/auto/corelib/animation/qvariantanimation/tst_qvariantanimation.cpp

Source group: `group-015067-2206bd961524`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qvariantanimation/CMakeLists.txt`

**Purpose**
Defines the `tst_qvariantanimation` auto test target for Qt Core animation behavior.

**Important symbols / configuration**
- Conditional standalone bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qvariantanimation LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qvariantanimation ...)`
  - `SOURCES`: `tst_qvariantanimation.cpp`
  - `LIBRARIES`: `Qt::TestPrivate`

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`)
- `Qt6BuildInternals` for standalone test mode
- Private test lib `Qt::TestPrivate`

**Integration role**
- Hooks this test into Qt’s internal test harness and also supports out-of-tree/standalone execution mode.

**Risks**
- Uses private testing infrastructure (`Qt::TestPrivate`), so build/test coupling to Qt internals is intentional but brittle for external consumers.
- Standalone condition logic depends on correct build flags (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).

**Study notes**
- Good example of dual-mode Qt test CMake pattern (in-tree vs standalone).
- Confirms this is not a public API sample; it is internal test wiring.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qvariantanimation/tst_qvariantanimation.cpp`

**Purpose**
Unit tests for `QVariantAnimation` core property semantics, interpolation behavior, warnings, and bindable property integration.

**Important symbols / configuration**
- `tst_QVariantAnimation : QObject` with test slots:
  - lifecycle/basic state: `construction`, `destruction`, `currentValue`
  - property semantics: `easingCurve`, `startValue`, `endValue`, `keyValueAt`, `keyValues`, `duration`
  - interpolation checks: `interpolation`
  - Qt property binding checks: `durationBindings`, `easingCurveBindings`
- `TestableQVariantAnimation : QVariantAnimation`
  - overrides pure virtual `updateCurrentValue(const QVariant&)` as no-op to instantiate subclass safely.
- Qt test entry:
  - `QTEST_MAIN(tst_QVariantAnimation)`
  - includes generated MOC file.

**Dependencies**
- Public: `QtCore/qvariantanimation.h`, `QTest`
- Private test helper: `QtTest/private/qpropertytesthelper_p.h`
- Qt types: `QEasingCurve`, `QVariant`, `QPoint`, `QProperty`, `Qt::makePropertyBinding`

**Integration role**
- Regression coverage for animation property API contracts:
  - default duration (`250`)
  - default easing (`Linear`)
  - negative duration rejection + warning text
  - keyframe storage/retrieval
  - typed interpolation for unsigned/signed ints and points
  - bindable property read/write behavior through Qt property system

**Risks**
- Warning assertion is string-exact:
  - `"QVariantAnimation::setDuration: cannot set a negative duration"`
  - message wording changes can break test without behavior regression.
- Floating-step loop in `keyValueAt`/`keyValues` uses `qreal r += 0.1`; potential precision edge sensitivity, though values are only stored/compared as generated.
- Depends on private helper API (`QTestPrivate::testReadWritePropertyBasics`), which may change across internal refactors.

**Study notes**
- Demonstrates practical use of `bindableDuration().setBinding(...)` with `QProperty`.
- Shows `QVariantAnimation` can be instantiated directly for interpolation tests when no subclass callback behavior is needed.
- Distinguishes behavior validation (value checks) from diagnostic validation (`ignoreMessage` for warning path).

