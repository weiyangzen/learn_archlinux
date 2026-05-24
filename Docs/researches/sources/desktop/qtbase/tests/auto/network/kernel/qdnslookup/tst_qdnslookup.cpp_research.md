# Research: sources/desktop/qtbase/tests/auto/network/kernel/qdnslookup/tst_qdnslookup.cpp

Source group: `group-016355-f72c7c5ee2fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/kernel/qdnslookup/BLACKLIST`
- **Purpose**: Declares platform-specific test exclusions for this test target.
- **Important config**: Marks test case `[lookupRoot]` as blacklisted on `linux` and `macos`, with reference `QTQAINFRA-7130`.
- **Dependencies**: Consumed by Qt test infrastructure (not by CMake/C++ directly).
- **Integration role**: Prevents known-flaky/known-broken `lookupRoot` execution on those OSes in CI/test runs.
- **Risks**: Hides regressions for root-NS lookup behavior on Linux/macOS while blacklist remains.
- **Study notes**: Track `QTQAINFRA-7130` lifecycle; removal criteria should be explicit to avoid permanent coverage loss.

### `sources/desktop/qtbase/tests/auto/network/kernel/qdnslookup/CMakeLists.txt`
- **Purpose**: Builds and links `tst_qdnslookup` auto-test.
- **Important symbols/configuration**:
  - Standalone-test bootstrap when not building inside full Qt tree (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `qt_internal_add_test(tst_qdnslookup ...)` with source `tst_qdnslookup.cpp`.
  - Links `Qt::Network` and `Qt::TestPrivate`.
  - On `WIN32`, additionally links `iphlpapi`.
- **Dependencies**: Qt internal test macros, Qt Network module, private Qt Test APIs, Windows IP helper library.
- **Integration role**: Defines how the DNS lookup behavioral test is compiled in both in-tree and standalone modes.
- **Risks**: Use of `Qt::TestPrivate` couples test to private API stability; Windows linkage assumptions may break with toolchain/env changes.
- **Study notes**: Useful example of Qt internal test target pattern with conditional standalone setup.

### `sources/desktop/qtbase/tests/auto/network/kernel/qdnslookup/tst_qdnslookup.cpp`
- **Purpose**: End-to-end behavioral test suite for `QDnsLookup`, covering lookup correctness, error handling, nameserver selection, DNS-over-TLS, reuse/abort flows, and property/binding behavior.
- **Important symbols/configuration**:
  - Class `tst_QDnsLookup` with helpers:
    - `domainName*` helpers to switch between normal and IDN test zones.
    - `lookupCommon(...)` central async execution + timeout handling + conditional skip on server-side failures.
    - `formatReply(...)` canonicalizes/sorts records into comparable strings.
  - Constants:
    - `Timeout = 15000`.
    - DNS packet template `preparedDnsQuery` and `HeaderSize` for server reachability probes.
  - Environment controls:
    - `QTEST_ENVIRONMENT=ci` forces stricter server expectations (`dnsServersMustWork`).
    - `QTEST_DNS_SERVER` overrides nameserver/port.
  - Data-driven cases in `lookup_data()` and `lookupNxDomain_data()` across A/AAAA/ANY/MX/NS/PTR/SRV/TLSA/TXT.
  - Protocol coverage: `QDnsLookup::Standard` and `QDnsLookup::DnsOverTls` via templated `setNameserver_data_helper`.
- **Dependencies**:
  - Qt modules: `QDnsLookup`, `QHostAddress`, event loop/test utilities, `QProperty`, optional `QUdpSocket`, `QSslSocket`, `QProcess`, `QNetworkProxyFactory`.
  - OS APIs/files:
    - Windows: `GetNetworkParams` (`iphlpapi`) for DNS server discovery.
    - Unix: parses `/etc/resolv.conf` and `/run/systemd/resolve/resolv.conf`.
  - External runtime tools/network:
    - `nslookup` process check in `initTestCase()`.
    - Reachability checks against public resolvers (Google/Cloudflare) for server candidate discovery.
- **Integration role**:
  - Validates `QDnsLookup` semantics expected by Qt Network consumers, including record ordering, protocol support behavior, and bindable property notifications.
  - Acts as a network-integrated test (not purely hermetic), with skip logic to reduce false negatives from broken DNS environments.
- **Risks**:
  - **Flakiness from external network dependence**: public resolvers, local DNS health, firewall/proxy behavior, UDP/TLS availability.
  - **Platform divergence**:
    - `lookupRoot()` skipped on Windows in-code and blacklisted on Linux/macOS externally.
    - Known expected failure on Windows 11 24H2 (`QTBUG-135599`) for NXDOMAIN path after first run.
    - Windows-specific TLSA skip in `lookup()`.
  - **Environment sensitivity**: relies on `nslookup` presence/behavior and system resolver config parsing.
- **Study notes**:
  - Good reference for Qt async-test pattern: signal-to-`QTestEventLoop` wiring plus timeout fallback.
  - Demonstrates robust skip strategy distinguishing product bugs vs infrastructure/network failures.
  - `bindingsAndProperties()` + `automatedBindings()` provide concrete examples of testing `QProperty` bindings and notify signals on Qt network objects.

