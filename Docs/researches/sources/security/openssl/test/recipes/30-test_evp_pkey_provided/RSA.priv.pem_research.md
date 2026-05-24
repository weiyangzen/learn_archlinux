# Research: sources/security/openssl/test/recipes/30-test_evp_pkey_provided/RSA.priv.pem

Source group: `group-027172-6d40ed275525`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `group-027172-6d40ed275525` Research Notes

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DH.priv.der`
- Purpose: Binary private-key fixture for DH provider-key loading tests.
- Symbols/Config: ASN.1 DER `PrivateKeyInfo`; aligns with FFDHE2048 params shown in `.txt` (`GROUP: ffdhe2048`, recommended private length 224 bits).
- Dependencies/Integration: Consumed by `30-test_evp_pkey_provided` alongside `DH.priv.pem` and `DH.priv.txt` as equivalent representations.
- Risks: Binary corruption or ASN.1 parser regressions can silently break coverage; fixture key material is test-only.
- Study notes: Validate DER↔PEM decode parity and derived public key match with `DH.pub.*`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DH.priv.pem`
- Purpose: PEM-encoded DH private key fixture for text-path decoding.
- Symbols/Config: PKCS#8-style private key; parameter block corresponds to FFDHE2048.
- Dependencies/Integration: Exercises PEM parser path, then EVP/provider import path, paired with `.der` and `.txt`.
- Risks: Line-wrap/newline normalization issues can cause parser failures in CI on some tooling.
- Study notes: Compare loaded key fingerprint/components against `DH.priv.txt`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DH.priv.txt`
- Purpose: Human-readable oracle for expected DH private/public components.
- Symbols/Config: 2048-bit DH, explicit `private-key`, `public-key`, `GROUP: ffdhe2048`, `recommended-private-length: 224 bits`.
- Dependencies/Integration: Used as documentation/check target for key fixtures, debugging test mismatches.
- Risks: If regenerated with different formatting, brittle text comparisons may fail.
- Study notes: Confirms public key consistency with `DH.pub.*` and private value presence in private fixture only.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DH.pub.der`
- Purpose: Binary DH public-key fixture.
- Symbols/Config: ASN.1 DER `SubjectPublicKeyInfo`; carries same FFDHE2048 domain params plus public value.
- Dependencies/Integration: Public-key import path in EVP/provider tests; paired with `DH.pub.pem`/`.txt`.
- Risks: Parameter mismatch vs private fixture would produce subtle cross-file inconsistency.
- Study notes: Verify SPKI params equal private-key params and public value equals `DH.priv.txt` public-key.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DH.pub.pem`
- Purpose: PEM variant of DH public key for parser/decoder coverage.
- Symbols/Config: SPKI PEM with FFDHE2048 parameter block and public value.
- Dependencies/Integration: Complements DER path to ensure consistent EVP_PKEY import behavior.
- Risks: PEM parser tolerance differences (headers, whitespace) can mask or expose bugs.
- Study notes: Round-trip PEM→DER should match `DH.pub.der`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DH.pub.txt`
- Purpose: Text oracle for DH public fixture.
- Symbols/Config: Same 2048-bit public value and FFDHE2048 metadata as private-text file.
- Dependencies/Integration: Reference for expected `openssl pkey -pubin -text`-style output.
- Risks: Divergence from binary/PEM fixtures causes confusion during triage.
- Study notes: Use as canonical visible form when validating decode outputs.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DSA.priv.der`
- Purpose: Binary DSA private-key fixture.
- Symbols/Config: DER PKCS#8 private key with DSA params `(P,Q,G)` and private/public values; 2048-bit key class.
- Dependencies/Integration: Tests provider-backed DSA private-key import from DER.
- Risks: Legacy algorithm support changes may reduce coverage if DSA handling is gated/disabled.
- Study notes: Confirm parameter set matches all `DSA.*` siblings exactly.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DSA.priv.pem`
- Purpose: PEM DSA private-key fixture for text decode path.
- Symbols/Config: Same `(P,Q,G)` domain params and key material as DER.
- Dependencies/Integration: Paired-format coverage for PEM loader + EVP keymgmt.
- Risks: DSA test vectors may be mistaken as production-safe; they are fixed fixtures only.
- Study notes: Check decoded private `x` equals value in `DSA.priv.txt`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DSA.priv.txt`
- Purpose: Detailed textual oracle for DSA private fixture.
- Symbols/Config: `priv`, `pub`, full `P/Q/G`, plus `SEED`, `gindex`, `pcounter`.
- Dependencies/Integration: Reference for expected component extraction/printing.
- Risks: Long multiline hex is error-prone during manual edits.
- Study notes: Useful to diagnose whether failures are in key decode vs parameter association.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DSA.pub.der`
- Purpose: Binary DSA public-key fixture.
- Symbols/Config: SPKI-like public structure with full DSA params and public `y`.
- Dependencies/Integration: Public-key decode/import coverage for DSA provider path.
- Risks: Param/public mismatch across files can pass superficial tests but fail functional ones.
- Study notes: Verify `pub`, `P/Q/G`, `SEED` metadata consistency with `.pub.txt`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DSA.pub.pem`
- Purpose: PEM DSA public-key fixture.
- Symbols/Config: Public key + DSA domain params in PEM/SPKI encoding.
- Dependencies/Integration: PEM route equivalent to `DSA.pub.der` for parser parity.
- Risks: Formatting normalization can change file diff without semantic change.
- Study notes: Compare decoded bytes to DER and text oracle.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/DSA.pub.txt`
- Purpose: Human-readable DSA public-key oracle.
- Symbols/Config: `pub`, full `P/Q/G`, `SEED`, `gindex`, `pcounter`; 2048-bit class.
- Dependencies/Integration: Debug/verification artifact for test expectations.
- Risks: Stale text after key regeneration yields misleading failures.
- Study notes: Primary file for auditing DSA parameter completeness.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/EC.priv.der`
- Purpose: Binary EC private-key fixture.
- Symbols/Config: DER PKCS#8 on curve `prime256v1` (NIST P-256), includes private scalar and public point.
- Dependencies/Integration: Exercises EC private import in provider keymgmt.
- Risks: Curve OID mismatch would break interoperability quickly.
- Study notes: Ensure scalar/point pairs match `.priv.txt` exactly.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/EC.priv.pem`
- Purpose: PEM EC private-key fixture.
- Symbols/Config: P-256 private key with embedded public point.
- Dependencies/Integration: PEM decode parity test vs `EC.priv.der`.
- Risks: PEM path and DER path can diverge in error handling if not both covered.
- Study notes: Validate both load to identical internal key.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/EC.priv.txt`
- Purpose: Text oracle for EC private fixture.
- Symbols/Config: `priv`, `pub`, `ASN1 OID: prime256v1`, `NIST CURVE: P-256`.
- Dependencies/Integration: Expected component dump reference.
- Risks: Point encoding display differences can cause brittle string asserts.
- Study notes: Confirms named-curve interpretation, not explicit-parameter encoding.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/EC.pub.der`
- Purpose: Binary EC public-key fixture.
- Symbols/Config: DER SPKI for P-256 public point.
- Dependencies/Integration: Public-key decode path for EC provider.
- Risks: Uncompressed point parsing regressions are a common integration break.
- Study notes: Cross-check point bytes with `EC.priv.txt` `pub` section.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/EC.pub.pem`
- Purpose: PEM EC public-key fixture.
- Symbols/Config: P-256 SPKI public key.
- Dependencies/Integration: Complements DER for parser parity.
- Risks: Header/footer or newline handling bugs can be PEM-only.
- Study notes: Round-trip expected to equal `EC.pub.der` bytes.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/EC.pub.txt`
- Purpose: Text oracle for EC public fixture.
- Symbols/Config: Public point plus curve identifiers (`prime256v1` / `P-256`).
- Dependencies/Integration: Reference for expected textual export.
- Risks: Any drift from private fixture’s public point indicates broken fixture set.
- Study notes: Fast sanity check for curve and point consistency.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED25519.priv.der`
- Purpose: Binary Ed25519 private-key fixture.
- Symbols/Config: PKCS#8 DER with Ed25519 algorithm id; 32-byte private seed.
- Dependencies/Integration: Provider import path for modern Edwards signature keys.
- Risks: Confusing seed vs expanded private-key formats across libraries.
- Study notes: Compare derived public key against `ED25519.pub.*`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED25519.priv.pem`
- Purpose: PEM Ed25519 private fixture.
- Symbols/Config: Encodes 32-byte private seed only (public may be derived).
- Dependencies/Integration: PEM loader coverage for Ed25519.
- Risks: Some toolchains expect combined 64-byte forms; interoperability tests matter.
- Study notes: Verify decode outputs same seed as `.priv.txt`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED25519.priv.txt`
- Purpose: Text oracle for Ed25519 private fixture.
- Symbols/Config: `priv` seed and expected `pub` key bytes.
- Dependencies/Integration: Debug reference for deterministic key derivation correctness.
- Risks: Misreading `priv` as expanded secret can cause invalid comparisons.
- Study notes: Strong candidate for known-vector regression checks.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED25519.pub.der`
- Purpose: Binary Ed25519 public-key fixture.
- Symbols/Config: DER SPKI with 32-byte public key.
- Dependencies/Integration: Public-key decode path for Ed25519 provider support.
- Risks: OID/algorithm confusion with X25519 if parser dispatch is wrong.
- Study notes: Ensure exact match with `ED25519.priv.txt` `pub`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED25519.pub.pem`
- Purpose: PEM Ed25519 public-key fixture.
- Symbols/Config: SPKI PEM containing 32-byte public key.
- Dependencies/Integration: PEM parity to DER for Ed25519 public import.
- Risks: Minimal structures can expose strict-vs-lenient parser edge cases.
- Study notes: Decode and compare to DER/text outputs byte-for-byte.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED25519.pub.txt`
- Purpose: Text oracle for Ed25519 public fixture.
- Symbols/Config: Single 32-byte `pub` value.
- Dependencies/Integration: Human-checkable expected output for public-only path.
- Risks: If private/public fixtures drift apart, signature tests may fail non-obviously.
- Study notes: Use as anchor when validating key derivation and import.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED448.priv.der`
- Purpose: Binary Ed448 private-key fixture.
- Symbols/Config: PKCS#8 DER with Ed448 algorithm id; 57-byte private key material.
- Dependencies/Integration: Coverage for larger Edwards key type import.
- Risks: Length-sensitive parsing bugs (57-byte keys) are common edge cases.
- Study notes: Validate derived/public key against `ED448.pub.*`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED448.priv.pem`
- Purpose: PEM Ed448 private fixture.
- Symbols/Config: Encodes Ed448 private material in text form.
- Dependencies/Integration: PEM decoder parity for Ed448.
- Risks: Less frequently used algorithm can regress without broad CI signal.
- Study notes: Confirm same internal key as DER variant.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED448.priv.txt`
- Purpose: Text oracle for Ed448 private fixture.
- Symbols/Config: `priv` (57-byte) and `pub` (57-byte) values.
- Dependencies/Integration: Expected component dump for Ed448 support validation.
- Risks: Manual hex maintenance is high-friction and error-prone.
- Study notes: Good fixture for testing fixed-length handling across APIs.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED448.pub.der`
- Purpose: Binary Ed448 public-key fixture.
- Symbols/Config: DER SPKI with 57-byte public key.
- Dependencies/Integration: Public-key decode for Ed448 provider path.
- Risks: Incorrect algorithm dispatch between Ed25519/Ed448 can pass superficial parsing.
- Study notes: Compare to `.pub.txt` and derived-from-private output.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED448.pub.pem`
- Purpose: PEM Ed448 public-key fixture.
- Symbols/Config: SPKI PEM representation of same key as DER.
- Dependencies/Integration: Ensures PEM path parity for Ed448 public imports.
- Risks: PEM canonicalization differences can hide DER-equivalence bugs.
- Study notes: Byte-compare decoded subjectPublicKey with DER/text expectations.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/ED448.pub.txt`
- Purpose: Text oracle for Ed448 public fixture.
- Symbols/Config: 57-byte `pub` value.
- Dependencies/Integration: Human-verifiable reference for Ed448 public import/export tests.
- Risks: Stale oracle text can misdirect debugging.
- Study notes: Use with private text to confirm fixture pair integrity.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/RSA.priv.der`
- Purpose: Binary RSA private-key fixture.
- Symbols/Config: PKCS#8 DER wrapping very small RSA key (`32-bit`, 2 primes) with CRT params.
- Dependencies/Integration: Parser/import test for RSA private path, not cryptographic strength.
- Risks: Extremely weak modulus unsuitable outside tests; accidental reuse is catastrophic.
- Study notes: Useful for fast unit tests and edge cases around tiny integers.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/RSA.priv.pem`
- Purpose: PEM RSA private fixture.
- Symbols/Config: Same toy RSA key as DER; includes exponent/primes/CRT values.
- Dependencies/Integration: PEM decode parity for RSA private import.
- Risks: Tooling may reject very small RSA in policy-hardened modes.
- Study notes: Cross-check with numeric values in `.priv.txt`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/RSA.priv.txt`
- Purpose: Text oracle for RSA private fixture.
- Symbols/Config: `modulus`, `publicExponent`, `privateExponent`, `prime1/2`, `exponent1/2`, `coefficient`.
- Dependencies/Integration: Expected decoded integer components for correctness checks.
- Risks: Numeric/hex dual-format mismatch can produce false negatives in parser tests.
- Study notes: Best source for validating CRT decomposition accuracy.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/RSA.pub.der`
- Purpose: Binary RSA public-key fixture.
- Symbols/Config: SPKI DER with tiny modulus and exponent 65537.
- Dependencies/Integration: Public-key decode/import path for RSA provider.
- Risks: Small-key validation policies may interfere if tests run with strict settings.
- Study notes: Confirms minimal SPKI parsing behavior.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/RSA.pub.pem`
- Purpose: PEM RSA public fixture.
- Symbols/Config: Same modulus/exponent as DER in PEM/SPKI wrapper.
- Dependencies/Integration: PEM parser coverage and DER equivalence check.
- Risks: Whitespace or wrapping edits can break strict PEM decoders.
- Study notes: Decode result should equal `RSA.pub.der` contents.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/RSA.pub.txt`
- Purpose: Text oracle for RSA public fixture.
- Symbols/Config: `Modulus: 3161751493`, `Exponent: 65537`.
- Dependencies/Integration: Readable expected output for public-only import path.
- Risks: Tiny modulus may confuse readers as “broken” rather than intentionally test-only.
- Study notes: Acts as explicit documentation of intentionally weak test key.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X25519.priv.der`
- Purpose: Binary X25519 private-key fixture.
- Symbols/Config: PKCS#8 DER with 32-byte private key.
- Dependencies/Integration: Key-exchange (Montgomery) provider import coverage.
- Risks: Confusion with Ed25519 due to similar key size but different algorithm semantics.
- Study notes: Validate computed public key against `X25519.pub.*`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X25519.priv.pem`
- Purpose: PEM X25519 private fixture.
- Symbols/Config: 32-byte private scalar encoded in PEM PKCS#8.
- Dependencies/Integration: PEM decoding parity for X25519 private import.
- Risks: Some libraries clamp internally and may display transformed values differently.
- Study notes: Ensure imported key yields public bytes from `.priv.txt`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X25519.priv.txt`
- Purpose: Text oracle for X25519 private fixture.
- Symbols/Config: `priv` and expected `pub` (32 bytes each).
- Dependencies/Integration: Reference for deterministic scalar-mult output verification.
- Risks: Endianness misunderstandings can cause incorrect manual checks.
- Study notes: Good vector for DH-style key agreement test sanity.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X25519.pub.der`
- Purpose: Binary X25519 public-key fixture.
- Symbols/Config: DER SPKI with 32-byte X25519 public key.
- Dependencies/Integration: Public import path for X25519 algorithm id.
- Risks: OID dispatch bugs could route to wrong key type handling.
- Study notes: Confirm equality with `X25519.priv.txt` `pub`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X25519.pub.pem`
- Purpose: PEM X25519 public fixture.
- Symbols/Config: SPKI PEM containing 32-byte public key.
- Dependencies/Integration: PEM/DER parity coverage for X25519 public decode.
- Risks: Minimal payload makes parser length checks critical.
- Study notes: Byte-level equivalence to DER should hold.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X25519.pub.txt`
- Purpose: Text oracle for X25519 public fixture.
- Symbols/Config: Single 32-byte public value.
- Dependencies/Integration: Human-readable check target for import/export output.
- Risks: Drift from private fixture’s derived public value indicates broken fixture generation.
- Study notes: Use with private text for pair-consistency checks.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X448.priv.der`
- Purpose: Binary X448 private-key fixture.
- Symbols/Config: PKCS#8 DER with 56-byte private key material.
- Dependencies/Integration: Coverage for X448 provider private-key import path.
- Risks: Less common algorithm may regress if only lightly exercised.
- Study notes: Confirm derivation to `X448.pub.*` is stable.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X448.priv.pem`
- Purpose: PEM X448 private fixture.
- Symbols/Config: 56-byte X448 private key in PEM PKCS#8.
- Dependencies/Integration: PEM decode parity for X448 keymgmt import.
- Risks: Length handling bugs (56-byte keys) can differ from X25519 paths.
- Study notes: Compare decode output with `.priv.txt` hex.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X448.priv.txt`
- Purpose: Text oracle for X448 private fixture.
- Symbols/Config: `priv` (56-byte) and `pub` (56-byte) values.
- Dependencies/Integration: Reference for expected scalar/public pairing.
- Risks: Manual transcriptions are error-prone due to long hex blocks.
- Study notes: Useful for validating end-to-end X448 import and pub derivation.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X448.pub.der`
- Purpose: Binary X448 public-key fixture.
- Symbols/Config: DER SPKI carrying 56-byte public value.
- Dependencies/Integration: Public-key decode path for X448 provider support.
- Risks: Algorithm identifier confusion with Ed448 can misroute parsing.
- Study notes: Check against `X448.pub.txt` for exact byte match.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X448.pub.pem`
- Purpose: PEM X448 public fixture.
- Symbols/Config: SPKI PEM representation of X448 public key.
- Dependencies/Integration: Complements DER parser coverage.
- Risks: PEM-specific parser behavior may diverge from DER path if not kept in sync.
- Study notes: Decode then compare raw key bytes to `.pub.der` and `.pub.txt`.

### FILE: `sources/security/openssl/test/recipes/30-test_evp_pkey_provided/X448.pub.txt`
- Purpose: Text oracle for X448 public fixture.
- Symbols/Config: 56-byte public key hex.
- Dependencies/Integration: Human-readable expected output for X448 public import.
- Risks: If this file drifts from binary/PEM fixtures, diagnosis becomes noisy.
- Study notes: Final consistency checkpoint for the X448 fixture set.

