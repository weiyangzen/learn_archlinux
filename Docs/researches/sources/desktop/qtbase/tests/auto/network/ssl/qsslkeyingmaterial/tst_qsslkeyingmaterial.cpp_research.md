# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslkeyingmaterial/tst_qsslkeyingmaterial.cpp

Source group: `group-016404-2a37f39ae4da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkeyingmaterial/CMakeLists.txt`

**Purpose**
- Defines and wires the `tst_qsslkeyingmaterial` auto-test target in Qt’s test build system.
- Ensures test data (`certs/`) is bundled so runtime certificate/key loading works.

**Important symbols/configuration**
- Guard for standalone invocation:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- `qt_internal_add_test(tst_qsslkeyingmaterial ...)`:
  - `SOURCES`: `tst_qsslkeyingmaterial.cpp`
  - `LIBRARIES`: `Qt::Network`
  - `TESTDATA`: `certs`
  - `BUNDLE_ANDROID_OPENSSL_LIBS`: explicitly accounts for Android/OpenSSL runtime needs.

**Dependencies**
- Qt internal build macros (`qt_internal_add_test`).
- `Qt::Network` module.
- Test cert assets under `certs/`.

**Integration role**
- Connects this test into Qt’s auto-test pipeline and ensures platform packaging details (notably Android OpenSSL libs) are handled.

**Risks**
- If `certs` is missing/mispackaged, runtime TLS setup in test code will fail.
- Behavior depends on Qt internal CMake machinery; external/non-Qt build contexts rely on `Qt6BuildInternals`.

**Study notes**
- This file is minimal but critical for reproducibility of TLS test fixtures across build modes (in-tree vs standalone).


## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkeyingmaterial/tst_qsslkeyingmaterial.cpp`

**Purpose**
- Validates `QSslKeyingMaterial` object semantics and end-to-end TLS exporter behavior across client/server.
- Confirms negotiated keying material is populated after handshake and consistent between peers for matching requests.

**Important symbols/configuration**
- Test class: `tst_QSslKeyingMaterial`.
- Slots:
  - `construction()` (always built): constructor/validity/equality semantics.
  - `initTestCase()` and `exporterProducesSameMaterialOnBothSides()` behind `#if QT_CONFIG(ssl)`.
- TLS backend gate in `initTestCase()`:
  - Skips unless `QSslSocket::activeBackend() == "openssl"`.
- Test data resolution:
  - Uses `QFINDTESTDATA("certs")`, fallback to app dir, normalizes trailing `/`.
- `serverConfig()`:
  - Loads private key `certs/selfsigned-server.key` and cert `certs/selfsigned-server.crt`.
  - Applies to `QSslConfiguration`.

**Dependencies**
- Qt Test: `QTest`, `QSignalSpy`, `QTRY_VERIFY`, `QCOMPARE`.
- Qt Network SSL stack: `QSslConfiguration`, `QSslKeyingMaterial`, `QSslServer`, `QSslSocket`, `QSslKey`, certificates.
- Runtime cert files from `TESTDATA`.

**Integration role**
- Exercises the API contract of keying material extraction in a local loopback TLS session (`QSslServer` + `QSslSocket`).
- Acts as regression protection for:
  - pre-handshake empty `value()`
  - post-handshake derived bytes length correctness
  - lookup by `(label, size, optional context)`
  - equality/inequality behavior between different material requests.

**Risks**
- Backend-specific: explicitly skips non-OpenSSL backends, so coverage gap exists for other TLS plugins.
- `serverConfig()` does not assert key/cert loading success beyond `open()` and `certs.first()` usage; malformed/missing assets could produce brittle failures.
- Test ignores client SSL errors intentionally (`ignoreSslErrors()`), which is fine for self-signed test setup but masks certificate validation paths.
- Uses loopback timing with async waits; could be sensitive to platform/network test flakiness.

**Study notes**
- Key invariant demonstrated: identical request descriptors on both sides yield equal exported material after encryption is established.
- Distinct descriptors (`requestedSize` or `context`) must produce distinct values.
- `QSslConfiguration::keyingMaterial(...)` lookup returning empty for unknown label is explicitly verified.

