# Research: sources/desktop/qtbase/src/plugins/tls/schannel/qtlsbackend_schannel_p.h

Source group: `group-014668-17ed78b1b377`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/tls/schannel/CMakeLists.txt`
- **Purpose:** Declares the Windows Schannel TLS backend plugin (`QSchannelBackendPlugin`) for Qt Network.
- **Important symbols/configuration:** `PLUGIN_TYPE tls`, `DEFAULT_IF WIN32`, `OUTPUT_NAME qschannelbackend`, strict/deprecation-related defines (`QT_ENABLE_STRICT_MODE_UP_TO`, `QT_NO_CAST_FROM_ASCII`).
- **Dependencies:** Links `Qt::NetworkPrivate` plus Windows crypto/security libs `crypt32`, `secur32`, `bcrypt`, `ncrypt`.
- **Integration role:** Build-time wiring that combines shared TLS/X509/key code with Schannel-specific implementations into Qt’s pluggable TLS backend system.
- **Risks:** Platform-locked to Windows; relies on private Qt APIs and OS crypto APIs, so ABI/API drift can break builds.
- **Study notes:** This file is the dependency map for the whole backend; useful first stop for understanding compilation units and required Win32 libraries.

## `sources/desktop/qtbase/src/plugins/tls/schannel/qtls_schannel.cpp`
- **Purpose:** Main Schannel backend implementation: backend metadata, cipher/protocol mapping, TLS handshake state machine, encryption/decryption I/O path, certificate verification, shutdown/renegotiation.
- **Important symbols/configuration:** `QSchannelBackend`, `TlsCryptographSchannel`, `SchannelCipherInfo`, `schannelCipherInfo` table, `supportsTls13()`, `toSchannelProtocol()`, `verifyCertContext()`, `cryptoSettingsForCiphers()`, `defaultCredsFlag()` (`QT_SCH_DEFAULT_CREDS` env gate), ALPN compile gate (`SUPPORTS_ALPN`).
- **Dependencies:** Qt private SSL/socket internals (`qsslsocket_p`, `qtlsbackend_p`), Windows SSPI/Schannel/CNG (`security.h`, `schnlsp.h`, `BCrypt*`, `NCrypt*`, `Cert*` APIs), shared ASN.1/PKCS helpers.
- **Integration role:** Runtime engine behind `QSslSocket` on Windows when Schannel backend is selected; bridges Qt abstractions to Win32 TLS context/credential APIs.
- **Risks:** Large security-critical surface; many platform/version branches and fallback defines for MinGW; manual error-path handling around partial/incomplete buffers; certificate validation policy nuances (root-on-demand, Netscape extension checks, hostname checks) can cause behavioral differences.
- **Study notes:** Read in this order: backend init methods, protocol/cipher conversion helpers, `TlsCryptographSchannel` state transitions (`InitializeHandshake -> PerformHandshake -> VerifyHandshake -> Done/Renegotiate`), then `verifyCertContext()` and `transmit()` for correctness/perf edge cases.

## `sources/desktop/qtbase/src/plugins/tls/schannel/qtls_schannel_p.h`
- **Purpose:** Private class contract for Schannel TLS cryptograph implementation.
- **Important symbols/configuration:** `TlsCryptographSchannel` overrides (`startClientEncryption`, `transmit`, `continueHandshake`, etc.), `SchannelState` enum, context/credential handles, intermediate buffer and certificate stores.
- **Dependencies:** Qt private socket/TLS classes, Win32 Schannel/SSPI types, internal smart-pointer wrappers from `qwincrypt_p.h`.
- **Integration role:** Defines the state and API surface used by Qt TLS backend machinery; implementation lives in `qtls_schannel.cpp`.
- **Risks:** Private header with no API stability; subtle lifecycle/state invariants (handle validity, shutdown/renegotiation flags) are easy to break.
- **Study notes:** Use as a map before reading `.cpp`; member fields make state-machine and resource ownership explicit.

## `sources/desktop/qtbase/src/plugins/tls/schannel/qtlsbackend_schannel_p.h`
- **Purpose:** Declares plugin backend class `QSchannelBackend` implementing `QTlsBackend`.
- **Important symbols/configuration:** `Q_PLUGIN_METADATA(IID QTlsBackend_iid)`, factory methods (`createKey`, `createCertificate`, `createTlsCryptograph`), backend capability queries, static init/cipher-reset hooks.
- **Dependencies:** Qt plugin/object system and private TLS backend interfaces.
- **Integration role:** Entry point that lets Qt discover and instantiate Schannel as a TLS provider.
- **Risks:** Private interface coupling to Qt internals; changes in `QTlsBackend` contract can require synchronized updates.
- **Study notes:** Pairs directly with top-level backend methods in `qtls_schannel.cpp`; small but central to plugin loading.

## `sources/desktop/qtbase/src/plugins/tls/schannel/qtlskey_schannel.cpp`
- **Purpose:** Implements symmetric encrypt/decrypt helpers for key handling via Windows CNG.
- **Important symbols/configuration:** `doCrypt()`, `getHandle()`, `generateSymmetricKey()`, cipher-to-`BCRYPT_*` mapping, CBC chaining mode setup, two-pass `BCryptEncrypt/Decrypt` sizing.
- **Dependencies:** `BCrypt*` APIs, Qt byte containers/utilities, Schannel logging category.
- **Integration role:** Backend-specific `TlsKeySchannel` primitive used by higher-level key/certificate flows.
- **Risks:** Limited cipher-mode assumptions (CBC-focused), error handling relies on runtime status codes; algorithm support depends on OS provider availability.
- **Study notes:** Straightforward utility file; validate supported cipher enum coverage when extending algorithms.

## `sources/desktop/qtbase/src/plugins/tls/schannel/qtlskey_schannel_p.h`
- **Purpose:** Private declaration of `TlsKeySchannel` inheriting `TlsKeyGeneric`.
- **Important symbols/configuration:** Overrides `encrypt()` and `decrypt()` only.
- **Dependencies:** Qt private TLS key abstraction.
- **Integration role:** Minimal adapter binding generic TLS key interface to Schannel/CNG implementation.
- **Risks:** Small surface, but backend behavior depends entirely on corresponding `.cpp` crypto semantics.
- **Study notes:** Mostly structural; details are in `qtlskey_schannel.cpp`.

## `sources/desktop/qtbase/src/plugins/tls/schannel/qx509_schannel.cpp`
- **Purpose:** Schannel-specific X509 backend logic, especially PKCS#12 import and certificate/context bridging.
- **Important symbols/configuration:** `X509CertificateSchannel::QSslCertificate_from_CERT_CONTEXT`, `importPkcs12()`, `publicKey()`, use of `PFXImportCertStore`, `NCryptExportKey`, `CryptEncodeObject`.
- **Dependencies:** Wincrypt/Ncrypt APIs, Qt certificate/key private APIs, system error reporting.
- **Integration role:** Converts between Windows certificate store/context objects and Qt `QSslCertificate`/`QSslKey`; supplies PKCS#12 reader used by backend.
- **Risks:** Sensitive key-material handling path; export-policy manipulation and RSA blob assumptions may limit algorithm compatibility or create security concerns if misused.
- **Study notes:** Focus on PKCS#12 flow: import store -> locate cert with private key -> export/encode key -> build Qt key/cert objects -> collect CA chain.

## `sources/desktop/qtbase/src/plugins/tls/schannel/qx509_schannel_p.h`
- **Purpose:** Private declaration of `X509CertificateSchannel` backend class.
- **Important symbols/configuration:** Overrides `publicKey()`, `handle()`, static helpers for `CERT_CONTEXT` conversion and PKCS#12 import, owned `certificateContext`.
- **Dependencies:** Generic X509 backend base + Wincrypt pointer wrappers.
- **Integration role:** Type-level glue exposing Schannel certificate capabilities to Qt TLS backend framework.
- **Risks:** Private, non-stable API; correctness depends on external Wincrypt context lifetime rules.
- **Study notes:** Read alongside `.cpp` to understand ownership model (`QPCCertContextPointer`) and conversion boundaries.

