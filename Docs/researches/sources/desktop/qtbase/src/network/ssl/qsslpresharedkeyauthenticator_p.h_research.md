# Research: sources/desktop/qtbase/src/network/ssl/qsslpresharedkeyauthenticator_p.h

Source group: `group-014468-353ded29e8de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/network/ssl/qdtls.cpp`
- **Purpose:** Implements public DTLS APIs `QDtlsClientVerifier` (cookie anti-DoS check) and `QDtls` (UDP+DTLS handshake/encrypt/decrypt), plus extensive behavior docs.
- **Important symbols/config:** `QDtlsError`, `QDtls::HandshakeState`, `verifyClient()`, `doHandshake()/startHandshake()/continueHandshake()`, `setDtlsConfiguration()`, `setMtuHint()`, `ignoreVerificationErrors()/resumeHandshake()`.
- **Dependencies/integration:** Delegates almost all crypto/protocol work to backend interfaces (`QTlsPrivate::DtlsCookieVerifier`, `DtlsCryptograph`) created via `QSslSocketPrivate::tlsBackendInUse()`. Uses `QUdpSocket` supplied by caller.
- **Risks/study notes:** Strong input/state validation and error propagation; rejects broadcast/multicast peers. Backend absence is common failure mode. **Notable issue:** `QDtls::setCookieGeneratorParameters()` never returns backend result (always `false`), likely a logic bug.

### `sources/desktop/qtbase/src/network/ssl/qdtls.h`
- **Purpose:** Public DTLS API surface for QtNetwork.
- **Important symbols/config:** `QDtlsError` enum, `QDtlsClientVerifier::GeneratorParameters` (hash+secret), `QDtls` lifecycle methods and signals (`pskRequired`, `handshakeTimeout`).
- **Dependencies/integration:** Couples DTLS operations to `QUdpSocket`, `QSslConfiguration`, and generic SSL enums (`QSsl::SslProtocol`, `QSslSocket::SslMode`).
- **Risks/study notes:** API enforces pre-handshake configuration sequencing but relies on runtime backend capability.

### `sources/desktop/qtbase/src/network/ssl/qdtls_p.h`
- **Purpose:** Internal private storage for DTLS objects.
- **Important symbols/config:** `QDtlsClientVerifierPrivate::backend` and `QDtlsPrivate::backend` as `std::unique_ptr` to TLS backend abstractions.
- **Dependencies/integration:** Includes `qtlsbackend_p.h`; not stable API.
- **Risks/study notes:** Backend pointer lifetime governs DTLS feature availability; private header explicitly unstable across Qt versions.

### `sources/desktop/qtbase/src/network/ssl/qocsp_p.h`
- **Purpose:** Internal OCSP include shim/workaround for Windows/OpenSSL macro collisions.
- **Important symbols/config:** `QT_REQUIRE_CONFIG(ocsp)`, Win-specific `#undef X509_NAME/OCSP_REQUEST/OCSP_RESPONSE`, includes `<openssl/ocsp.h>`.
- **Dependencies/integration:** Bridges Qt OCSP code with OpenSSL headers safely on Win64.
- **Risks/study notes:** Platform-conditional macro hygiene is fragile; required to prevent namespace breakage.

### `sources/desktop/qtbase/src/network/ssl/qocspresponse.cpp`
- **Purpose:** Implements value object behavior for `QOcspResponse`.
- **Important symbols/config:** Accessors (`certificateStatus`, `revocationReason`, `responder`, `subject`), equality helper `isEqual`, `qHash`.
- **Dependencies/integration:** Uses shared private data (`QOcspResponsePrivate`) and certificate type (`QSslCertificate`).
- **Risks/study notes:** Pure data container; correctness depends on backend populating private fields during handshake.

### `sources/desktop/qtbase/src/network/ssl/qocspresponse.h`
- **Purpose:** Public OCSP response model API.
- **Important symbols/config:** `QOcspCertificateStatus`, `QOcspRevocationReason`, copy/move semantics, friend linkage to `TlsCryptographOpenSSL`.
- **Dependencies/integration:** Exposed through `QSslSocket` OCSP stapling APIs.
- **Risks/study notes:** Backend-specific production of values (not all TLS backends support OCSP equally).

