# Research: sources/desktop/qtbase/tests/auto/other/qnetworkaccessmanager_and_qprogressdialog/tst_qnetworkaccessmanager_and_qprogressdialog.cpp

Source group: `group-016442-ebd586acea80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/other/qnetworkaccessmanager_and_qprogressdialog/BLACKLIST`

**Purpose**
- Declares expected test exclusions/failures for specific platforms/configurations.

**Important symbols / configuration**
- `[downloadCheck]` excludes or marks `downloadCheck` on `windows-10`.
- `[downloadCheck:with-zeroCopy]` excludes the data row `with-zeroCopy` on `windows`.

**Dependencies**
- Consumed by Qt test infrastructure (blacklist parser in test runner workflows).

**Integration role**
- Stabilizes CI by documenting known platform-specific issues for this test, especially around Windows and zero-copy variant behavior.

**Risks**
- Broad `windows` suppression for `with-zeroCopy` can hide regressions if not revisited.
- Drift risk: blacklist entries may outlive underlying bug fixes.

**Study notes**
- Track why `windows-10` vs `windows` scopes differ; that usually hints at OS-version-specific vs family-wide behavior.

---

### `sources/desktop/qtbase/tests/auto/other/qnetworkaccessmanager_and_qprogressdialog/CMakeLists.txt`

**Purpose**
- Defines build/test target `tst_qnetworkaccessmanager_and_qprogressdialog`.

**Important symbols / configuration**
- Standalone guard:
  - If not building inside Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), sets minimum CMake 3.16, project name, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
- `qt_internal_add_test(...)`:
  - Source: `tst_qnetworkaccessmanager_and_qprogressdialog.cpp`
  - Links: `Qt::Gui`, `Qt::Network`, `Qt::Widgets`
  - `QT_TEST_SERVER_LIST "apache2"` requires Apache-backed Qt test server fixture.

**Dependencies**
- Qt internal CMake API and test server framework.
- GUI + network modules because test mixes `QProgressDialog` and `QNetworkAccessManager`.

**Integration role**
- Wires this test into QtBase auto-test suite and ensures required network server setup.

**Risks**
- Internal API (`qt_internal_add_test`) is not external-stable; intended for Qt repo internals only.
- Test can fail/skips depending on server fixture availability.

**Study notes**
- `QT_TEST_SERVER_LIST` is key: this test is not purely local/offline and depends on network fixture determinism.

---

### `sources/desktop/qtbase/tests/auto/other/qnetworkaccessmanager_and_qprogressdialog/tst_qnetworkaccessmanager_and_qprogressdialog.cpp`

**Purpose**
- Regression-style test for signal ordering/interaction between `QNetworkAccessManager` downloads and modal `QProgressDialog`, specifically ensuring no `readyRead()` arrives after `finished()`.

**Important symbols / configuration**
- `tst_QNetworkAccessManager_And_QProgressDialog` test class:
  - `initTestCase()` validates network test server presence.
  - `downloadCheck_data()` provides `useZeroCopy` rows.
  - `downloadCheck()` runs event-loop assertions.
- `DownloadCheckWidget` helper:
  - State flags: `lateReadyRead`, `zeroCopy`.
  - UI/network members: `QProgressDialog progressDlg`, `QNetworkAccessManager netmanager`.
  - `go()` starts HTTP GET to `/qtest/bigfile`, connects `downloadProgress`, `readyRead`, `finished`, then `progressDlg.exec()`.
  - `finishedFromReply()` sets `lateReadyRead = false`, deletes reply, exits `QTestEventLoop`.
- Timing/assertion pattern in `downloadCheck()`:
  - Enter loop up to 10s waiting for `finished()`.
  - Enter loop 1s more to detect any late `readyRead()`.
  - Assert `lateReadyRead == false` at end.

**Dependencies**
- Qt Test (`qtest.h`, `QTestEventLoop`), Qt Widgets (`QProgressDialog`), Qt Network (`QNetworkAccessManager/Reply/Request`), Qt test network settings (`../../network-settings.h`), test HTTP server.

**Integration role**
- Guards event-order correctness under GUI modal loop + network IO, a fragile cross-module edge case.

**Risks**
- Likely bug in test setup: `request` with zero-copy attribute is created but not used in `netmanager.get(...)` (a second temporary `QNetworkRequest` is used instead). This can invalidate `with-zeroCopy` intent.
- Signal-order tests are timing-sensitive and platform-dependent (consistent with blacklist entries).
- Uses old SIGNAL/SLOT string syntax; weaker compile-time checking.

**Study notes**
- Core invariant: `finished()` must be terminal regarding data availability callbacks.
- `lateReadyRead` naming is subtle: it is set `true` on any `readyRead`, then reset `false` on `finished`; only a post-finish `readyRead` flips it back to `true`.
- Modal `progressDlg.exec()` introduces nested event loop behavior, which is exactly the stress condition being tested.

