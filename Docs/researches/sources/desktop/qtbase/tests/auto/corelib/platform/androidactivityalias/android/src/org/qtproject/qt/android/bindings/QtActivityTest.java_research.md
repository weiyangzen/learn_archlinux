# Research: sources/desktop/qtbase/tests/auto/corelib/platform/androidactivityalias/android/src/org/qtproject/qt/android/bindings/QtActivityTest.java

Source group: `group-015325-5209fdba3e0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/androidactivityalias/android/src/org/qtproject/qt/android/bindings/QtActivityTest.java`

**Purpose**
- Test-specific Android `Activity` subclass for Qt’s Android activity-alias coverage.
- Ensures the activity can optionally self-terminate and always returns deterministic result data (`RESULT_OK` + launched component class name) for test assertions.

**Important symbols / configuration**
- `QtActivityTest extends org.qtproject.qt.android.bindings.QtActivity`
  - Hooks into Qt Android lifecycle while customizing finish/result behavior.
- `EXTRA_FINISH_IMMEDIATELY = "finish_immediately"`
  - Intent boolean flag; when `true`, activity calls `finish()` from lifecycle entry points.
- `EXTRA_ALIAS_COMPONENT = "alias_component"`
  - Result extra key containing `ComponentName.getClassName()` from the launch intent.
- `m_resultSet`
  - Guard to prevent duplicate `setResult(...)` on repeated `finish()` paths.
- Lifecycle overrides:
  - `onCreate(...)`: calls `onRetainNonConfigurationInstance()` (comment indicates avoiding native calls during `onDestroy()`), then conditional finish logic.
  - `onNewIntent(...)`: re-applies conditional finish logic for relaunch/new-intent paths.
  - `finish()`: sets test result once, then delegates to `super.finish()`.

**Dependencies**
- Android framework: `Activity`, `Intent`, `ComponentName`, `Bundle`.
- Qt Android binding base class: `org.qtproject.qt.android.bindings.QtActivity`.
- No meaningful use of `Log` despite import (currently unused).

**Integration role**
- Acts as instrumentation target in QtBase auto tests for Android activity alias behavior.
- Produces machine-checkable output (`alias_component`) so the test harness can verify which component/alias was actually resolved.
- Supports both cold-start and new-intent flows via shared `finishIfRequested(...)`.

**Risks / edge cases**
- Unused `android.util.Log` import may trigger style/lint warnings.
- `onRetainNonConfigurationInstance()` is invoked explicitly; this is atypical in normal app code, but likely intentional for this test’s lifecycle/native-interaction constraints.
- If launched without a component (`getIntent()==null` or no component), result omits `alias_component`; consumers must handle absence.
- Result code is always `RESULT_OK` once `finish()` runs, regardless of launch path.

**Study notes**
- Core test contract is encoded in intent extras and `finish()` override, not in complex UI/native behavior.
- The class is designed for predictability under lifecycle variability; `m_resultSet` is key for idempotent result reporting.
- For related files, look for manifest alias declarations and test-side intent construction/assertions using the two extra keys.

