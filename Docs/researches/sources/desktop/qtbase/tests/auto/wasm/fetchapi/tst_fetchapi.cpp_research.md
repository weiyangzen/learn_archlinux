# Research: sources/desktop/qtbase/tests/auto/wasm/fetchapi/tst_fetchapi.cpp

Source group: `group-016667-1455f6ecd254`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wasm/fetchapi/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_fetchapi` auto test for QtBase WASM fetch/network behavior.

**Important symbols / configuration**
- Standalone guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local project context and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- Test target:
  - `qt_internal_add_test(tst_fetchapi ...)`
  - Source: `tst_fetchapi.cpp`
  - Define: `QT_NO_FOREACH`
  - Link libs: `Qt::Core`, `Qt::Network`

**Dependencies**
- CMake >= 3.16 (only in standalone branch).
- Qt build internals module and Qt Core/Network modules.

**Integration role**
- Registers this test in Qt’s internal test framework so it can run both in-tree and standalone test modes.

**Risks / notes**
- Header comment says `tst_localfileapi Test` while target is `tst_fetchapi` (likely copy-paste drift, minor maintainability issue).
- No explicit WASM-only gating here; relies on directory/test selection context.

**Study notes**
- Good example of Qt test dual-mode setup (in-repo vs standalone).
- `QT_NO_FOREACH` indicates code style/perf policy enforcement in tests.

---

### FILE: `sources/desktop/qtbase/tests/auto/wasm/fetchapi/tst_fetchapi.cpp`

**Purpose**
- Validates that `QNetworkAccessManager::get()` succeeds for a local URL on:
  - Main thread
  - Background `QThread`
- Intended to exercise fetch/network behavior in WASM test context.

**Important symbols / behavior**
- `const QUrl URL("http://localhost:6931/test_batch.html")`: fixed test endpoint.
- `BackgroundThread : QThread`
  - `run()` creates thread-local `QNetworkAccessManager` + `QEventLoop`, sends request, waits for `finished`.
  - Stores `QNetworkReply *reply` publicly for post-run assertion.
- Test slots:
  - `sendRequestOnMainThread()`: blocks local loop until reply finishes; checks `NoError`.
  - `sendRequestOnBackgroundThread()`: starts thread, waits for thread `finished`, then checks `reply` and `NoError`.
- `QTEST_MAIN(tst_FetchApi)` integrates with Qt Test runner.

**Dependencies**
- Qt Test + Qt Core event/threading + Qt Network (`QNetworkAccessManager`, `QNetworkReply`, `QNetworkRequest`).
- External local HTTP server at `localhost:6931`.

**Integration role**
- Acts as a regression/smoke test for network request execution across thread contexts, likely relevant to WASM fetch API plumbing.

**Risks**
- Hardcoded server dependency (`localhost:6931`) can make test environment-fragile.
- No timeout in either wait loop (`loop.exec()`), so failures can hang.
- `BackgroundThread` allocated with `new` and never deleted in test (leak within test process).
- Assertions only check `NoError`; no response code/body validation.
- `#include <QScopedPointer>` appears unused.

**Study notes**
- Demonstrates thread-affinity-safe pattern: create `QNetworkAccessManager` inside `QThread::run()`.
- Useful reference for sync-style waiting in tests via local `QEventLoop`, but add timeouts for robustness.

