# Research: sources/desktop/qtbase/src/plugins/tls/certonly/qtlsbackend_cert.cpp

Source group: `group-014665-be1dd66915a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/tls/certonly/CMakeLists.txt`

- **Purpose**
  - Declares the `QTlsBackendCertOnlyPlugin` TLS backend plugin, intended as a minimal fallback backend focused on certificate handling only.

- **Important symbols / configuration**
  - `qt_internal_add_plugin(...)` with:
    - `OUTPUT_NAME qcertonlybackend`
    - `CLASS_NAME QTlsBackendCertOnly`
    - `PLUGIN_TYPE tls`
    - `DEFAULT_IF ...` selects this backend only when platform TLS backends are unavailable:
      - no SecureTransport
      - no OpenSSL (`QT_FEATURE_openssl` / `QT_FEATURE_openssl_linked`)
      - no Schannel
  - `SOURCES` mixes plugin-local sources with shared X509/ASN.1 parsing sources.
  - `LIBRARIES Qt::NetworkPrivate` indicates private Qt Network internals are required.
  - `DEFINES`:
    - `QT_ENABLE_STRICT_MODE_UP_TO=QT_VERSION_CHECK(6,11,0)`
    - `QT_NO_CAST_FROM_ASCII`

- **Dependencies**
  - Build-time dependency on Qt Network private APIs and shared certificate parsing implementation under `../shared/`.

- **Integration role**
  - Registers a TLS plugin module in Qt’s backend system, contributing certificate parsing capability when no real TLS transport backend is usable.

- **Risks**
  - Private API coupling (`Qt::NetworkPrivate`) can be version-fragile.
  - Fallback activation logic depends on feature flags; incorrect feature detection could select or skip this backend unexpectedly.

- **Study notes**
  - Useful entry point for understanding Qt’s plugin selection policy for TLS backends and how fallback behavior is encoded at CMake level.


### `sources/desktop/qtbase/src/plugins/tls/certonly/qtlsbackend_cert.cpp`

- **Purpose**
  - Implements `QTlsBackendCertOnly`, a backend that advertises only certificate-related functionality and no transport/security protocol support.

- **Important symbols / behavior**
  - `backendName()` returns `builtinBackendNames[nameIndexCertOnly]`.
  - `supportedProtocols()` returns empty list.
  - `supportedFeatures()` returns empty list.
  - `implementedClasses()` returns only `QSsl::ImplementedClass::Certificate`.
  - `createCertificate()` returns `new QTlsPrivate::X509CertificateGeneric`.
  - `X509PemReader()` / `X509DerReader()` return static reader functions from `X509CertificateGeneric`.
  - Includes generated MOC file: `moc_qtlsbackend_cert_p.cpp`.

- **Dependencies**
  - `qtlsbackend_cert_p.h` interface contract.
  - Shared certificate implementation: `../shared/qx509_generic_p.h`.
  - Qt SSL enums/types (`qssl.h`) and Qt container/types.

- **Integration role**
  - Runtime plugin behavior: participates in TLS backend registry but only services certificate parsing/representation paths.

- **Risks**
  - No protocol/features means misuse by callers expecting handshake/crypto capabilities could fail unless higher layers gate by `supported*()` checks.
  - Manual allocation in `createCertificate()` relies on correct ownership handling by caller/framework.

- **Study notes**
  - This file is intentionally minimal; it demonstrates how Qt uses capability reporting (`implementedClasses`, `supportedFeatures`) to constrain backend scope.


### `sources/desktop/qtbase/src/plugins/tls/certonly/qtlsbackend_cert_p.h`

- **Purpose**
  - Declares the private plugin class `QTlsBackendCertOnly` implementing the `QTlsBackend` interface.

- **Important symbols / configuration**
  - `class QTlsBackendCertOnly final : public QTlsBackend`
  - Qt plugin macros:
    - `Q_OBJECT`
    - `Q_PLUGIN_METADATA(IID QTlsBackend_iid)`
    - `Q_INTERFACES(QTlsBackend)`
  - Overrides declared for:
    - backend identity/capabilities (`backendName`, `supportedProtocols`, `supportedFeatures`, `implementedClasses`)
    - certificate factory/readers (`createCertificate`, `X509PemReader`, `X509DerReader`)
  - Header warning marks it as non-public/private API.

- **Dependencies**
  - Private headers:
    - `<QtNetwork/private/qtnetworkglobal_p.h>`
    - `<QtNetwork/private/qtlsbackend_p.h>`
  - Core global definitions via `<QtCore/qglobal.h>`.

- **Integration role**
  - Defines plugin metadata and vtable contract used by Qt’s plugin loader and TLS backend abstraction.

- **Risks**
  - Private header status implies no source/binary stability guarantees.
  - Tight coupling to `QTlsBackend` internal interface; upstream interface changes can break this class.

- **Study notes**
  - Key file for understanding plugin registration mechanics (`IID`, interface declaration) before diving into implementation details.

