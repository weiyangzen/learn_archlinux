# Research: sources/desktop/qtbase/tests/manual/network_stresstest/tst_network_stresstest.cpp

Source group: `group-017218-e30605ddf358`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/network_stresstest/CMakeLists.txt`
- **Purpose:** Defines the manual test target `tst_network_stresstest` in Qt’s CMake build and embeds test data as a resource.
- **Important symbols/config:**
  - `qt_internal_add_manual_test(...)` with sources `minihttpserver.*` and `tst_network_stresstest.cpp`.
  - Links private Qt modules: `Qt::CorePrivate`, `Qt::NetworkPrivate`, plus `Qt::Test`.
  - Resource `wwwfiles` with `PREFIX "/"` and file `qtest`.
- **Dependencies:** Qt internal build macros and private Qt libs; resource system.
- **Integration role:** Build-system entrypoint for this manual stress test in modern (CMake) Qt builds.
- **Risks:** Private module linkage can break with Qt internal API churn; resource list must match expected path `/qtest`.
- **Study notes:** Compare with `.pro` to track parity between qmake and CMake paths during migration/maintenance.

## `sources/desktop/qtbase/tests/manual/network_stresstest/minihttpserver.cpp`
- **Purpose:** Implements a lightweight in-process HTTP/1.1 server used by stress tests, serving resource-backed files over localhost.
- **Important symbols/config:**
  - `MiniHttpServer` (`QThread`): starts `QTcpServer` in thread, listens on `QHostAddress::LocalHost`, exposes chosen port.
  - Startup synchronization via `QSemaphore readyToGo`.
  - `MiniHttpServerConnection`: per-socket handler, parses simple `GET ... HTTP/1.1`, supports keep-alive/close semantics, streams file in chunks.
  - Timeout: 30s idle timer (`QTimer timeout`).
  - Response paths: `200` with `Content-Length`, `404`, `500`.
- **Dependencies:** `QTcpServer`, `QTcpSocket`, `QThread`, `QFile`, `QUrl`, Qt signals/slots.
- **Integration role:** Local deterministic HTTP endpoint for `/qtest/bigfile`-style throughput/connection tests without external server dependency.
- **Risks:**
  - Minimal parser assumes strict request format; malformed input may hit `memcmp` bounds if request line is shorter than expected.
  - HTTP behavior is intentionally narrow (GET-only, basic headers).
  - Uses direct signal/slot connections in threaded context; correctness depends on object thread affinity.
- **Study notes:** Good reference for Qt event-driven socket handling and manual pipelining behavior simulation.

## `sources/desktop/qtbase/tests/manual/network_stresstest/minihttpserver.h`
- **Purpose:** Declares the threaded mini HTTP server and per-connection handler classes used by stress tests.
- **Important symbols/config:**
  - `MiniHttpServer::port()` accessor for dynamically assigned localhost port.
  - Slots: `handleConnection`, `handleReadyRead`, `handleBytesWritten`, `handleDisconnected`, `handleTimeout`.
  - Connection state fields: `QFile source`, `QTimer timeout`, request `buffer`, `connectionClose`.
- **Dependencies:** QtCore threading/timer/file types and forward-declared QtNetwork socket/server classes.
- **Integration role:** Shared interface between test harness (`tst_network_stresstest.cpp`) and server implementation.
- **Risks:** Raw pointer members (`server`, `quitObject`, `readyToGo`) require lifecycle discipline; header exposes simple API but relies on implementation-side thread sequencing.
- **Study notes:** Small surface area; most behavior/risk is in `.cpp`.

## `sources/desktop/qtbase/tests/manual/network_stresstest/network_stresstest.pro`
- **Purpose:** qmake project definition for the same manual stress test target.
- **Important symbols/config:**
  - `TARGET = tst_network_stresstest`
  - `QT = core-private network-private testlib`
  - `RESOURCES += wwwfiles.qrc`
  - `QMAKE_RESOURCE_FLAGS += -no-compress`
- **Dependencies:** qmake build flow, private Qt modules, network libs (`$$QMAKE_LIBS_NETWORK`).
- **Integration role:** Legacy/parallel build config alongside CMake; keeps manual test buildable in qmake-based setups.
- **Risks:** Drift from CMake configuration; `-no-compress` affects resource footprint/perf assumptions.
- **Study notes:** Useful for spotting historical build expectations and resource packaging behavior.

## `sources/desktop/qtbase/tests/manual/network_stresstest/tst_network_stresstest.cpp`
- **Purpose:** Main manual stress-test suite for network stack behavior and throughput across native sockets, `QTcpSocket`, and `QNetworkAccessManager`.
- **Important symbols/config:**
  - Test class `tst_NetworkStressTest`; `AttemptCount = 100`.
  - Data setup includes localhost (mini server) and optional remote host via `QtNetworkSettings`.
  - `STRESSDEBUG` env var enables per-iteration throughput logs.
  - Test methods:
    - Native APIs: `nativeBlockingConnectDisconnect`, `nativeNonBlockingConnectDisconnect`.
    - Qt socket modes: blocking, pipelined, multiple requests, async connect/disconnect, parallel connections.
    - NAM tests: `namGet` with `HttpPipeliningAllowedAttribute`.
  - Internal-only cache reset in `clearManager()` guarded by `QT_BUILD_INTERNAL`.
- **Dependencies:** QtTest framework/event loop, QtNetwork (`QTcpSocket`, `QNetworkAccessManager`, `QNetworkReply`), platform socket APIs (`select`, `connect`, Winsock), local `MiniHttpServer`, test infra `network-settings.h`.
- **Integration role:** Exercises connection churn, parallelism, pipelining, and data transfer paths; serves as manual regression/perf probe for network layers.
- **Risks:**
  - Manual/perf-sensitive timing (`waitFor...`, custom loops, 10s/30s limits) can be flaky under load/CI variance.
  - Native lookup path uses `gethostbyname` (IPv4-only, legacy API).
  - Some paths are gated/skipped depending on internal build and network availability, reducing coverage in some environments.
  - Throughput metric includes protocol/header bytes and may vary by server behavior.
- **Study notes:** Central file for understanding test intent matrix (API style × concurrency × pipelining). Track skip conditions to interpret missing results.

## `sources/desktop/qtbase/tests/manual/network_stresstest/wwwfiles.qrc`
- **Purpose:** Declares embedded resource payload for the mini HTTP server.
- **Important symbols/config:** Resource prefix `/`; includes file `qtest` (served as `:/qtest` and requested as `/qtest/...` paths by tests).
- **Dependencies:** Qt RCC resource compilation; build scripts must include this `.qrc`.
- **Integration role:** Provides deterministic on-binary test content for localhost server responses.
- **Risks:** If `qtest` content/path changes, request paths in tests may no longer match expected payload structure (e.g., `/qtest/bigfile`).
- **Study notes:** Verify actual `qtest` resource contents when investigating byte-count or timeout anomalies.

