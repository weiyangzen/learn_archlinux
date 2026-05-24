# Research: sources/desktop/qtbase/tests/manual/qdnslookup/CMakeLists.txt

Source group: `group-017230-505148d6195b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qdnslookup/CMakeLists.txt`
- **Purpose**: Registers a manual Qt test executable named `qdnslookup`.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(qdnslookup ...)`: marks this as a manually run test (not standard automated unit test).
  - `SOURCES main.cpp`: single source file.
  - `LIBRARIES Qt::Network`: links Qt Network module.
- **Dependencies**:
  - Qt build system internals (`qt_internal_add_manual_test`).
  - `Qt::Network` at link time.
- **Integration role**:
  - Build glue for the DNS lookup manual test app under QtBase test tree.
- **Risks / caveats**:
  - Uses internal Qt CMake API; portability outside Qt’s own build system is limited.
- **Study notes**:
  - Minimal wrapper: behavior and coverage are entirely in `main.cpp`.

### `sources/desktop/qtbase/tests/manual/qdnslookup/main.cpp`
- **Purpose**: CLI-style manual DNS query tool (dig-like output) to exercise `QDnsLookup`, including optional DNS-over-TLS path.
- **Important symbols/config**:
  - `typeFromString(QString)`: maps user query-type text to `QDnsLookup::Type` via `QMetaEnum`.
  - `enumToString(Enum)`: generic enum pretty-printer for logs/output.
  - `parseServerAddress(QString)`: parses `@server[:port]`, resolves hostnames via `QHostInfo::fromName`.
  - `printAnswers(...)` / `printResults(...)`: structured output for RR sets, status, timing, and server/protocol info.
  - CLI flags:
    - `@global-server`
    - `+tls` / `+notls`
    - `-h`
    - positional: `[domain] [query-type]`
  - Defaults:
    - domain: `qt-project.org`
    - type: `A`
  - Timeout guard:
    - `QTimer::singleShot(15s, [](){ qApp->exit(EXIT_FAILURE); });`
- **Dependencies**:
  - Qt Core: `QCoreApplication`, `QTimer`, `QElapsedTimer`, `QMetaEnum`, `QUrl`, string literals.
  - Qt Network: `QDnsLookup` and DNS RR record types, `QHostAddress`, `QHostInfo`.
  - Optional SSL (`QT_CONFIG(ssl)`): `QSslConfiguration`, `QSslCipher` for DoT session reporting.
  - C stdlib/stdio for exit codes and formatted output.
- **Integration role**:
  - Manual diagnostic harness for DNS resolution behavior and record parsing in Qt Network.
  - Useful for validating protocol selection (`Standard` vs `DnsOverTls`) and textual output of diverse RR types (`A/AAAA`, `MX`, `SRV`, `TXT`, `TLSA`, etc.).
- **Risks / caveats**:
  - `typeFromString` uses `Type(0)` as invalid sentinel; correctness depends on enum layout conventions.
  - `parseServerAddress` takes first resolved address only; no retry/selection strategy.
  - Blocking hostname resolution (`QHostInfo::fromName`) in setup path may add latency.
  - 15s hard timeout may fail on slow/filtered networks.
  - Manual test: output format can drift without automated assertion coverage.
- **Study notes**:
  - Good reference for Qt meta-enum reflection (`QMetaEnum`) and DNS RR API usage.
  - Demonstrates Qt event-loop-driven async lookup pattern (`finished` -> `quit` + timeout fallback).
  - TLS info printing is compile-time gated; behavior differs by Qt SSL configuration.

