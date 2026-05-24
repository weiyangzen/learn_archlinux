# Research: sources/desktop/qtbase/tests/auto/network/kernel/qnetworkproxy/tst_qnetworkproxy.cpp

Source group: `group-016364-d493306f10e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/kernel/qnetworkproxy/.gitignore`
**Purpose**
- Ignores the built test executable `tst_qnetworkproxy` in this test directory.

**Important symbols/config**
- Single entry: `tst_qnetworkproxy`.

**Dependencies**
- No code/runtime dependency; this is Git hygiene for local/build artifacts.

**Integration role**
- Keeps repository clean during local or CI-adjacent builds by preventing accidental binary commits.

**Risks**
- If build output name changes, ignore rule may become stale and artifacts could be tracked.

**Study notes**
- Confirms expected test target binary name aligns with CMake target.


### `sources/desktop/qtbase/tests/auto/network/kernel/qnetworkproxy/CMakeLists.txt`
**Purpose**
- Defines and wires the `tst_qnetworkproxy` auto-test target for Qt Network proxy behavior.

**Important symbols/config**
- Standalone guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up minimal project and `Qt6BuildInternals` for standalone execution.
- Test target:
  - `qt_internal_add_test(tst_qnetworkproxy ...)`
  - Source: `tst_qnetworkproxy.cpp`
  - Link dependency: `Qt::Network`

**Dependencies**
- Build system: CMake >= 3.16 (standalone path).
- Qt internals module: `Qt6BuildInternals` with `STANDALONE_TEST`.
- Qt library: `Qt::Network`.

**Integration role**
- Hooks this test into Qt’s internal auto-test infrastructure and allows both in-tree and standalone test builds.

**Risks**
- Uses Qt-internal CMake API (`qt_internal_add_test`), so external consumers should not treat this as stable public build pattern.

**Study notes**
- Useful template for minimal Qt auto-test setup with dual-mode (in-tree/standalone) support.


### `sources/desktop/qtbase/tests/auto/network/kernel/qnetworkproxy/tst_qnetworkproxy.cpp`
**Purpose**
- Unit-tests core `QNetworkProxy` property behavior and capability semantics across proxy types.

**Important symbols/config**
- Test class: `tst_QNetworkProxy : QObject`.
- Slots/tests:
  - `getSetCheck()`: validates `setPort/port`, `setType/type`.
  - `capabilitiesPerType()`: validates capability flags by proxy type and behavior after manual capability override.
- Key enums/flags:
  - Types: `DefaultProxy`, `HttpProxy`, `Socks5Proxy`, `NoProxy`.
  - Capabilities: `TunnelingCapability`, `HostNameLookupCapability`, `UdpTunnelingCapability`.
- Qt test bootstrap: `QTEST_MAIN(tst_QNetworkProxy)` and MOC include.

**Dependencies**
- Qt Test (`QTest`, `QCOMPARE`, `QVERIFY`).
- Qt Core/Object system (`QObject`, MOC).
- Qt Network (`QNetworkProxy`).

**Integration role**
- Guards API-contract behavior for `QNetworkProxy` in Qt Network kernel tests, especially automatic capability defaults per type and “sticky” manual capability override.

**Risks**
- Assumes specific capability matrix per type; upstream behavior changes could fail tests even if intentional.
- `NoProxy` expectation still includes `UdpTunnelingCapability`; this is non-obvious and could be misread during refactors.
- Coverage is narrow (no auth fields, host/user/password, equality/serialization, platform-specific proxy resolution).

**Study notes**
- Crucial behavioral invariant: once `setCapabilities(...)` is called, later `setType(...)` should no longer auto-recompute capabilities.
- Test is deterministic and fast; good candidate as a baseline contract test before deeper proxy stack changes.

