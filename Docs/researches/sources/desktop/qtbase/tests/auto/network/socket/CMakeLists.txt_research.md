# Research: sources/desktop/qtbase/tests/auto/network/socket/CMakeLists.txt

Source group: `group-016367-58827bea543a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/socket/CMakeLists.txt`

**Purpose**
- Defines which socket-related Qt auto-test subdirectories are included in the build, gated by feature flags and platform constraints.

**Important Symbols / Configuration**
- `QT_FEATURE_private_tests`: enables private socket-engine tests:
  - `qhttpsocketengine`
  - `qtcpsocket`
  - `qsocks5socketengine`
  - `platformsocketengine`
- `QT_FEATURE_udpsocket`: enables `qudpsocket` tests.
- Always included: `qabstractsocket`.
- `QT_FEATURE_localserver AND NOT ANDROID`: enables `qlocalsocket` (`QTBUG-87387` note).
- `QT_FEATURE_networkinterface AND NOT ANDROID AND NOT OHOS`: enables `qtcpserver` (`QTBUG-87388` note).
- `QT_FEATURE_sctp`: enables `qsctpsocket` tests.

**Dependencies**
- Relies on CMake `add_subdirectory(...)` and Qt feature variables (`QT_FEATURE_*`) being defined upstream by Qt’s configure/build system.
- Platform conditions depend on CMake platform identifiers/macros (`ANDROID`, `OHOS`).

**Integration Role**
- Acts as a dispatcher for the socket test suite composition under `tests/auto/network/socket`.
- Ensures CI/builds only compile relevant tests for enabled features and supported platforms.

**Risks / Edge Cases**
- Misconfigured feature flags can silently exclude important coverage.
- Platform guards (`NOT ANDROID`, `NOT OHOS`) can hide regressions on excluded targets.
- Comments reference bug workarounds (`QTBUG-87387`, `QTBUG-87388`); future platform/feature changes may invalidate current gating logic.

**Study Notes**
- To understand effective test coverage, trace where each `QT_FEATURE_*` is set in Qt configuration.
- Cross-check excluded suites (`qlocalsocket`, `qtcpserver`) against current Android/OHOS support status and linked bug history.
- Use this file as the top-level map before diving into individual socket test directories.

