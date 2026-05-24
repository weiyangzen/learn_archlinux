# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/generated_certvalidationlevel_string.go

Source group: `group-034070-c5ba824135eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/README.md`
- **Purpose:** Documents that this vendored `x509` fork diverges from Go stdlib and roughly tracks Go `release-branch.go1.10` (`dea961e...`).
- **Important config/symbols:** Version baseline and non-upstream maintenance policy.
- **Dependencies:** Conceptual dependency on historical `golang/go/crypto/x509`.
- **Integration role:** Sets expectations for behavior drift vs modern Go `crypto/x509`.
- **Risks:** Security/compatibility gaps versus newer RFC handling in current Go.
- **Study notes:** Treat all verification/parsing semantics as fork-specific, not current-stdlib-equivalent.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/cert_pool.go`
- **Purpose:** Implements certificate pool storage/indexing and parent-candidate lookup.
- **Important symbols/config:** `CertPool` indexes by `SubjectKeyId`, `RawSubject`, and `FingerprintSHA256`; `findVerifiedParents`, `AddCert`, `AppendCertsFromPEM`, `Sum`.
- **Dependencies:** `pem.Decode`, local `ParseCertificate`, `CheckSignatureFrom`.
- **Integration role:** Core trust/intermediate container for chain building in `verify.go`.
- **Risks:** `findVerifiedParents` returns one arbitrary `errCert` on failures; dedupe only by SHA-256 fingerprint.
- **Study notes:** AKID/SKID fast path then issuer-subject fallback is key to chain discovery behavior.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/certificate_type.go`
- **Purpose:** Defines `CertificateType` enum (unknown/leaf/intermediate/root) with JSON mapping.
- **Important symbols/config:** `CertificateType*` constants; custom `MarshalJSON`/`UnmarshalJSON`.
- **Dependencies:** `encoding/json`.
- **Integration role:** Used in validation logic (`isValid`) to apply CA/path checks by role.
- **Risks:** Unknown values silently coerce to `unknown`.
- **Study notes:** Integer values are not semantically stable except `unknown=0`.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/chain.go`
- **Purpose:** Utility methods on `CertificateChain` slices.
- **Important symbols/config:** Membership checks (`CertificateInChain`, subject+SPKI checks), immutable append helper, `chainID`.
- **Dependencies:** `bytes`, `strings`, `Certificate` fields (`Raw`, `FingerprintSHA256`).
- **Integration role:** Prevents cycles/reuse during chain building in `verify.go`.
- **Risks:** `chainID` concatenates raw fingerprint bytes into string (non-human-safe identifier).
- **Study notes:** Subject+SPKI cycle detection is stricter than raw-cert-only checks.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/crl_parser.go`
- **Purpose:** Parses X.509 v2 CRLs (`ParseRevocationList`) plus ASN.1 helpers.
- **Important symbols/config:** Custom `RevokedCertificate` (fork-only), strict inner/outer signature algorithm equality check, parsing of reasonCode, AKID, CRL number.
- **Dependencies:** `cryptobyte`, zcrypto `asn1`, `pkix`, time/string parsers.
- **Integration role:** CRL ingestion path; provides decoded revocation list structures for higher-level consumers.
- **Risks:** Strict parser rejects malformed/nonconforming-but-seen-in-wild encodings; no revocation enforcement here.
- **Study notes:** `STARTBLOCK` comments mark intentional divergence from upstream Go parser.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/example.json`
- **Purpose:** Example JSON shape of certificate/signature output.
- **Important symbols/config:** Demonstrates nested fields: issuer/subject, validity, key info, extensions, signature validity flags.
- **Dependencies:** Informational only.
- **Integration role:** Reference artifact for downstream JSON consumers.
- **Risks:** Contains spelling/format inconsistencies (`ieft`, mixed indentation), so not a strict schema source.
- **Study notes:** Prefer code (`json.go`, `extensions.go`) as authoritative schema behavior.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/extended_key_usage.go`
- **Purpose:** Generated EKU registry/mapping layer.
- **Important symbols/config:** Large OID string constants, ASN.1 OID vars, `ExtKeyUsage` enum constants, `auxExtendedKeyUsage` JSON bool projection, init maps `ekuOIDs`/`ekuConstants`.
- **Dependencies:** zcrypto `asn1`.
- **Integration role:** Bridges parsed EKU OIDs to typed enums and JSON feature flags (`extensions.go` marshal path).
- **Risks:** Manual/generated sync risk if source generator changes; `populate*` switches are long and error-prone to drift.
- **Study notes:** This file is foundational for EKU normalization and unknown-OID separation.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/extended_key_usage_schema.sh`
- **Purpose:** Quick shell script to emit a schema snippet from `extended_key_usage.go` JSON tags.
- **Important symbols/config:** Grep/cut/sed pipeline; special-case `"unknown"` as `ListOf(OID())`.
- **Dependencies:** shell tools (`grep`, `cut`, `sed`, `tr`).
- **Integration role:** Auxiliary tooling for schema generation outside Go.
- **Risks:** Fragile text parsing (format-sensitive, no AST awareness).
- **Study notes:** Script itself acknowledges “quick and dirty”; expect breakage on formatting changes.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/extensions.go`
- **Purpose:** Defines parsed extension models and certificate-to-JSON extension projection.
- **Important symbols/config:** OID constants; `CertificateExtensions`; `GeneralNames`; `NameConstraints`; `ExtendedValidationOIDs`/`OrganizationValidationOIDs`/`DomainValidationOIDs`; `jsonifyExtensions`.
- **Dependencies:** zcrypto `asn1`, `pkix`, CT types, `net`, `encoding/json`.
- **Integration role:** Central adapter from raw cert extension fields to stable JSON/API representation.
- **Risks:** `ExtendedKeyUsageExtension.UnmarshalJSON` stub does not reconstruct data; OID policy maps are static and may age.
- **Study notes:** `jsonifyExtensions` determines which extensions are surfaced vs sent to `UnknownExtensions`.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/fingerprint.go`
- **Purpose:** Fingerprint helpers and JSON encoding.
- **Important symbols/config:** `CertificateFingerprint` type; MD5/SHA1/SHA256/SHA512 constructors; `Hex`; JSON marshaler.
- **Dependencies:** crypto hash packages, `encoding/hex/json`.
- **Integration role:** Used widely in cert identity, dedupe, and output serialization.
- **Risks:** Includes legacy hash options (MD5/SHA1) that are collision-weak.
- **Study notes:** JSON form is lowercase hex string.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/generated_certvalidationlevel_string.go`
- **Purpose:** Auto-generated `String()` for `CertValidationLevel`.
- **Important symbols/config:** `_CertValidationLevel_name/index`; bounds-safe fallback `CertValidationLevel(n)`.
- **Dependencies:** `strconv`.
- **Integration role:** Human-readable enum serialization (used by JSON marshal in `extensions.go`).
- **Risks:** Must be regenerated if enum ordering changes.
- **Study notes:** Standard `stringer` output; minimal logic.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/json.go`
- **Purpose:** Main JSON marshaling layer for certificates, keys, validity, and substructures.
- **Important symbols/config:** `JSONCertificate`, `JSONSubjectKeyInfo`, `JSONSignature`, key usage marshalers, signature/public-key algorithm marshalers, `CollectAllNames`, duplicate purge and determinism sort.
- **Dependencies:** crypto key types (`rsa/dsa/ecdsa`), zcrypto utils/json/asn1/pkix.
- **Integration role:** Produces external-facing cert JSON consumed by scanners/pipelines.
- **Risks:** Unmarshal intentionally unsupported for full cert JSON; lossy projection by design; some validation semantics rely on `util.IsURL` heuristics.
- **Study notes:** `jsonifySignatureAlgorithm()` preserves original cert OID, unlike raw enum marshal path.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/names.go`
- **Purpose:** Name helpers for algorithms.
- **Important symbols/config:** `PublicKeyAlgorithm.String`, `SignatureAlgorithmName`, `PublicKeyAlgorithmName`.
- **Dependencies:** enum tables/OIDs on `Certificate`.
- **Integration role:** Fallbacks to OID string when enum is unknown.
- **Risks:** Requires enum/table consistency elsewhere.
- **Study notes:** Useful for display without losing unknown algorithm identity.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/pem_decrypt.go`
- **Purpose:** RFC 1423 PEM encryption/decryption utilities.
- **Important symbols/config:** `PEMCipher*`, OpenSSL-style MD5 KDF (`deriveKey`), CBC encrypt/decrypt, `IncorrectPasswordError`.
- **Dependencies:** `crypto/aes/des/md5/cipher`, `encoding/pem/hex`.
- **Integration role:** Handles encrypted PEM private key blocks in legacy formats.
- **Risks:** Legacy scheme with weak KDF/integrity properties; comments note password-error ambiguity.
- **Study notes:** Supports DES/3DES/AES-CBC; padding checks detect many bad passwords but not all.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/pkcs1.go`
- **Purpose:** Parse/marshal PKCS#1 RSA private keys.
- **Important symbols/config:** `ParsePKCS1PrivateKey`, `MarshalPKCS1PrivateKey`, multiprime support.
- **Dependencies:** `crypto/rsa`, zcrypto `asn1`, `math/big`.
- **Integration role:** Base RSA private-key codec; also called from PKCS#8 parser.
- **Risks:** Marshal ignores `asn1.Marshal` error (`b, _ := ...`).
- **Study notes:** Validates positivity and `key.Validate()` before returning parsed keys.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/pkcs8.go`
- **Purpose:** Parses unencrypted PKCS#8 private keys.
- **Important symbols/config:** `pkcs8` struct; `ParsePKCS8PrivateKey` dispatch on algorithm OID.
- **Dependencies:** zcrypto `asn1`, `pkix`, local RSA/EC parsers.
- **Integration role:** Generic private-key entry point for RSA/ECDSA containers.
- **Risks:** No support for encrypted PKCS#8 or non-RSA/ECDSA algs; returns unknown-alg error.
- **Study notes:** For EC, tries parameters OID from `AlgorithmIdentifier.Parameters`.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/qc_statements.go`
- **Purpose:** Parses ETSI QCStatements extension content.
- **Important symbols/config:** ETSI OID constants, `QCStatements.Parse`, typed outputs (`MonetaryValue`, `PDSLocations`, `QCType`, `QCLegistation`).
- **Dependencies:** zcrypto `asn1`, `encoding/json`.
- **Integration role:** Converts QC extension ASN.1 into structured JSON-friendly data.
- **Risks:** Partial coverage and TODOs; strict no-`statementInfo` checks for compliance/SSCD may reject nonconforming certs.
- **Study notes:** Keeps both raw IDs and parsed-known fields for mixed ecosystems.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/sec1.go`
- **Purpose:** Parse/marshal SEC1 EC private keys.
- **Important symbols/config:** `ParseECPrivateKey`, `MarshalECPrivateKey`, `parseECPrivateKey`, `ecPrivKeyVersion`.
- **Dependencies:** `crypto/ecdsa/elliptic`, zcrypto `asn1`, `math/big`.
- **Integration role:** EC private-key codec used directly and via PKCS#8.
- **Risks:** Accepts some noncompliant encodings (leading-zero quirks) for compatibility.
- **Study notes:** Validates curve OID and private scalar range (`k < N`).

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/tor_service_descriptor.go`
- **Purpose:** Parses CABF Tor Service Descriptor Hash extension.
- **Important symbols/config:** `oidBRTorServiceDescriptor`, `TorServiceDescriptorHash`, `parseTorServiceDescriptorSyntax`, algorithm-name mapping (`SHA256/384/512` else `Unknown`).
- **Dependencies:** zcrypto `asn1`, `pkix`.
- **Integration role:** Extension-specific parser feeding `Certificate.TorServiceDescriptors` used in JSON extension output.
- **Risks:** Structural strictness can reject malformed encodings; unknown hash alg handled but only as label.
- **Study notes:** Validates ASN.1 tags/class/compoundness thoroughly.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/validation.go`
- **Purpose:** Legacy convenience wrapper for verification plus domain match summary.
- **Important symbols/config:** `Validation` struct; `ValidateWithStupidDetail` (deprecated).
- **Dependencies:** `Verify`, `VerifyHostname`, `time.Now`.
- **Integration role:** Produces scanner-friendly status (`BrowserTrusted`, `BrowserError`, `MatchesDomain`) from one call.
- **Risks:** Deprecated API name/behavior; forces `opts.KeyUsages=nil` then relies on default Verify behavior.
- **Study notes:** Keeps consistent verification time by setting `opts.CurrentTime` once.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/verify.go`
- **Purpose:** Core chain building, usage checks, hostname checks, and date filtering.
- **Important symbols/config:** `VerifyOptions`, error types (`CertificateInvalidError`, `UnknownAuthorityError`, etc.), `buildChains`, `checkChainForKeyUsage`, `VerifyHostname`, `FilterByDate`.
- **Dependencies:** `CertPool`, cert fields (`ExtKeyUsage`, SANs, CA bits), `net`, `time`, string utilities.
- **Integration role:** Primary verification engine used by higher-level validation APIs.
- **Risks:** No revocation checking; hard `maxIntermediateCount=10`; requires explicit `Roots` (no system load here); compatibility-driven deviations from strict RFC behavior.
- **Study notes:** Distinguishes `current/expired/never` chains, enabling richer status than binary valid/invalid.

