# Research: sources/desktop/qtbase/src/network/compat/removed_api.cpp

Source group: `group-014455-9f907e9a9fed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/network/compat/removed_api.cpp`

### Purpose
Compatibility shim unit for Qt Network removed APIs. It reintroduces selected old overloads/operators behind version-gated macros so older source code can still link/compile against newer Qt (6.7/6.8/6.12 removal windows).

### Important symbols / configuration
- `#define QT_NETWORK_BUILD_REMOVED_API`: enables building removed API implementations in this TU.
- `QT_NETWORK_REMOVED_SINCE(6, 7)`, `(6, 8)`, `(6, 12)`: compile-time gates by removal epoch.
- `QT_CONFIG(...)` feature gates:
  - `dnslookup` for `qdnslookup.h` inline API compatibility.
  - `ssl` for `QSslError` debug-stream operator.
  - `localserver` for `QLocalSocket` debug-stream operators.
- `QT_NO_DEBUG_STREAM`: disables all debug `operator<<` compatibility code.
- `QT_USE_NAMESPACE`: places definitions in Qt namespace context.

### Key compatibility implementations
- 6.7 block:
  - `QHostInfo::lookupHost(QString, QObject*, const char*)` forwards to const-receiver overload.
  - `QNetworkReply::rawHeader/hasRawHeader(QByteArray)` forward via `qToByteArrayViewIgnoringNull`.
  - `QNetworkRequest::rawHeader/hasRawHeader(QByteArray)` same forwarding.
  - `QNetworkCookie::parseCookies(QByteArray)` forwards to `QByteArrayView` overload.
- 6.8 block:
  - Includes headers with “inlined API” comments (`qdnslookup.h`, `qnetworkrequest.h`) to ensure removed inline symbols remain available.
  - Reintroduces `QDebug operator<<(QDebug, QSslError::SslError)` via `print(std::move(debug), error)`.
- 6.12 block:
  - Reintroduces debug streaming for:
    - `QAbstractSocket::SocketError`
    - `QAbstractSocket::SocketState`
    - `QLocalSocket::LocalSocketError`
    - `QLocalSocket::LocalSocketState`
  - Uses templated fallback form `operator<< <EnumType>(std::move(debug), value)`.

### Dependencies
- Core Qt Network headers: `qhostinfo.h`, `qnetworkreply.h`, `qnetworkrequest.h`, `qnetworkcookie.h`, `qsslerror.h`, `qabstractsocket.h`, `qlocalsocket.h`.
- Debug infrastructure: `qdebug.h`.
- Build-time feature macros from Qt configuration system (`QT_CONFIG`, `QT_NO_DEBUG_STREAM`).

### Integration role
Acts as a centralized removed-API bridge inside Qt Network’s `compat` layer. It minimizes ABI/source breakage by forwarding legacy signatures to current implementations and restoring removed debug-stream operators conditionally.

### Risks / maintenance concerns
- Macro/version drift: if removal/version macros or feature flags change, stale shims may silently stop compiling or become dead code.
- Overload forwarding correctness depends on target overload existence/signature stability (e.g., const receiver conversion and `QByteArrayView` utilities).
- Debug operator behavior may differ subtly from historic textual formatting if underlying `print`/templated streaming semantics evolve.
- Header include ordering/comments indicate expected alphabetical section growth; unmanaged additions could create maintenance inconsistency.

### Study notes
- This file is a pattern template for future removed API epochs: add new gated sections, include header, and provide forwarding wrappers.
- The “inlined API” include-only blocks are important: not all compatibility lives in explicit function bodies.
- Good entry point for understanding Qt’s source-compat strategy post-6.x API cleanup.

