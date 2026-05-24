# Research: sources/desktop/qtbase/tests/auto/bic/data/QtNetwork.6.0.0.linux-gcc-amd64.txt

Source group: `group-014888-e575341fceee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/bic/data/QtNetwork.6.0.0.linux-gcc-amd64.txt`

- **Purpose**
  - ABI baseline snapshot for Qt 6.0.0 `QtNetwork` on `linux-gcc-amd64`.
  - Records class layout metadata (`size`, `align`, inheritance) plus virtual table layouts (`_ZTV*`, VTTs), used for binary compatibility checks.

- **Important symbols / configuration captured**
  - **Core network ABI surface**: `QNetworkAccessManager`, `QNetworkReply`, `QNetworkRequest`, `QAbstractSocket`, `QTcpSocket`, `QSslSocket`, `QUdpSocket`, `QTcpServer`, `QLocalSocket`, `QLocalServer`, `QNetworkDiskCache`, `QNetworkCookieJar`.
  - **Virtual dispatch contracts**: exact vtable slot ordering for QObject-derived network types (e.g., `createRequest`, `connectToHost`, `readData`, SSL hooks).
  - **Data layout contracts**: fixed object sizes for public value/container types (`QHostAddress`, `QNetworkProxy`, `QNetworkCookie`, etc.).
  - **Build/ABI context**: GNU Itanium C++ ABI naming (`_ZTV...`), libstdc++ internals, glibc/pthread structs, indicating GCC+glibc toolchain assumptions.

- **Dependencies evident from snapshot**
  - Strong transitive dependency on `QtCore` object model (`QObject`, `QIODevice`, model/proxy classes, event system, threading primitives).
  - Standard library/runtime dependency footprint: `std::*` exception hierarchy, threading/future classes, locale/IO internals.
  - OS-level ABI coupling to glibc pthread/time/socket-adjacent structs.

- **Integration role in repository**
  - Test fixture input for `qtbase/tests/auto/bic` (binary compatibility tests).
  - Current build outputs are diffed against this file to detect ABI breaks in class memory layout or virtual interface shape.

- **Risks / caveats**
  - **Toolchain-sensitive**: GCC/libstdc++/glibc version drift can change non-Qt internals and create noise.
  - **Platform-specific**: baseline is Linux amd64 only; not portable to MSVC/Clang+libc++/other arch without separate baselines.
  - **Signal-to-noise**: very large transitive dump includes many non-network classes, making manual review error-prone.
  - **Scope limit**: captures binary shape, not behavioral/API semantic compatibility.

- **Study notes**
  - Prioritize reviewing ABI diffs for polymorphic network classes and their vtable slot order.
  - Treat size/alignment changes in QObject-derived or exported value types as high risk.
  - Ignore unrelated libstdc++ churn unless it impacts exported Qt type layouts/symbols.
  - Use automated diff tooling for this artifact; manual inspection should focus on changed QtNetwork symbols only.

