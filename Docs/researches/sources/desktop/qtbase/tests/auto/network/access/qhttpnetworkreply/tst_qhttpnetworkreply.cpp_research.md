# Research: sources/desktop/qtbase/tests/auto/network/access/qhttpnetworkreply/tst_qhttpnetworkreply.cpp

Source group: `group-016337-edff639d27b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/access/qhttpnetworkreply/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qhttpnetworkreply`.
- **Important symbols/config**: Single entry `tst_qhttpnetworkreply`.
- **Dependencies**: Build output naming from Qt test target.
- **Integration role**: Keeps generated local test artifact out of version control.
- **Risks**: Minimal; if binary name changes, ignore rule may become stale.
- **Study notes**: Cross-check target name in CMake (`qt_internal_add_test(tst_qhttpnetworkreply)`), which currently matches.

### `sources/desktop/qtbase/tests/auto/network/access/qhttpnetworkreply/CMakeLists.txt`
- **Purpose**: Defines and gates the `tst_qhttpnetworkreply` auto test build.
- **Important symbols/config**:
  - Standalone mode bootstrap when not building inside full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - Early return if `QT_FEATURE_private_tests` is disabled.
  - Test target via `qt_internal_add_test`.
  - Links private libs: `Qt::CorePrivate`, `Qt::NetworkPrivate`.
- **Dependencies**: CMake 3.16+, Qt internal build infra, private Qt modules.
- **Integration role**: Registers this test in Qt’s internal/private-test pipeline; not intended for public API-only environments.
- **Risks**: Private-library linkage makes it sensitive to internal refactors and unavailable in stripped/public-only builds.
- **Study notes**: The private-test feature gate is the key switch controlling whether this suite runs in a given CI/build flavor.

### `sources/desktop/qtbase/tests/auto/network/access/qhttpnetworkreply/tst_qhttpnetworkreply.cpp`
- **Purpose**: Validates HTTP header parsing and header-termination detection behavior of `QHttpNetworkReply`.
- **Important symbols/config**:
  - Test class: `tst_QHttpNetworkReply` with slots:
    - `parseHeader_data/parseHeader`
    - `parseHeaderVerification_data/parseHeaderVerification`
    - `parseEndOfHeader_data/parseEndOfHeader`
  - Core API under test: `QHttpNetworkReply::parseHeader`, `headerField`, `header`.
  - Limit constants: `HeaderConstants::MAX_HEADER_FIELD_SIZE`, `MAX_HEADER_FIELDS`, `MAX_TOTAL_HEADER_SIZE`.
  - Private access helper: `TestHeaderReply::replyPrivate()` exposes `QHttpNetworkReplyPrivate`.
  - Socket stub: `TestHeaderSocket` (inherits `QAbstractSocket`) to feed deterministic bytes into `readHeader`.
  - End-of-header coverage for separators: `\r\n\r\n`, `\r\n\n`, `\n\r\n`, `\n\n`.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QFETCH`, `QCOMPARE`, `QVERIFY`, `QTEST_MAIN`).
  - QtCore types (`QByteArray`, `QBuffer`, `QStringList`, `QByteArrayView`).
  - Private network header: `private/qhttpnetworkconnection_p.h`.
- **Integration role**: Acts as regression/safety net for parser correctness and bounds enforcement (field size/count/total size), including malformed header rejection paths.
- **Risks**:
  - Relies on private internals (`QHttpNetworkReplyPrivate`), so internal API churn can break tests.
  - `parseHeaderVerification` mostly checks `reply.header().size()` presence/absence rather than richer semantic state, so some subtle parse issues may not be detected.
  - Focus is ASCII-style header fixtures; non-typical encodings/edge cases are not covered here.
- **Study notes**:
  - For deeper understanding, inspect implementation of `QHttpNetworkReply::parseHeader` and `QHttpNetworkReplyPrivate::readHeader` where these limits/behaviors are enforced.
  - The test data captures expected folding/continuation behavior and duplicate-header merge behavior (e.g., `Vary` concatenation), which are key parser contracts.

