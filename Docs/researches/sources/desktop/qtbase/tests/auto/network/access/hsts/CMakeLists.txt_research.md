# Research: sources/desktop/qtbase/tests/auto/network/access/hsts/CMakeLists.txt

Source group: `group-016324-a539379da246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/hsts/CMakeLists.txt`

- **Purpose**: Declares the `tst_qhsts` autotest target for Qt Network HSTS behavior.
- **Important configuration**:  
  - Conditionally bootstraps standalone test mode when not building inside full Qt (`QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`).  
  - Uses `qt_internal_add_test(tst_qhsts ...)` with source `tst_qhsts.cpp`.
  - Links `Qt::CorePrivate`, `Qt::Network`, `Qt::NetworkPrivate`, indicating use of private network internals.
- **Dependencies**: Qt6 build internals (`STANDALONE_TEST` component) plus private Qt modules.
- **Integration role**: Registers this test in Qt’s auto-test suite under network/access/hsts, validating internal HSTS cache/parser/store logic during CI.
- **Risks / notes**: Private-module linkage means API churn in Qt internals can break test compilation; expected for internal tests.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/hsts/tst_qhsts.cpp`

- **Purpose**: End-to-end unit tests for internal HSTS components: host-known checks, inheritance/override rules, expiration behavior, STS header parsing, and persistent store round-trips.
- **Important symbols**:  
  - `tst_QHsts` test class with slots:
    - `testSingleKnownHost_data()` / `testSingleKnownHost()`
    - `testMultilpeKnownHosts()` (name typo kept as-is in source)
    - `testPolicyExpiration()`
    - `testSTSHeaderParser()`
    - `testStore()`
  - Core internals under test:
    - `QHstsCache` (`updateKnownHost`, `isKnownHost`, `clear`, `setStore`)
    - `QHstsHeaderParser` (`parse`, `includeSubDomains`, `expirationDate`)
    - `QHstsStore` (filesystem-backed persistence)
- **Dependencies**:  
  - Qt Test (`QTest`, `QVERIFY`, `QCOMPARE`, `QFETCH`, `QTest::newRow`, `QTEST_MAIN`)  
  - Qt Core types (`QDateTime`, `QTemporaryDir`, `QUrl`)  
  - Qt Network headers (`QHttpHeaders`) and private HSTS headers (`qhsts_p.h`, `qhstsstore_p.h`)
- **Integration role**: Guards correctness of HSTS policy evaluation and parsing semantics that feed secure transport upgrade decisions in Qt Network.
- **Behavior covered**:  
  - Subdomain inclusion/exclusion semantics and superdomain vs sibling policy boundaries.
  - Expired/invalid policy handling and IP-address host rejection cases.
  - Time-based expiration with short waits (`qWait`) and conditional assertions around clock progression.
  - STS parser robustness: case-insensitive directives, unknown-directive tolerance, invalid syntax rejection, quoted values, first-valid-header selection among multiples, `max-age=0` expiry.
  - Persistence lifecycle across cache/store re-instantiation using temp directory.
- **Risks / study notes**:  
  - Timing-sensitive checks (`qWait(50ms)`) can be flaky under slow/loaded CI; mitigated partially by guarded time comparisons.
  - Tests rely on private APIs, so refactors in HSTS internals may require coordinated test updates.
  - Header parsing tests encode many edge cases; useful as executable grammar/spec reference for Qt’s STS interpretation.

