# Research: sources/desktop/qtbase/tests/manual/qnetworkreply/qnetworkreply.pro

Source group: `group-017244-1e4d195aa9c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/qnetworkreply/CMakeLists.txt`

**Purpose**
- Defines a manual test binary `tst_manual_qnetworkreply` for `QNetworkReply` behavior/perf scenarios.

**Important symbols/configuration**
- `if (NOT QT_FEATURE_private_tests) return()` gates build to private-test-enabled Qt builds only.
- `qt_internal_add_manual_test(...)` registers a manual (not regular auto-test) target.
- Sources: only `main.cpp`.
- Linked libs: `Qt::CorePrivate`, `Qt::Network`, `Qt::NetworkPrivate`, `Qt::Test`.

**Dependencies**
- Requires private Qt modules (`CorePrivate`, `NetworkPrivate`), so this is tied to Qt internal builds.

**Integration role**
- Build-system entrypoint for manual networking test coverage under `qtbase/tests/manual`.

**Risks**
- Private API linkage increases fragility across internal refactors.
- Not built in many configurations due `QT_FEATURE_private_tests` gate.

**Study notes**
- Treat this as internal/manual diagnostics infrastructure, not production-facing API usage guidance.

---

### FILE: `sources/desktop/qtbase/tests/manual/qnetworkreply/main.cpp`

**Purpose**
- Manual test/benchmark suite for `QNetworkReply` scenarios: bandwidth limiting behavior, SSL config propagation, multipart upload, proxy auth, HTTP auth, and a specific NPN regression case (`QTBUG-40714`).

**Important symbols/configuration**
- Class: `tst_qnetworkreply : QObject` with QtTest slots.
- Globals/macros:
- `QNetworkReply *reply` (file-global shared pointer used by helper/test slots).
- `BANDWIDTH_LIMIT_BYTES` = `1024*100`, `TIME_ESTIMATION_SECONDS` = `97`.
- Helper class `HttpReceiver`:
- Uses timer-driven `reply->read(...)` to enforce approximate read throughput.
- Validates measured bytes/sec within ±5%.
- Network test infra:
- `initTestCase()` checks `QtNetworkSettings::verifyTestNetworkSettings()` and skips if unavailable.
- Compile-time gating:
- SSL/internal checks via `QT_NO_SSL`, `QT_BUILD_INTERNAL`, OpenSSL feature/version macros.
- Env-configured tests:
- `QT_FACEBOOK_ACCESS_TOKEN` for `uploadToFacebook()`.
- `QT_PROXY_*` for `proxyAuthentication()`.
- `QT_AUTH_*` for `authentication()`.
- Uses `QTestEventLoop::instance().enterLoop(timeout)` extensively for async waits.

**Dependencies**
- Qt modules: Core, Test, Network (including private SSL internals when enabled).
- External services/endpoints: Qt test server, Google URLs, Facebook Graph API, `ossifrage.net`.
- Test assets: JPG files under `../../auto/network/access/qnetworkreply/`.
- `../../auto/network-settings.h` for test server naming/availability.

**Integration role**
- Manual validation harness for networking stack behavior that is environment-dependent, long-running, or unsuitable for deterministic CI.
- Complements automated tests by exercising real network/auth/proxy/SSL paths.

**Risks**
- Highly non-deterministic: depends on internet connectivity, third-party endpoints, credentials, and current remote behavior.
- Legacy/protocol drift risk: explicit TLS 1.0 setting and NPN-specific logic may age poorly.
- Global `reply` usage + async callbacks can be brittle/reentrancy-prone if test structure changes.
- `ignoreSslErrors()` in `limiting()` may mask certificate issues during manual runs.
- Facebook test likely to break due API/policy changes and credential lifecycle.

**Study notes**
- Read as historical/manual diagnostics, not as recommended modern API patterns.
- Focus on how QtTest orchestrates async network operations and skip conditions.
- For current protocol behavior, cross-check with newer ALPN/TLS-focused tests elsewhere.

---

### FILE: `sources/desktop/qtbase/tests/manual/qnetworkreply/qnetworkreply.pro`

**Purpose**
- qmake project definition for the same manual test app target.

**Important symbols/configuration**
- `TEMPLATE = app`, `TARGET = tst_manual_qnetworkreply`.
- Qt modules: removes GUI (`QT -= gui`), adds `core-private network network-private testlib`.
- Sources: `main.cpp`.

**Dependencies**
- qmake-based build path plus private Qt modules.

**Integration role**
- Legacy/parallel build-system entry (qmake) matching the CMake manual test target.

**Risks**
- Dual build metadata (`.pro` + CMake) can drift if not maintained together.
- Private module dependency inherits same internal-build constraints as CMake config.

**Study notes**
- Useful for understanding historical Qt build support; CMake is likely primary in modern flows.

