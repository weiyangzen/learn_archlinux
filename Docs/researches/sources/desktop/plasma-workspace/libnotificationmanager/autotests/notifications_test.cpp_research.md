# Research: sources/desktop/plasma-workspace/libnotificationmanager/autotests/notifications_test.cpp

Source group: `group-012659-ef3b824d81b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/libnotificationmanager/autotests/CMakeLists.txt`

- **Purpose**: Defines and registers the `libnotificationmanager` autotest executable.
- **Important symbols/configuration**:
  - `include(ECMMarkAsTest)`: pulls KDE ECM helper for marking tests.
  - `set(notifications_test_SRCS ...)`: test source list (`notifications_test.cpp`).
  - `add_executable(notification_test ...)`: builds the test binary.
  - `target_link_libraries(...)`: links `Qt::Test`, `Qt::Core`, and `PW::LibNotificationManager`.
  - `add_test(...)` + `ecm_mark_as_test(...)`: integrates with CTest and test metadata.
- **Dependencies**:
  - KDE ECM (`ECMMarkAsTest`)
  - Qt test/core modules
  - internal lib target `PW::LibNotificationManager`
- **Integration role**: Connects the unit/integration-style notification behavior checks into the workspace test pipeline.
- **Risks**:
  - If `PW::LibNotificationManager` target name changes, this test silently stops building until CMake failure is addressed.
  - Missing Qt GUI/runtime deps for image/parsing behavior could affect test stability depending on CI environment.
- **Study notes**:
  - This file is minimal and stable; most behavior/risk lives in `notifications_test.cpp`.

---

### `sources/desktop/plasma-workspace/libnotificationmanager/autotests/notifications_test.cpp`

- **Purpose**: Verifies notification body sanitization/parsing and model row-removal compression behavior in `libnotificationmanager`.
- **Important symbols/configuration**:
  - `NotificationTest` (`QObject` + `Q_OBJECT`) with slots:
    - `initTestCase()`: creates a real local image in `QTemporaryDir` for `<img src=...>` tests.
    - `parse_data()` / `parse()`: table-driven input/output validation for `Notification::setBody()` -> `Notification::body()`.
    - `compressNotificationRemoval()`: validates batched `rowsRemoved` emissions and no-op removal behavior in `NotificationsModel`.
  - `QTEST_MAIN(NotificationManager::NotificationTest)`: standalone Qt test runner entry.
  - `QSignalSpy` on `QAbstractItemModel::rowsRemoved` to inspect removal emission patterns.
- **Dependencies**:
  - Qt: `QObject`, `QTest`, `QSignalSpy`, `QPixmap`, model-test utilities.
  - Project headers: `notification.h`, `notificationsmodel.h`, `server.h`.
- **Integration role**:
  - Acts as contract tests for:
    - HTML/body normalization and sanitization boundaries (allowed tags, whitespace/newline canonicalization, entity handling, image URL filtering).
    - Notifications model consistency when multiple removals are compressed into ranges.
- **Risks**:
  - **Parser-coupled expectations**: Several expected strings rely on `QTextHtmlParser` quirks (explicitly noted in comments), so Qt parser behavior changes may break tests without product regressions.
  - **Environment sensitivity**: `QPixmap` usage may require GUI-capable test setup/plugins in some CI setups.
  - **Asynchronous timing fragility**: `QTRY_COMPARE` loops can become flaky if model signal delivery changes timing under load.
  - **Coverage gaps**: Remote image stripping is tested for specific malformed forms, but broader URL schemes/content-security edge cases are not shown here.
- **Study notes**:
  - Output expectation wraps body as XML/HTML envelope (`<?xml...><html>...`), so callers rely on canonical serialized form, not just semantic text.
  - Removal test intentionally avoids asserting exact removal order; it checks total removed rows and final row count, preserving flexibility for internal implementation changes.

