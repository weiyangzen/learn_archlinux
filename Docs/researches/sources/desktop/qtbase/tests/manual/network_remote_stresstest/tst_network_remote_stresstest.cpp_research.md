# Research: sources/desktop/qtbase/tests/manual/network_remote_stresstest/tst_network_remote_stresstest.cpp

Source group: `group-017217-1e1362bd5666`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/network_remote_stresstest/CMakeLists.txt`
- Purpose: Defines a Qt manual test target `tst_network_remote_stresstest` and embeds `url-list.txt` as a Qt resource.
- Important symbols/config:
  - `qt_internal_add_manual_test(...)` builds the manual test binary from `tst_network_remote_stresstest.cpp`.
  - Links against `Qt::CorePrivate`, `Qt::Network`, `Qt::NetworkPrivate`, `Qt::Test` (private APIs are required by test code paths).
  - `qt_internal_add_resource(... "url-list" PREFIX "/" FILES url-list.txt)` exposes the list at `:/url-list.txt`.
- Dependencies: Qt internal CMake APIs and private Qt modules.
- Integration role: CMake-side build definition for Qt’s newer build system; mirrors the qmake `.pro` setup for compatibility.
- Risks:
  - Private module linkage ties test to internal Qt API stability.
  - Resource path mismatch would break runtime URL loading.
- Study notes: This file is the authoritative build path in modern Qt builds; compare with `.pro` for migration parity.

## `sources/desktop/qtbase/tests/manual/network_remote_stresstest/network_remote_stresstest.pro`
- Purpose: qmake project file for the same manual stress test binary.
- Important symbols/config:
  - `TARGET = tst_network_remote_stresstest`
  - `QT = core core-private network network-private testlib`
  - `SOURCES += tst_network_remote_stresstest.cpp`
  - `RESOURCES += url-list.qrc`
  - `LIBS += $$QMAKE_LIBS_NETWORK`
- Dependencies: qmake toolchain and Qt private/public modules.
- Integration role: Legacy/parallel build-system support for environments still using qmake.
- Risks:
  - Dual build definitions (`CMakeLists.txt` + `.pro`) can drift.
  - Reliance on private Qt modules can break across internal refactors.
- Study notes: Good place to verify feature parity when diagnosing build differences between qmake and CMake.

## `sources/desktop/qtbase/tests/manual/network_remote_stresstest/tst_network_remote_stresstest.cpp`
- Purpose: Manual network stress test exercising remote HTTP/HTTPS fetching through raw sockets and `QNetworkAccessManager` under sequential and parallel patterns.
- Important symbols/config:
  - Class `tst_NetworkRemoteStressTest` with test slots:
    - `blockingSequentialRemoteHosts()`
    - `sequentialRemoteHosts()`
    - `parallelRemoteHosts()`
    - `namRemoteGet()`
  - Data setup:
    - `initTestCase_data()` supplies URL lists (`httpUrls`, `httpsUrls`, `mixedUrls`) and `useSslSocket`.
    - `parallelRemoteHosts_data()` / `namRemoteGet_data()` vary concurrency up to `500`.
  - Runtime behavior:
    - Loads `:/url-list.txt`; duplicates `httpUrls` and `httpsUrls` once (`list << list`) to increase workload.
    - Uses `byteCounter` via `slotReadAll()` to measure transfer volume.
    - `STRESSDEBUG` env var enables per-iteration throughput logging.
  - Internal-only path:
    - `clearManager()` uses `QNetworkAccessManagerPrivate::*` cache clearing behind `QT_BUILD_INTERNAL`.
    - Non-internal builds skip `nam*` tests in `init()` via `QSKIP`.
  - TLS behavior:
    - Explicitly sets `QSsl::TlsV1_0` on `QSslSocket`.
    - Calls `ignoreSslErrors()` for both socket and NAM flows.
- Dependencies:
  - Qt Test, Core, Network, SSL classes, and optional Qt private headers.
  - Platform socket headers (`winsock2` on Windows; POSIX socket/select headers on Unix).
- Integration role: Manual (not unit-stable) stress harness for network stack behavior/perf against real internet endpoints.
- Risks:
  - External network dependency makes runs nondeterministic and flaky.
  - Many URLs are likely stale; failures may reflect endpoint drift, not Qt regressions.
  - Hardcoded TLS 1.0 is obsolete and may fail on modern servers.
  - `ignoreSslErrors()` weakens security semantics; acceptable for stress/manual but not functional trust checks.
  - Very high parallelism (`500`) can hit OS/network limits and trigger false negatives.
  - `nativeLookup` / `nativeSelect` appear unused in this file, suggesting dead code or legacy leftovers.
- Study notes:
  - Distinguish raw `QTcpSocket/QSslSocket` paths vs `QNetworkAccessManager` behavior when triaging issues.
  - Timeouts differ (`10s` socket loops, `30s` NAM batches), affecting perceived regressions.
  - Because it is `tests/manual`, treat output as diagnostic signal, not strict CI oracle.

## `sources/desktop/qtbase/tests/manual/network_remote_stresstest/url-list.qrc`
- Purpose: Qt resource collection exposing `url-list.txt` under root prefix.
- Important symbols/config:
  - `<qresource prefix="/">`
  - `<file>url-list.txt</file>`
- Dependencies: Qt resource compiler/resource system.
- Integration role: Enables runtime access via `QFile(":/url-list.txt")` in test constructor.
- Risks: Any rename/path mismatch breaks URL ingestion silently except for reduced test coverage.
- Study notes: Resource indirection avoids filesystem path assumptions during test execution.

## `sources/desktop/qtbase/tests/manual/network_remote_stresstest/url-list.txt`
- Purpose: Seed dataset of remote certificate/attachment URLs used as stress targets.
- Important symbols/config:
  - Mixed schemes: mostly `http`/`https`, at least one `ftp`.
  - Includes many CA/cert download endpoints and bugzilla attachments.
  - Duplicate entries exist (for example one `attachment.cgi?id=361508` appears twice).
- Dependencies: Public internet DNS/routing/server availability; remote hosts’ TLS policy compatibility.
- Integration role: Determines workload diversity and real-world endpoint variance for stress runs.
- Risks:
  - Link rot is expected (domains gone, moved, cert paths removed).
  - `ftp://` entries are ignored by current loader logic (only `http`/`https` are appended), reducing effective dataset.
  - Geographic/network filtering or corporate proxies can skew results.
- Study notes:
  - This file is the primary maintenance hotspot for keeping the stress test meaningful.
  - Updating to currently reachable HTTPS endpoints would improve signal and reduce environmental false failures.

