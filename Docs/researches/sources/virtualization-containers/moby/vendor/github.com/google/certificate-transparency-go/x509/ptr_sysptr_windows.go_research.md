# Research: sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/ptr_sysptr_windows.go

Source group: `group-033423-9b2caf88f944`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/README.md`
- **Purpose:** warns this package is a fork of Go `crypto/x509`.
- **Important symbols/config:** no code; maintenance warning is the key policy.
- **Dependencies:** references upstream Go source.
- **Integration role:** governance note for all files in this directory.
- **Risks / study notes:** local edits increase divergence and rebase cost against upstream security fixes.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/cert_pool.go`
- **Purpose:** implements `CertPool` storage/indexing and PEM append logic.
- **Important symbols/config:** `CertPool{bySubjectKeyId, byName, certs}`, `SystemCertPool`, `AddCert`, `AppendCertsFromPEM`, `findPotentialParents`.
- **Dependencies:** `ParseCertificate`, `IsFatal`, `loadSystemRoots`, `systemRootsPool`, `pem.Decode`.
- **Integration role:** core trust-anchor/intermediate container used by chain building in `verify.go`.
- **Risks / study notes:** dedupe is O(k) per subject bucket; `SystemCertPool` intentionally unsupported on Windows in this fork; non-fatal parse errors are skipped in PEM import.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/curves.go`
- **Purpose:** adds unsupported EC curve support (notably secp192r1/P-192).
- **Important symbols/config:** `secp192r1()`, lazy init via `sync.Once`.
- **Dependencies:** `crypto/elliptic`, `math/big`.
- **Integration role:** used by key/cert parsing when curve OID is P-192.
- **Risks / study notes:** P-192 is cryptographically weak; elsewhere code flags it as insecure via non-fatal error but still parses.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/error.go`
- **Purpose:** structured error model for certificate/CRL parsing and reporting.
- **Important symbols/config:** `Error`, `Errors`, `ErrCategory`, `VerboseError`, `FirstFatal`, `Filter`, `ErrorFilter`.
- **Dependencies:** `NewError` from `errors.go`.
- **Integration role:** CRL parser (`revoked.go`) returns rich fatal/non-fatal details with IDs/categories/spec refs.
- **Risks / study notes:** `Errors.Filter` appears buggy (`break eloop`) and may stop processing all later errors after first filtered match; likely intended `continue`.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/errors.go`
- **Purpose:** defines stable `ErrorID` catalog and templates for CRL-related errors.
- **Important symbols/config:** `Err*` constants, `errorInfo`, `idToError`, `NewError`.
- **Dependencies:** consumed by `error.go`/`revoked.go`.
- **Integration role:** centralized mapping from parser failures to stable IDs/messages/spec references.
- **Risks / study notes:** comment correctly mandates append-only IDs to preserve external filtering compatibility.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/names.go`
- **Purpose:** parses RFC5280 `GeneralNames` / `GeneralName` structures.
- **Important symbols/config:** tag constants, `GeneralNames`, `parseGeneralNames`, `parseGeneralName`, `OtherName`.
- **Dependencies:** local `asn1`, local `pkix`, `net`.
- **Integration role:** reused for SAN-like parsing in CRL issuer/IDP and other extensions.
- **Risks / study notes:** strict unknown-tag rejection; IP parsing behavior differs with `withMask` (plain IP vs CIDR-style IP+mask).

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/pem_decrypt.go`
- **Purpose:** RFC1423 legacy PEM block encrypt/decrypt helpers.
- **Important symbols/config:** `PEMCipher*`, `DecryptPEMBlock`, `EncryptPEMBlock`, `IncorrectPasswordError`, OpenSSL-style `deriveKey`.
- **Dependencies:** AES/DES/3DES, CBC mode, MD5, `pem.Block`.
- **Integration role:** compatibility with legacy encrypted PEM key material.
- **Risks / study notes:** legacy scheme is unauthenticated and weak (MD5 KDF, CBC); incorrect passwords are not always detectable by format design.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/pkcs1.go`
- **Purpose:** parse/marshal RSA PKCS#1 private/public keys.
- **Important symbols/config:** `ParsePKCS1PrivateKey`, `MarshalPKCS1PrivateKey`, `ParsePKCS1PublicKey`.
- **Dependencies:** `crypto/rsa`, local `asn1`, detects EC/PKCS8 misroutes.
- **Integration role:** foundational key I/O used directly and by PKCS#8 wrapper parsing.
- **Risks / study notes:** validates positive key components and calls `Validate`/`Precompute`; errors guide callers to correct parser entrypoint.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/pkcs8.go`
- **Purpose:** parse/marshal PKCS#8 private keys (RSA/ECDSA/Ed25519).
- **Important symbols/config:** `ParsePKCS8PrivateKey`, `MarshalPKCS8PrivateKey`, `pkcs8` struct.
- **Dependencies:** `ParsePKCS1PrivateKey`, `parseECPrivateKey`, `ed25519`, local `asn1/pkix`.
- **Integration role:** generic private-key interchange format handler.
- **Risks / study notes:** Ed25519 requires absent params and exact seed size; unsupported types return explicit errors.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/ptr_sysptr_windows.go`
- **Purpose:** Go-version shim for Windows policy pointer type (`go1.11+`).
- **Important symbols/config:** `convertToPolicyParaType(p) syscall.Pointer`.
- **Dependencies:** build tag `go1.11`.
- **Integration role:** used by Windows chain policy call setup in `root_windows.go`.
- **Risks / study notes:** compatibility-only; ensures compile-time API alignment.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/ptr_uint_windows.go`
- **Purpose:** pre-Go1.11 Windows shim (`uintptr` variant).
- **Important symbols/config:** `convertToPolicyParaType(p) uintptr`.
- **Dependencies:** build tag `!go1.11`.
- **Integration role:** same as above for older toolchains.
- **Risks / study notes:** legacy compatibility path.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/revoked.go`
- **Purpose:** rich CRL (`CertificateList`) parsing with extension cracking and structured errors.
- **Important symbols/config:** `CertificateList`, `TBSCertList`, `RevokedCertificate`, `ParseCertificateListDER`, `parseIssuingDistributionPoint`, CRL/entry OIDs, reason enums.
- **Dependencies:** local `asn1`, local `pkix`, `parseGeneralNames`, `parseDistributionPoints`, error IDs in `errors.go`.
- **Integration role:** CT fork enhancement over stdlib for detailed revocation metadata and diagnostics.
- **Risks / study notes:** returns partial object with non-fatal errors; caller must inspect error type/fatality; verifies criticality expectations per RFC 5280.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root.go`
- **Purpose:** lazy init/cache of system roots.
- **Important symbols/config:** `once`, `systemRoots`, `systemRootsErr`, `systemRootsPool()`.
- **Dependencies:** `loadSystemRoots` platform implementations.
- **Integration role:** central entry for `SystemCertPool` and default verification roots.
- **Risks / study notes:** cache may not reflect live OS root changes after init.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_aix.go`
- **Purpose:** AIX certificate bundle file candidates.
- **Important symbols/config:** `certFiles = ["/var/ssl/certs/ca-bundle.crt"]`.
- **Dependencies:** consumed by `root_unix.go`.
- **Integration role:** platform path config.
- **Risks / study notes:** single-path dependency; environment overrides still possible via `SSL_CERT_FILE`.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_bsd.go`
- **Purpose:** BSD-family root bundle file candidates.
- **Important symbols/config:** build tags for dragonfly/freebsd/netbsd/openbsd; platform-specific `certFiles`.
- **Dependencies:** `root_unix.go`.
- **Integration role:** platform path config.
- **Risks / study notes:** path correctness tied to distro conventions.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_cgo_darwin.go`
- **Purpose:** macOS cgo path to extract trusted/untrusted roots via Security.framework trust settings.
- **Important symbols/config:** C helpers `sslTrustSettingsResult`, `CopyPEMRootsCTX509`; Go `loadSystemRoots`.
- **Dependencies:** CoreFoundation/Security frameworks, cgo, `AppendCertsFromPEM`, `CertPool.contains`.
- **Integration role:** authoritative Darwin root loading when cgo is available.
- **Risks / study notes:** complex trust-setting semantics approximated (comments note ambiguity/TODOs); security-sensitive interop layer with C memory management.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_darwin.go`
- **Purpose:** non-cgo-capable Darwin root discovery helpers (kept build-visible for tests).
- **Important symbols/config:** `execSecurityRoots`, `verifyCertWithSystem`, `getCertsWithTrustPolicy`, `debugDarwinRoots`.
- **Dependencies:** `/usr/bin/security`, temp files, keychain paths, goroutines.
- **Integration role:** fallback logic used by `root_nocgo_darwin.go`.
- **Risks / study notes:** shell-out dependency and host-tool behavior sensitivity; trust-policy extraction intentionally heuristic (“some policy” detection).

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_js.go`
- **Purpose:** wasm/js root handling stubs.
- **Important symbols/config:** empty `certFiles`, `loadSystemRoots` returns empty pool, `systemVerify` stub.
- **Dependencies:** build tag `js && wasm`.
- **Integration role:** compile target support without OS trust integration.
- **Risks / study notes:** no real system trust; callers relying on default roots may get empty trust set.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_linux.go`
- **Purpose:** Linux root bundle file candidates.
- **Important symbols/config:** distro path list in `certFiles`.
- **Dependencies:** `root_unix.go`.
- **Integration role:** platform path config.
- **Risks / study notes:** file-only list may miss nonstandard layouts unless env overrides used.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_nocgo_darwin.go`
- **Purpose:** wires Darwin `loadSystemRoots` to exec-based fallback when `!cgo`.
- **Important symbols/config:** `loadSystemRoots() { return execSecurityRoots() }`.
- **Dependencies:** `root_darwin.go`.
- **Integration role:** build-tag switchpoint.
- **Risks / study notes:** inherits shell-out limitations/perf characteristics.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_plan9.go`
- **Purpose:** Plan9 root loading via static file path.
- **Important symbols/config:** `certFiles`, `loadSystemRoots`, `systemVerify` stub.
- **Dependencies:** `os.ReadFile`.
- **Integration role:** platform implementation for default roots.
- **Risks / study notes:** verification chain-building not delegated to OS (`systemVerify` nil); best-error selection logic is minimal.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_solaris.go`
- **Purpose:** Solaris/SmartOS/OmniOS root bundle file candidates.
- **Important symbols/config:** `certFiles` list.
- **Dependencies:** `root_unix.go`.
- **Integration role:** platform path config.
- **Risks / study notes:** relies on OS packaging conventions.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_unix.go`
- **Purpose:** shared Unix root loading from files/directories with env overrides.
- **Important symbols/config:** `certDirectories`, `SSL_CERT_FILE`, `SSL_CERT_DIR`, `loadSystemRoots`.
- **Dependencies:** `certFiles` from per-OS files, `AppendCertsFromPEM`.
- **Integration role:** main non-Windows/non-Darwin-cgo root discovery path.
- **Risks / study notes:** reads every file in cert dirs (including non-certs, silently ignored); first non-`ENOENT` error tracking can mask later issues.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_wasip1.go`
- **Purpose:** WASI root handling stubs.
- **Important symbols/config:** empty `certFiles`, empty pool loader, `systemVerify` stub.
- **Dependencies:** build tag `wasip1`.
- **Integration role:** compile target compatibility.
- **Risks / study notes:** no ambient trust integration by default.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_windows.go`
- **Purpose:** Windows CryptoAPI chain verification and (currently disabled) root loading path.
- **Important symbols/config:** `systemVerify`, `createStoreContext`, `checkChainSSLServerPolicy`, `extractSimpleChain`; `loadSystemRoots` hardcoded to return `nil,nil`.
- **Dependencies:** `syscall` Cert APIs, pointer shim (`convertToPolicyParaType`), parsing/signature checks.
- **Integration role:** when `Verify` has nil roots on Windows, this path performs OS-native trust/hostname verification.
- **Risks / study notes:** root pool loading intentionally disabled; includes post-validation ECDSA signature recheck for CVE-2020-0601 mitigation.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_zos.go`
- **Purpose:** z/OS root bundle file candidate.
- **Important symbols/config:** `certFiles = ["/etc/cacert.pem"]`.
- **Dependencies:** `root_unix.go`.
- **Integration role:** platform path config.
- **Risks / study notes:** single default path; override env vars may be required on custom installs.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/rpki.go`
- **Purpose:** parses RFC3779 RPKI IP/AS resource extensions.
- **Important symbols/config:** `IPAddressFamilyBlocks`, `ASIdentifiers`, `parseRPKIAddrBlocks`, `parseRPKIASIdentifiers`.
- **Dependencies:** local `asn1`, `NonFatalErrors`.
- **Integration role:** fills `Certificate.RPKIAddressRanges/RPKIASNumbers/RPKIRoutingDomainIDs` during cert parsing.
- **Risks / study notes:** parsing is tolerant and records many issues as non-fatal; callers must inspect parse errors if strictness is needed.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/sec1.go`
- **Purpose:** parse/marshal SEC1 EC private keys.
- **Important symbols/config:** `ParseECPrivateKey`, `MarshalECPrivateKey`, `parseECPrivateKey`, `ecPrivateKey`.
- **Dependencies:** `crypto/ecdsa`, `elliptic`, local `asn1`, named-curve mapping.
- **Integration role:** EC key support for PKCS#8 and direct PEM “EC PRIVATE KEY”.
- **Risks / study notes:** accepts certain non-compliant encodings (leading-zero handling) for compatibility; rejects unknown curves and out-of-range private values.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/test-dir.crt`
- **Purpose:** PEM test certificate fixture (likely for directory-based root loading tests).
- **Important symbols/config:** self-signed cert, CN `test-dir`, long validity window.
- **Dependencies:** used by tests, not runtime logic.
- **Integration role:** deterministic cert input for filesystem root-loading test scenarios.
- **Risks / study notes:** static test asset; if expired relative to test assumptions, date-sensitive tests can break.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/test-file.crt`
- **Purpose:** PEM test certificate fixture (likely for single-file root loading tests).
- **Important symbols/config:** self-signed cert, CN `test-file`.
- **Dependencies:** test code consumers.
- **Integration role:** complements `test-dir.crt` for root source-path testing.
- **Risks / study notes:** same maintenance concern as above for certificate validity bounds in time-dependent tests.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/verify.go`
- **Purpose:** chain building and verification policy engine (name, time, EKU, constraints, path length).
- **Important symbols/config:** `VerifyOptions` disable flags, `Certificate.Verify`, `buildChains`, `HostnameError`, `UnknownAuthorityError`, name-constraint matchers.
- **Dependencies:** `CertPool`, `CheckSignatureFrom`, SAN parsing helpers, optional OS path (`systemVerify` on Windows).
- **Integration role:** primary verification entrypoint for cert consumers.
- **Risks / study notes:** no revocation checking (explicit warning); chain-building has signature-check cap (`maxChainSignatureChecks=100`) to resist pathological graphs; CN fallback controlled by `GODEBUG=x509ignoreCN=1`.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/x509.go`
- **Purpose:** main package implementation for cert/CSR/CRL parse+marshal+sign+signature verification, with CT/RPKI/fork-specific behavior.
- **Important symbols/config:** `Certificate` struct, `ParseCertificate(s)`, `CreateCertificate`, `CreateCertificateRequest`, `BuildPrecertTBS`, `RemoveSCTList`, `NonFatalErrors`, OID catalogs, algorithm mappings.
- **Dependencies:** Go crypto libs, local `asn1`, local `pkix`, CT `tls` package, `cryptobyte`, `ed25519`.
- **Integration role:** central API surface used by all other files (`verify.go`, root loading, CRL parsing).
- **Risks / study notes:** intentionally “lax parsing” via `NonFatalErrors` can admit malformed-but-usable inputs; callers must use `IsFatal`/error inspection correctly. CT-specific mutators (`BuildPrecertTBS`, poison/SCT removal) are security-sensitive and should be audited when rebasing upstream changes.