### `sources/desktop/qtbase/src/network/ssl/qocspresponse_p.h`
- **Purpose:** Private data struct for `QOcspResponse`.
- **Important symbols/config:** Stores status/reason plus signer/subject certs; inline equality operator.
- **Dependencies/integration:** `QSharedData`-based implicit sharing.
- **Risks/study notes:** Simple POD-like private model; no parsing logic here.

### `sources/desktop/qtbase/src/network/ssl/qpassworddigestor.cpp`
- **Purpose:** Implements PBKDF1/PBKDF2 key derivation utilities under `QPasswordDigestor`.
- **Important symbols/config:** `deriveKeyPbkdf1`, `deriveKeyPbkdf2`; OpenSSL 3 fast path (`EVP_KDF PBKDF2`) behind `USING_OPENSSL30`; fallback pure Qt HMAC loop.
- **Dependencies/integration:** Uses `QCryptographicHash`, `QMessageAuthenticationCode`, endian helpers, optional OpenSSL 3 provider APIs.
- **Risks/study notes:** PBKDF1 intentionally legacy and constrained (MD5/SHA1, 8-byte salt). PBKDF2 enforces max length bounds; disables SP800-132 checks in OpenSSL path for compatibility, which can permit weaker parameter sets.

### `sources/desktop/qtbase/src/network/ssl/qpassworddigestor.h`
- **Purpose:** Public declarations for password/key derivation helpers.
- **Important symbols/config:** Exported functions for PBKDF1/PBKDF2 in `QPasswordDigestor` namespace.
- **Dependencies/integration:** Requires QtCore hash and byte array types.
- **Risks/study notes:** Minimal API; callers must choose safe iterations/salt sizes.

### `sources/desktop/qtbase/src/network/ssl/qssl.cpp`
- **Purpose:** Defines SSL logging category and documents shared `QSsl` namespace enums.
- **Important symbols/config:** `Q_LOGGING_CATEGORY(lcSsl, "qt.network.ssl")`; enum docs for protocol/options/alerts/backend capabilities.
- **Dependencies/integration:** Shared semantic layer for most SSL classes.
- **Risks/study notes:** Mostly documentation/metadata, but logging category is central for diagnostics.

### `sources/desktop/qtbase/src/network/ssl/qssl.h`
- **Purpose:** Public enum definitions in `QSsl` namespace.
- **Important symbols/config:** `SslProtocol`, `SslOption` flags, `AlertLevel/Type`, `ImplementedClass`, `SupportedFeature`, deprecation markers for old protocols.
- **Dependencies/integration:** Used throughout QtNetwork SSL configuration and runtime reporting.
- **Risks/study notes:** API compatibility-sensitive; deprecations guide migration to stronger protocol defaults.

### `sources/desktop/qtbase/src/network/ssl/qssl_p.h`
- **Purpose:** Private SSL internals.
- **Important symbols/config:** Declares `lcSsl` logging category and internal cipher enum `QTlsPrivate::Cipher`.
- **Dependencies/integration:** Used by private key/cert helpers and backend adapters.
- **Risks/study notes:** Internal-only contract; enum values must match backend crypto helper expectations.

### `sources/desktop/qtbase/src/network/ssl/qsslcertificate.cpp`
- **Purpose:** Implements `QSslCertificate` parsing, accessors, conversions, verification helpers, blacklist checks.
- **Important symbols/config:** Constructors from device/data, `fromPath/fromFile/fromData`, `verify`, `importPkcs12`, `isBlacklisted`, `subjectInfoToString`, debug stream.
- **Dependencies/integration:** Heavy reliance on `QTlsBackend` readers/verifiers and `QSslSocketPrivate` initialization.
- **Risks/study notes:** Behavior varies by backend support (PEM/DER readers, verifier, PKCS12). Includes static fraud blacklist (historical compromise list) that can age; path scanning logic is complex and regex-feature-dependent.

