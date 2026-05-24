# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkcookiejar/tst_qnetworkcookiejar.cpp

Source group: `group-016341-78c1165d19fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkcookiejar/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qnetworkcookiejar` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qnetworkcookiejar`.
- **Dependencies:** None.
- **Integration role:** Keeps build artifacts out of source control for this specific auto-test target.
- **Risks:** Minimal; if binary name changes, ignore rule may become stale.
- **Study notes:** Confirms this directory is intended to build a standalone test executable.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkcookiejar/CMakeLists.txt`
- **Purpose:** Defines build wiring for the `tst_qnetworkcookiejar` Qt auto-test and its test data.
- **Important symbols/config:**
  - Standalone gate: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Test data list: `parser.json`, `testdata/publicsuffix/public_suffix_list.dafsa`.
  - Target: `qt_internal_add_test(tst_qnetworkcookiejar ...)`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Network`, `Qt::NetworkPrivate`.
- **Dependencies:** Qt internal test infrastructure (`Qt6BuildInternals`, `STANDALONE_TEST`) and private Qt modules.
- **Integration role:** Registers the executable and ensures RFC/public-suffix fixtures are available at runtime.
- **Risks:** Private-library linkage and bundled PSL data can break when Qt internals or data paths change.
- **Study notes:** `TESTDATA` is critical because `tst_qnetworkcookiejar.cpp` loads `parser.json` and public suffix data indirectly.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkcookiejar/parser.json`
- **Purpose:** Large table-driven fixture set for RFC6265-style cookie parsing/storage/sending behavior.
- **Important symbols/config:**
  - Per-case keys: `test`, `received`, `sent`, optional `sent-to`.
  - `test` names are semantic groups: `ATTRIBUTE*`, `CHARSET*`, `CHROMIUM*`, `COMMA*`, `DOMAIN*`, `MOZILLA*`, `NAME*`, `PATH*`, `VALUE*`, `ORDERING*`, etc.
  - Disabled cases are prefixed `DISABLED_` and skipped by test code.
- **Dependencies:** Consumed by `rfc6265_data()` in `tst_qnetworkcookiejar.cpp`.
- **Integration role:** Acts as the canonical behavior matrix for regression coverage across parser edge cases, domain/path matching, ordering, secure/max-age/expires semantics, and interoperability quirks.
- **Risks:**  
  - Fixture drift vs actual spec/browser behavior can produce misleading pass/fail signals.  
  - Order-sensitive expectations (`ORDERING*`, repeated-name cases) are fragile if implementation sorting changes.  
  - Disabled cases may hide known gaps for long periods.
- **Study notes:** `sent` asserts only name/value pairs (metadata intentionally not asserted in final compare path), so some attribute regressions may need dedicated assertions elsewhere.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkcookiejar/tst_qnetworkcookiejar.cpp`
- **Purpose:** End-to-end test suite for `QNetworkCookieJar` covering API basics, URL matching, security/domain/path rules, effective-TLD handling, and RFC6265 compatibility via JSON fixtures.
- **Important symbols/config:**
  - Test class: `tst_QNetworkCookieJar` with slots:
    - `initTestCase`, `getterSetter`, `setCookiesFromUrl_*`, `cookiesForUrl_*`, `rfc6265_*`.
    - Conditional private-API tests: `effectiveTLDs_*` behind `QT_BUILD_INTERNAL && QT_CONFIG(topleveldomain)`.
  - Helper class: `MyCookieJar` exposes protected `allCookies`/`setAllCookies` for direct state assertions.
  - `initTestCase()` sets `XDG_DATA_DIRS` to testdata location when public suffix system support is enabled.
  - `rfc6265_data()` loads `parser.json`, skips rows with `test` starting `disabled`.
- **Dependencies:**
  - Qt Test (`QTest`), Qt JSON APIs, Qt Network (`QNetworkCookieJar`, `QNetworkCookie`, `QNetworkRequest`).
  - Private header `private/qtldurl_p.h` for `qIsEffectiveTLD`.
  - Runtime fixture files from `TESTDATA`.
- **Integration role:** Primary regression net for cookie behavior in Qt Network; validates both low-level parsing (`QNetworkCookie::parseCookies`) and jar policy (`setCookiesFromUrl`, `cookiesForUrl`).
- **Risks:**
  - Conditional compilation means effective-TLD coverage may be absent in some build modes.
  - `initTestCase()` mutates process environment (`XDG_DATA_DIRS`), which can affect neighboring tests if process-shared.
  - `rfc6265()` compares outgoing cookies only by name/value, so metadata/order regressions beyond emitted header semantics may be under-detected.
- **Study notes:**
  - Good example of layered testing: synthetic row-based unit tests plus external JSON corpus.
  - Adding new interoperability cases is low-friction via `parser.json` without C++ changes.
  - Failure path in `rfc6265()` builds actual vs expected `Cookie` header strings, useful for debugging ordering/value mismatches quickly.

