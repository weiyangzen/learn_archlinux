# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkdiskcache/tst_qnetworkdiskcache.cpp

Source group: `group-016343-229728415f87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/network/access/qnetworkdiskcache/.gitignore)
- **Purpose:** Ignores the built test binary `tst_qnetworkdiskcache` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qnetworkdiskcache`.
- **Dependencies:** Build output naming from Qt test/CMake conventions.
- **Integration role:** Keeps repo clean during local/CI test builds.
- **Risks:** If binary name changes, ignore rule may become stale and artifacts could be committed accidentally.
- **Study notes:** Confirm generated binary name on each platform/toolchain; add platform-specific artifacts only if needed.

## FILE: [CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/network/access/qnetworkdiskcache/CMakeLists.txt)
- **Purpose:** Declares and wires the `tst_qnetworkdiskcache` autotest target.
- **Important symbols/config:**
  - Conditional standalone setup when not building inside full Qt (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qnetworkdiskcache ...)` with source `tst_qnetworkdiskcache.cpp`.
  - Links `Qt::Network`.
- **Dependencies:** Qt build internals + Qt Network module + Qt test infrastructure macros.
- **Integration role:** Standard QtBase autotest registration under `tests/auto/network/access`.
- **Risks:** Tight coupling to Qt internal CMake APIs; standalone/non-standalone path differences can break local builds if env vars/packages are misconfigured.
- **Study notes:** Useful entry point to understand how Qt dual-mode (in-tree vs standalone) test builds are handled.

## FILE: [tst_qnetworkdiskcache.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/network/access/qnetworkdiskcache/tst_qnetworkdiskcache.cpp)
- **Purpose:** Regression and behavioral test suite for `QNetworkDiskCache` (CRUD, metadata, expiry, serialization compatibility, crash regressions).
- **Important symbols/config:**
  - Macros: `EXAMPLE_URL`, `EXAMPLE_URL2`, `NUM_SUBDIRECTORIES` (expected cache layout count).
  - `SubQNetworkDiskCache`: exposes protected `fileMetaData()` / `expire()`, helper `setupWithOne()`, optional clear-on-destruction toggle.
  - `MiniHttpServer`: lightweight socket server for deterministic response/caching scenarios.
  - Key tests: `cacheSize`, `clear`, `data`, `metaData`, `remove`, `updateMetaData`, `fileMetaData`, `expire`, `oldCacheVersionFile`, `streamVersion`, `accessAfterRemove` (QTBUG-17400), `setCookieHeader` (QTBUG-41514), `crashWhenParentingCache`.
  - Serialization guard: `CACHE_FILE_VERSION = 9` with `static_assert` to force update on format changes.
  - `sync()` stress test exists but is disabled early (`return`), so concurrency path is currently not exercised.
- **Dependencies:**
  - Qt modules/classes: `QtNetwork`, `QNetworkDiskCache`, `QNetworkAccessManager`, `QNetworkReply`, `QNetworkCacheMetaData`, `QNetworkCookie`, `QTcpServer`, `QTcpSocket`.
  - Qt test infra: `QTest`, `QTestEventLoop`, data-driven test APIs.
  - Filesystem/time/random: `QTemporaryDir`, `QTemporaryFile`, `QDirIterator`, `QDataStream`, `QRandomGenerator`.
- **Integration role:** Guards network cache correctness and historic bug fixes inside QtBase’s network/access test matrix.
- **Risks:**
  - Timing/network sensitivity (`QTestEventLoop` timeouts, waits) can cause flakiness.
  - Assumptions like “port 4 unused” may fail in unusual environments.
  - File-count assertions (`NUM_SUBDIRECTORIES + N`) are implementation-coupled and may break on layout changes.
  - Disabled `sync()` means potential thread-safety regressions may go undetected by default CI.
- **Study notes:**
  - Good map of on-disk cache contract: metadata read/write, invalid-version cleanup, forward/backward stream version behavior.
  - Regression tests show lifecycle edge cases: deleting cache during active read, parented cache teardown, cookie propagation from cached headers.
  - If cache file format changes, update both version constant and handcrafted stream payload logic in `streamVersion()`.