### `sources/desktop/qtbase/src/network/ssl/qsslcertificate.h`
- **Purpose:** Public certificate API and static loading/verification helpers.
- **Important symbols/config:** `SubjectInfo`, `PatternSyntax`, chain/cert info accessors, conversion to PEM/DER/text, verify/import APIs.
- **Dependencies/integration:** Core type across `QSslConfiguration`, `QSslError`, and socket handshake state.
- **Risks/study notes:** Many methods are backend-dependent at runtime; `digest()` default MD5 is legacy-friendly but not a security recommendation.

### `sources/desktop/qtbase/src/network/ssl/qsslcertificate_p.h`
- **Purpose:** Private storage and helpers for certificates.
- **Important symbols/config:** `backend` pointer to `QTlsPrivate::X509Certificate`, static blacklist and subject-attribute mapping helpers.
- **Dependencies/integration:** Internal bridge between public API and backend implementations.
- **Risks/study notes:** Private ABI only; backend object must be present for non-null behavior.

### `sources/desktop/qtbase/src/network/ssl/qsslcertificateextension.cpp`
- **Purpose:** Implements `QSslCertificateExtension` value-object accessors.
- **Important symbols/config:** `oid()`, `name()`, `value()`, `isCritical()`, `isSupported()`.
- **Dependencies/integration:** Data is filled by `QSslCertificatePrivate::extensions()`.
- **Risks/study notes:** Typed `QVariant` schema stability guaranteed only for “supported” extensions.

### `sources/desktop/qtbase/src/network/ssl/qsslcertificateextension.h`
- **Purpose:** Public wrapper type for X.509 extensions.
- **Important symbols/config:** Shared-data class with minimal immutable accessor-style API.
- **Dependencies/integration:** Returned by `QSslCertificate::extensions()`.
- **Risks/study notes:** Consumers must inspect `isSupported()` before assuming stable variant structure.

### `sources/desktop/qtbase/src/network/ssl/qsslcertificateextension_p.h`
- **Purpose:** Private shared payload for certificate extension objects.
- **Important symbols/config:** OID/name/value plus `critical`/`supported` flags.
- **Dependencies/integration:** Used internally by certificate parsing backends.
- **Risks/study notes:** No validation logic; integrity depends on backend parser.

### `sources/desktop/qtbase/src/network/ssl/qsslcipher.cpp`
- **Purpose:** Implements `QSslCipher` object and lookup constructors.
- **Important symbols/config:** Constructors by name/protocol, equality, property getters (`usedBits`, methods, protocol info).
- **Dependencies/integration:** Looks up against `QSslConfiguration::supportedCiphers()`.
- **Risks/study notes:** Constructor lookup is linear scan over supported ciphers; null object indicates unsupported cipher tuple.

### `sources/desktop/qtbase/src/network/ssl/qsslcipher.h`
- **Purpose:** Public cipher metadata API.
- **Important symbols/config:** Read-only cipher characteristics and comparison.
- **Dependencies/integration:** Embedded in `QSslConfiguration` and session state.
- **Risks/study notes:** Backed by private unique_ptr (not implicitly shared yet; Qt7 note).

### `sources/desktop/qtbase/src/network/ssl/qsslcipher_p.h`
- **Purpose:** Private struct storing cipher metadata.
- **Important symbols/config:** Fields for name, bits, KX/auth/enc methods, protocol string/type.
- **Dependencies/integration:** Populated by backend capability discovery.
- **Risks/study notes:** Default state is null cipher; warning says internal-only.

### `sources/desktop/qtbase/src/network/ssl/qsslconfiguration.cpp`
- **Purpose:** Implements central SSL/DTLS configuration and negotiated-state container.
- **Important symbols/config:** Default SSL options constant; setters/getters for protocol, certs, keys, ciphers, CA store, ALPN/NPN, OCSP, DTLS cookie, backend options, DH params, keying material, interrupt-on-error.
- **Dependencies/integration:** Core integration point for `QSslSocket`, `QDtls`, and backend capability checks via compile-time flags (`dtls`, `ocsp`, `openssl`).
- **Risks/study notes:** Many options are “set before handshake” only. Some APIs silently no-op/warn without OpenSSL/feature flags. Security-sensitive toggles (`missingCertIsFatal`, session persistence, backend config) can weaken guarantees if misused.

