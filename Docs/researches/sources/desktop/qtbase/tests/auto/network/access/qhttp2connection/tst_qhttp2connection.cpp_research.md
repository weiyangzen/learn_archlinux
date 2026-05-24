# Research: sources/desktop/qtbase/tests/auto/network/access/qhttp2connection/tst_qhttp2connection.cpp

Source group: `group-016332-9c31b555d76f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/network/access/qhttp2connection/CMakeLists.txt`

**Purpose**
- Defines the `tst_qhttp2connection` Qt auto-test target for HTTP/2 connection behavior in `QtNetwork`.

**Important symbols/configuration**
- Standalone gating:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps a standalone test project.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qhttp2connection ...)`.
  - Source: `tst_qhttp2connection.cpp`.
  - Links: `Qt::NetworkPrivate`, `Qt::Test`.

**Dependencies**
- Public test framework: `Qt::Test`.
- Private network internals: `Qt::NetworkPrivate` (implies white-box/private API testing).

**Integration role**
- Registers this test into Qt’s internal test pipeline; can run both in-tree and standalone-style environments.

**Risks**
- Tight coupling to private APIs (`Qt::NetworkPrivate`) can break on internal refactors even if public behavior is unchanged.
- Standalone/in-tree conditional setup can hide environment-specific failures if CI matrix is incomplete.

**Study notes**
- This file is minimal and intentionally delegates all protocol validation to the C++ test body.


## `sources/desktop/qtbase/tests/auto/network/access/qhttp2connection/tst_qhttp2connection.cpp`

**Purpose**
- White-box regression and protocol-compliance tests for `QHttp2Connection`/`QHttp2Stream`, including SETTINGS/PING/RST/WINDOW_UPDATE/CONTINUATION/GOAWAY flows and edge/error cases.

**Important symbols/configuration**
- Test class: `tst_QHttp2Connection` with broad slot coverage from construction to shutdown semantics.
- Test transport shim:
  - `IOBuffer : QIODevice` simulates two connected endpoints using paired `QBuffer`s.
  - `makeFakeConnectedSockets()` returns `(client, server)` in-memory duplex pair.
- Connection helpers:
  - `makeHttp2Connection(...)` chooses `createDirectConnection` vs `createDirectServerConnection`.
  - Explicitly wires `QIODevice::readyRead -> QHttp2Connection::handleReadyRead`.
  - `waitForSettingsExchange(...)` waits for both sides’ SETTINGS/ACK completion and `waitingForSettingsACK == false`.
- Header helper: `getRequiredHeaders()` provides minimal pseudo-headers for valid request creation.
- Manual frame crafting utilities in anonymous namespace:
  - `sendHEADERSFrame`, `sendDATAFrame`, `sendCONTINUATIONFrame`.
  - Uses `Http2::FrameWriter`, `HPack::Encoder`, `HPack::BitOStream`.

**Dependencies**
- Qt Test APIs: `QTest`, `QSignalSpy`, `QTRY_*`, `qWaitFor`.
- Qt private network internals:
  - `qhttp2connection_p.h`, `hpack_p.h`, `bitstreams_p.h`.
- Core types/utilities: `QBuffer`, `QIODevice`, `QRegularExpression`, `QThread`, endian helpers.

**Integration role**
- Acts as protocol-level guardrail for Qt HTTP/2 internals.
- Exercises both normal and malformed frame paths, plus multi-step GOAWAY behavior aligned with RFC 9113 semantics.
- Encodes known regression coverage (comments reference bugs like `QTBUG-141207`, `QTBUG-135800`).

**Risks**
- Heavy reliance on private/internal state and methods (`waitingForSettingsACK`, `frameWriter`, `m_goawayGraceTimer`, `createStreamInternal_impl`, direct `setState`) makes tests fragile to internal refactors.
- Timing-sensitive async waits (`wait`, `QTRY_COMPARE`, short deadlines like `50ms`, `100ms`) can be flaky under slow/loaded CI.
- Some tests intentionally bypass normal API guards by manually writing frames; useful for robustness, but harder to maintain.
- Macro `CREATE_CONNECTION` in `testCONTINUATIONFrame()` reduces duplication but obscures setup flow and scope boundaries.

**Study notes**
- Test suite organization maps well to protocol areas:
  - Lifecycle: `construct`, `constructStream`, `connectToServer`.
  - Negotiation/config: `testSETTINGSFrame`, `streamConfiguration`, `maxHeaderTableSize`.
  - Liveness/control: `testPING`, `WINDOW_UPDATE`.
  - Error handling: RST scenarios, bad frame sizes, malformed CONTINUATION sequences.
  - Shutdown correctness: `goaway`, `serverInitiatedGoaways`, `clientInitiatedGoaway`.
- Good file to study for expected internal semantics of Qt’s HTTP/2 engine, especially graceful shutdown and stream validity rules after GOAWAY/RST.

