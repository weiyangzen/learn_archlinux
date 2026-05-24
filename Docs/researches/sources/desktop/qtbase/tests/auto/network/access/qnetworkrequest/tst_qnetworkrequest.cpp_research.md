# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkrequest/tst_qnetworkrequest.cpp

Source group: `group-016350-8fe4ca17ee04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/network/access/qnetworkrequest/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qnetworkrequest` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qnetworkrequest`.
- **Dependencies:** None (Git metadata only).
- **Integration role:** Keeps local/build artifacts out of version control for this specific auto-test target.
- **Risks:** If build output name changes, ignore rule may become stale and binaries could be accidentally tracked.
- **Study notes:** Confirm whether multi-config generators place binaries elsewhere; this ignore only covers one filename in current dir.

## `sources/desktop/qtbase/tests/auto/network/access/qnetworkrequest/CMakeLists.txt`
- **Purpose:** Defines build logic for the `tst_qnetworkrequest` Qt auto-test.
- **Important symbols/config:**
  - Conditional standalone setup when not building inside full Qt tree:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target declaration via `qt_internal_add_test(tst_qnetworkrequest ...)`.
  - Source: `tst_qnetworkrequest.cpp`.
  - Link dependency: `Qt::Network`.
- **Dependencies:** CMake >= 3.16 (standalone mode), Qt6 build internals, Qt Network module.
- **Integration role:** Hooks this test into Qt’s test infrastructure so it runs in both in-tree and standalone test workflows.
- **Risks:** Build behavior differs by `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`; misconfigured flags can hide missing standalone dependencies.
- **Study notes:** Cross-check sibling Qt network tests for consistent standalone guard patterns.

## `sources/desktop/qtbase/tests/auto/network/access/qnetworkrequest/tst_qnetworkrequest.cpp`
- **Purpose:** Comprehensive unit/data-driven tests for `QNetworkRequest` construction, header behavior, parsing, equality semantics, and newer header-container APIs.
- **Important symbols/config:**
  - Test class: `tst_QNetworkRequest` with QTest slots and `_data()` providers.
  - `Q_DECLARE_METATYPE(QNetworkRequest::KnownHeaders)` for data-driven enum transport.
  - Core coverage:
    - Construction and URL assignment (`ctor`, `setUrl`, `implicitDefaultCtor`).
    - Raw headers: case-insensitivity, null vs empty semantics, list dedup/order behavior (`setRawHeader`, `rawHeaderList`, `removeHeader`).
    - Cooked headers round-trip (`setHeader`) for `Content-Type`, `Content-Length`, `Location`, date headers, ETag/If-* match, cookies.
    - Raw parsing into cooked values (`rawHeaderParsing`) incl. RFC1123/RFC850/asctime date formats and invalid inputs.
    - Lifetime-tracked `originatingObject`.
    - `QHttpHeaders` API (`setHeaders`) including move-set overload behavior.
    - `operator==` matrix across mutable request state (URL, headers, peer verify name, attributes, priority, redirects, HTTP1/2 config, decompression threshold, transfer timeout).
  - Feature guards:
    - `#if QT_CONFIG(http)` around HTTP1/2 configuration tests.
    - `#if QT_CONFIG(timezone)` for named timezone conversion case.
    - `#if QT_CONFIG(http) || defined(Q_OS_WASM)` for transfer-timeout equality case.
- **Dependencies:** Qt Test (`QTest`), Qt Network (`QNetworkRequest`, `QNetworkCookie`, `QHttpHeaders`, optional `QHttp1Configuration`/`QHttp2Configuration`), Qt Core date/time/url types.
- **Integration role:** Regression safety net for request metadata encoding/parsing and equality semantics used by higher-level network access code paths.
- **Risks:**
  - Behavior is highly config-dependent; some equality and protocol config branches are untested on builds without `QT_CONFIG(http)`.
  - Date/time assertions depend on exact GMT normalization rules; implementation changes can break tests even if behavior is arguably compatible.
  - Raw/cooked header expectations lock in specific serialization details (e.g., cookie formatting separators/newlines).
- **Study notes:**
  - Compare against `QNetworkRequest` implementation to map each tested field to equality/hash/internal storage.
  - Review recent Qt bugs touching header parsing or HTTP config fields; this file likely encodes past regressions (e.g., timezone/GMT case).
  - If extending request state, update `operatorEqual_data()` to ensure new fields participate in equality semantics.