### `sources/desktop/qtbase/src/network/ssl/qsslconfiguration.h`
- **Purpose:** Public API declaration for SSL/DTLS configuration object.
- **Important symbols/config:** Rich setter/getter surface, static defaults, ALPN constants, keying-material APIs, DTLS/OCSP toggles.
- **Dependencies/integration:** Shared across Qt network TLS consumers.
- **Risks/study notes:** Large API surface with backend-dependent semantics; callers need ordering discipline (pre-handshake).

### `sources/desktop/qtbase/src/network/ssl/qsslconfiguration_p.h`
- **Purpose:** Private shared data backing `QSslConfiguration`.
- **Important symbols/config:** Stores all mutable config + negotiated state; compile-time feature-conditioned booleans (`dtlsCookieEnabled`, `ocspStaplingEnabled`, OpenSSL-only flags); default config static methods.
- **Dependencies/integration:** Used by `qsslsocket.cpp` and related backend setup code.
- **Risks/study notes:** Mixed “configuration” and “runtime state” in one struct; equality and null checks depend on many fields.

### `sources/desktop/qtbase/src/network/ssl/qssldiffiehellmanparameters.cpp`
- **Purpose:** Implements DH parameter wrapper with parsing/validation/error reporting.
- **Important symbols/config:** `defaultParameters()` embeds RFC3526 2048-bit MODP group (base64 DER); `fromEncoded()` PEM/DER loaders; `Error`/`errorString`.
- **Dependencies/integration:** Validation delegated to active TLS backend via `dhParametersFromDer/Pem`.
- **Risks/study notes:** Empty object disables DH negotiation when configured on server. Security depends on backend’s parameter safety checks.

### `sources/desktop/qtbase/src/network/ssl/qssldiffiehellmanparameters.h`
- **Purpose:** Public DH parameter API for server TLS config.
- **Important symbols/config:** `Error` enum, factory methods, validity/introspection, hashing/debug hooks.
- **Dependencies/integration:** Consumed by `QSslConfiguration::setDiffieHellmanParameters`.
- **Risks/study notes:** Callers must check `isValid()` after load; invalid input does not throw.

### `sources/desktop/qtbase/src/network/ssl/qssldiffiehellmanparameters_p.h`
- **Purpose:** Private payload for DH parameters.
- **Important symbols/config:** Holds parsed DER and parse error; init helpers for DER/PEM.
- **Dependencies/integration:** Backend-driven parsing.
- **Risks/study notes:** Internal-only; keeps canonical DER for equality/hash.

### `sources/desktop/qtbase/src/network/ssl/qsslellipticcurve.cpp`
- **Purpose:** Implements elliptic-curve identifier wrapper and name conversion.
- **Important symbols/config:** `fromShortName/fromLongName`, `shortName/longName`, `isTlsNamedCurve`.
- **Dependencies/integration:** Backend lookup via `QSslSocketPrivate::tlsBackendInUse()`.
- **Risks/study notes:** Name matching behavior depends on backend (OpenSSL noted case-sensitive).

### `sources/desktop/qtbase/src/network/ssl/qsslellipticcurve.h`
- **Purpose:** Public lightweight value type for EC curve selection.
- **Important symbols/config:** Integer `id`, validity check, constexpr equality/hash.
- **Dependencies/integration:** Used by `QSslConfiguration` curve preference APIs.
- **Risks/study notes:** Validity is backend-assigned id; non-portable curve availability.

### `sources/desktop/qtbase/src/network/ssl/qsslerror.cpp`
- **Purpose:** Implements `QSslError` container and localized error-string mapping.
- **Important symbols/config:** `SslError` enum-to-string switch including OCSP errors; equality, hash, debug.
- **Dependencies/integration:** Uses `QSslSocket::tr()` for messages; carries optional `QSslCertificate`.
- **Risks/study notes:** Error text quality/typos are user-visible (enum has `OcspSigRequred` typo preserved for ABI/API).

### `sources/desktop/qtbase/src/network/ssl/qsslerror.h`
- **Purpose:** Public SSL handshake error type declaration.
- **Important symbols/config:** `SslError` enum, value semantics, accessors, metatype declarations.
- **Dependencies/integration:** Emitted by SSL-related signals and verification flows.
- **Risks/study notes:** Enum includes legacy/backward-compat spellings; do not rely on text matching, use enum codes.

