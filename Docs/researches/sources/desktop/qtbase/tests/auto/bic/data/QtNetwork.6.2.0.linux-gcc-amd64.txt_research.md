# Research: sources/desktop/qtbase/tests/auto/bic/data/QtNetwork.6.2.0.linux-gcc-amd64.txt

Source group: `group-014890-59af7e192daf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtNetwork.6.2.0.linux-gcc-amd64.txt`

### Purpose
- Golden ABI snapshot for Qt 6.2.0 `QtNetwork` on `linux-gcc-amd64`, used by Qt’s BIC (binary compatibility) tests.
- Captures class layout facts (`size`, `align`, inheritance) plus virtual dispatch layout (`vtable`, `VTT`, construction vtables).

### Important symbols / configuration
- Configuration is encoded directly in filename: module `QtNetwork`, version `6.2.0`, platform/compiler `linux-gcc-amd64`.
- Core QtNetwork ABI surfaces present: `QNetworkAccessManager`, `QNetworkReply`, `QAbstractSocket`, `QTcpSocket`, `QSslSocket`, `QUdpSocket`, `QDnsLookup`, `QNetworkDiskCache`, `QNetworkCookieJar`, `QNetworkProxyFactory`, `QTcpServer`, `QLocalSocket`, `QLocalServer`.
- ABI-critical details shown for these types:
  - exact object size/alignment
  - inheritance chain and primary base selection
  - virtual method slot order/count in vtables (including pure virtual slots)
- File also includes many transitive ABI participants from QtCore and libstdc++ (`QObject`, model classes, exceptions, `std::filesystem`, threading/future types, etc.).

### Dependencies
- Depends on QtCore object model and meta-object system (`QObject`, `qt_metacall`, `QPrivateSignal` patterns).
- Depends on C++ runtime ABI (libstdc++ type system, exceptions, iostream/future/thread internals).
- Depends on glibc/pthread/system structs (`pthread_*`, `timespec`, locale/time/file structs), reflecting platform ABI exposure.

### Integration role
- Serves as baseline data consumed by Qt’s auto test machinery under `tests/auto/bic`.
- Test compares current built ABI dump against this reference to detect incompatible binary changes in exported or reachable types.

### Risks
- Very sensitive to compiler/libstdc++/platform drift; non-semantic environment changes can cause noisy diffs.
- Snapshot contains large transitive std/libc surface, which can obscure real QtNetwork regressions.
- Public API-safe source changes can still break ABI via vtable slot reorder, base-class change, or size/alignment change.
- Version-specific baseline (`6.2.0`) must stay matched to branch/toolchain expectations.

### Study notes
- Prioritize review of QtNetwork public classes and their vtables; ignore pointer addresses and dump-instance IDs.
- Treat `size`, `align`, base order, and virtual slot sequence as the key compatibility contract signals.
- When triaging diffs, separate Qt-owned changes from toolchain/runtime-induced changes before concluding regression.


