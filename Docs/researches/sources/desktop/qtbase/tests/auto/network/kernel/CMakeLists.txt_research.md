# Research: sources/desktop/qtbase/tests/auto/network/kernel/CMakeLists.txt

Source group: `group-016353-bf730f52fdf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/kernel/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for Qt `network/kernel` auto-tests. It conditionally includes per-component test subdirectories based on build features/platform flags, preventing unsupported tests from being built.

### Important Symbols / Configuration
- `QT_FEATURE_dnslookup` + (`QT_FEATURE_libresolv` or `WIN32`): gates DNS lookup tests.
  - Adds: `qdnslookup`, `qdnslookup_appless`
- `QT_FEATURE_networkinterface`: gates interface-related tests.
  - Adds: `qnetworkaddressentry`, `qnetworkinterface`
  - Nested: if `QT_FEATURE_networkproxy`, also `qnetworkproxyfactory`
- `QT_FEATURE_networkproxy`: adds `qnetworkproxy`
- `QT_FEATURE_udpsocket`: adds `qnetworkdatagram`
- Unconditional: `qhostaddress`
- `QT_FEATURE_private_tests AND NOT INTEGRITY`: adds `qhostinfo`
- `QT_FEATURE_private_tests`: adds `qauthenticator`, `qnetworkinformation`, `qnetworkinformation_appless`

### Dependencies
- Relies on Qt feature-detection variables set earlier in Qt’s configure/build system.
- Platform coupling via `WIN32` and `INTEGRITY` checks.
- Implicit dependency on each referenced subdirectory containing valid CMake test targets.

### Integration Role
Acts as a feature-aware test manifest node in QtBase’s test tree: it determines which kernel-network test suites participate in the current build, aligning CI/local test coverage with enabled Qt Network capabilities.

### Risks / Caveats
- Feature misconfiguration can silently skip expected tests (coverage gaps).
- Private-test gating (`QT_FEATURE_private_tests`) can hide regressions in non-private builds.
- Platform-specific guards (`WIN32`, `INTEGRITY`) may diverge behavior across CI environments.

### Study Notes
- To understand missing test targets, inspect resolved values of `QT_FEATURE_*` at configure time.
- `*_appless` suites suggest variants that avoid full application object dependencies; compare with non-appless counterparts for runtime assumptions.
- `qhostaddress` being unconditional indicates baseline kernel-network coverage regardless of optional features.