### `sources/desktop/qtbase/src/network/ssl/qsslkey.h`
- **Purpose:** Public API for SSL key import/export and metadata.
- **Important symbols/config:** Constructors from encoded bytes/device/native handle, `toPem/toDer`, `algorithm/type/length`, equality.
- **Dependencies/integration:** Used by `QSslConfiguration` and certificate/key pairing.
- **Risks/study notes:** `toDer(passPhrase)` passphrase argument is deprecated behavior-wise (DER not encrypted).

### `sources/desktop/qtbase/src/network/ssl/qsslkey_p.cpp`
- **Purpose:** Implements key operations with backend delegation.
- **Important symbols/config:** `QSslKeyPrivate` backend init/cleanup, decode PEM/DER paths, static encrypt/decrypt helpers using internal cipher enum, move/copy semantics.
- **Dependencies/integration:** Depends on active TLS backend (`createKey`) and `qssl_p.h` cipher enum.
- **Risks/study notes:** Opaque-key comparisons are handle-based; non-opaque compares DER bytes. Backend absence yields mostly null behavior.

### `sources/desktop/qtbase/src/network/ssl/qsslkey_p.h`
- **Purpose:** Private key wrapper declaration.
- **Important symbols/config:** `QSslKeyPrivate::backend`, static `encrypt/decrypt` helpers, `Cipher` alias.
- **Dependencies/integration:** Internal bridge to `QTlsPrivate::TlsKey`.
- **Risks/study notes:** Internal header name still includes `_OPENSSL_` legacy naming despite backend abstraction.

### `sources/desktop/qtbase/src/network/ssl/qsslkeyingmaterial.cpp`
- **Purpose:** Documentation + debug output for new `QSslKeyingMaterial` (TLS exporter support, Qt 6.12).
- **Important symbols/config:** Describes label/context/requested size/value semantics and integration with `QSslConfiguration`.
- **Dependencies/integration:** Friend linkage with OpenSSL cryptograph implementation for populating derived value.
- **Risks/study notes:** Security-sensitive feature; docs emphasize careful label/context design and secret handling. Minor doc typo in note (`are#`).

### `sources/desktop/qtbase/src/network/ssl/qsslkeyingmaterial.h`
- **Purpose:** Public value type for TLS exporter requests/results.
- **Important symbols/config:** `label()`, `context()`, `requestedSize()`, `value()`, `isValid()`, equality/hash.
- **Dependencies/integration:** Configured via `QSslConfiguration::setKeyingMaterial`, populated by backend after handshake.
- **Risks/study notes:** `value` participates in equality/hash, so pre/post-handshake objects may compare differently.

### `sources/desktop/qtbase/src/network/ssl/qsslpresharedkeyauthenticator.cpp`
- **Purpose:** Implements PSK authenticator data object used during PSK handshakes.
- **Important symbols/config:** Identity hint, identity, pre-shared key, max lengths, equality logic.
- **Dependencies/integration:** Filled/consumed in `QSslSocket::preSharedKeyAuthenticationRequired()` flow.
- **Risks/study notes:** Setters allow oversize values; transport truncates to backend-provided maxima, so caller must validate lengths explicitly.

### `sources/desktop/qtbase/src/network/ssl/qsslpresharedkeyauthenticator.h`
- **Purpose:** Public PSK authenticator API declaration.
- **Important symbols/config:** Accessors/mutators for identity and key, max-length queries, shared-data semantics.
- **Dependencies/integration:** Qt metatype-enabled for signal/slot transport.
- **Risks/study notes:** Requires SSL feature; practical support backend-dependent (docs mention OpenSSL focus).

### `sources/desktop/qtbase/src/network/ssl/qsslpresharedkeyauthenticator_p.h`
- **Purpose:** Private data for PSK authenticator.
- **Important symbols/config:** Stores hint, identity, key, and max lengths.
- **Dependencies/integration:** Internal shared-data backing for public class.
- **Risks/study notes:** No enforcement logic here; semantics enforced by handshake/backend code elsewhere.

