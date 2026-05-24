# Research: sources/desktop/qtbase/tests/auto/corelib/io/qipaddress/tst_qipaddress.cpp

Source group: `group-015186-a9a72156ac65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qipaddress/CMakeLists.txt`

- **Purpose**: Declares and configures the `tst_qipaddress` Qt auto-test target for IP address parsing/formatting behavior.
- **Important symbols/configuration**:
  - `qt_internal_add_test(tst_qipaddress ...)` creates the test binary.
  - `SOURCES tst_qipaddress.cpp` binds the single test source.
  - `LIBRARIES Qt::CorePrivate` links private Qt Core internals, signaling coverage of non-public API (`qipaddress_p.h`).
  - Conditional standalone bootstrap:
    - If not building inside Qt (`NOT QT_BUILDING_QT`) and not standalone tests already configured, it sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- **Dependencies**:
  - Qt build internals package/component for standalone execution.
  - Qt private Core library target.
- **Integration role**:
  - Acts as the build-system bridge between Qt’s test harness and the IP utility tests.
  - Ensures the same test source can run both in-tree and in standalone test workflows.
- **Risks / maintenance concerns**:
  - Reliance on `Qt::CorePrivate` and internal macros can break with internal refactors.
  - Standalone/in-tree branch logic can drift if Qt test infra conventions change.
- **Study notes**:
  - This file is minimal by design; most behavior and coverage decisions live in `tst_qipaddress.cpp`.
  - Useful anchor for locating how Qt internal tests are wired for dual build modes.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qipaddress/tst_qipaddress.cpp`

- **Purpose**: Exhaustive data-driven tests for `QIPAddressUtils` IPv4/IPv6 parse and stringify routines, including legacy/edge textual forms and invalid inputs.
- **Important symbols/configuration**:
  - Test class: `tst_QIpAddress` with QtTest slots:
    - IPv4: `parseIp4*`, `invalidParseIp4*`, `ip4ToString*`
    - IPv6: `parseIp6*`, `invalidParseIp6*`, `ip6ToString*`
  - Internal API under test: `QtCore/private/qipaddress_p.h` (`QIPAddressUtils::parseIp4`, `parseIp6`, `toString`).
  - Helper type `Ip6` wraps 16-byte IPv6 storage and equality; registered with `Q_DECLARE_METATYPE` and `qRegisterMetaType`.
  - `QTest::toString(const Ip6&)` specialization improves row failure diagnostics.
  - Platform guards:
    - `__GLIBC__` and `AF_INET6` conditionally compare against libc reference implementations (`inet_aton`, `inet_pton`, `inet_ntoa`, `inet_ntop`).
    - Known divergence handling via `QEXPECT_FAIL` for Darwin and older glibc (<2.26).
- **Dependencies**:
  - QtTest framework (`QTest`, data tables, `QFETCH`, `QCOMPARE`, `QVERIFY`).
  - QtCore types (`QString`, private IP parsing utilities).
  - libc networking headers/functions when available.
- **Integration role**:
  - Validates Qt internal IP text/binary conversions against expected semantics and, where possible, against system libc behavior.
  - Protects behavior for unusual but accepted legacy IPv4 forms (octal, hex, shortened dotted forms).
  - Confirms IPv6 normalization/compression output (including embedded IPv4 rendering).
- **Risks / maintenance concerns**:
  - Strong coupling to private API means signature/behavior shifts in internals require synchronized test updates.
  - Cross-platform libc differences can cause flaky expectations if guards or version checks become stale.
  - Acceptance of legacy numeric IPv4 forms may conflict with stricter modern security expectations; tests currently lock in permissive behavior.
  - Data tables are extensive and manual; row-name/input mismatches can hide intent (example: row labeled `"1:::2:0:0:3"` actually validates canonicalization of `"1::2:0:0:3"` output).
- **Study notes**:
  - IPv4 coverage is broad on numeric base parsing and segment-count variants; useful for understanding Qt’s compatibility choices versus strict RFC-only parsing.
  - IPv6 coverage emphasizes `::` placement combinatorics, invalid colon patterns, and embedded IPv4 placement rules.
  - `parseIp6` return check (`== 0`) implies non-boolean status convention worth tracing in `qipaddress_p.h` implementation.
  - Good file to mine for regression test seeds when touching networking/text parsing internals.

