# Research: sources/desktop/qtbase/tests/auto/network/ssl/qocsp/CMakeLists.txt

Source group: `group-016390-ab548245fb0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/CMakeLists.txt`

**Purpose**
- Declares and configures the `tst_qocsp` auto-test target for Qt Network OCSP behavior.

**Important symbols/configuration**
- `qt_internal_add_test(tst_qocsp ...)` builds test from `tst_qocsp.cpp`.
- Links `Qt::Network` and `Qt::NetworkPrivate` (private API use is expected in this test).
- `BUNDLE_ANDROID_OPENSSL_LIBS` ensures OpenSSL libs are bundled for Android test runtime.
- `qt_internal_extend_target(... CONDITION QT_FEATURE_openssl_linked ...)` adds `WrapOpenSSL::WrapOpenSSL` only when OpenSSL is linked.

**Dependencies**
- Qt internal build macros (`qt_internal_add_test`, `qt_internal_extend_target`).
- Optional standalone test bootstrap via `Qt6BuildInternals` when not building inside full Qt tree.

**Integration role**
- Gates this test on OpenSSL-linked configurations and wires required libraries so OCSP/OpenSSL-specific logic in the test source can compile and run.

**Risks**
- Build/runtime mismatch if OpenSSL feature flags differ from expected environment.
- Reliance on private Qt APIs can break with internal refactors.

**Study notes**
- This file is minimal but critical for feature gating: it encodes that OCSP test coverage is OpenSSL-backend-oriented rather than backend-agnostic.

---

## `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/tst_qocsp.cpp`

**Purpose**
- End-to-end auto-test for OCSP stapling verification in `QSslSocket` using the OpenSSL backend, including valid and malformed/invalid response scenarios.

**Important symbols/configuration**
- Helpers/wrappers:
  - `X509Stack`: RAII wrapper over OpenSSL `STACK_OF(X509)` lifecycle.
  - `OcspTimeStamp`: builds `ASN1_TIME` windows (`thisUpdate`, `nextUpdate`).
  - `OcspResponder`: synthesizes OCSP DER responses with configurable response/cert status.
  - `OcspServer` (`QTcpServer` subclass): serves TLS and injects stapled OCSP via backend option `"Qt-OCSP-response"`.
- Test class `tst_QOcsp`:
  - `initTestCase()` hard-requires backend `openssl` and dynamic symbol resolution (`qt_auto_test_resolve_OpenSSL_symbols()`), then locates test certs.
  - `setupOcspClient()` enables OCSP stapling on client config and wires signals to `QTestEventLoop`.
  - Scenario tests: `connectSelfSigned`, `badStatus`, `multipleSingleResponses`, `malformedResponse`, `expiredResponse`, `noNextUpdate`, `wrongCertificateInResponse`, `untrustedResponder`.
- Assertions/macros:
  - `QCOMPARE_SINGLE_ERROR`, `QVERIFY_HANDSHAKE_WITHOUT_ERRORS`, certificate/key loading macros.

**Dependencies**
- Qt: `QTest`, `QTestEventLoop`, `QSslSocket`, `QSslConfiguration`, `QOcspResponse`, `QSslCertificate`, `QSslKey`, `QTcpServer`.
- Qt private/network internals: `qtnetworkglobal_p.h`, `../shared/qopenssl_symbols.h`.
- OpenSSL OCSP/X509/EVP APIs (through Qt-resolved symbol wrappers).

**Integration role**
- Exercises Qt Network’s OCSP parsing/validation path during TLS handshake, mapping protocol and trust failures to `QSslError` codes and confirming successful OCSP handling on good responses.

**Risks**
- Backend coupling: explicitly skips non-OpenSSL backends, so behavior parity elsewhere is untested here.
- Private/OpenSSL symbol indirection is brittle across OpenSSL/Qt internal changes.
- Timing-window tests (`beforeNow`/`afterNow`) may be sensitive to clock assumptions.
- Uses SHA-1 in `OCSP_CERTID`/signing path (`q_EVP_sha1()`), acceptable for test fixture realism but worth noting from modern crypto perspective.

**Study notes**
- Good reference for how Qt expects stapled OCSP response semantics:
  - exactly one relevant `SingleResponse`,
  - cert-id must match presented peer cert,
  - responder trust chain must validate,
  - `thisUpdate/nextUpdate` window enforcement,
  - absent `nextUpdate` is accepted (RFC2560 note in test).
- Also demonstrates extracting OCSP results via `QSslSocket::ocspResponses()` and handshake error inspection via `sslHandshakeErrors()`.

