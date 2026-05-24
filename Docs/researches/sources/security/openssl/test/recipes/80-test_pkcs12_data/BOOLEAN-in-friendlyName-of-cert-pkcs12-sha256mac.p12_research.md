# Research: sources/security/openssl/test/recipes/80-test_pkcs12_data/BOOLEAN-in-friendlyName-of-cert-pkcs12-sha256mac.p12

Source group: `group-027193-9ed2753ec444`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `BOOLEAN-in-friendlyName-of-cert-pbmac1.p12`
- **Purpose:** Negative PKCS#12 fixture for CVE-2026-22795 coverage; cert bag attribute `friendlyName` is encoded as `BOOLEAN` instead of expected string-like ASN.1 type.
- **Important symbols/config:** PBMAC1/PBKDF2 MAC path; malformed attribute value pattern includes `01 FF` (TRUE).
- **Dependencies/integration:** Consumed by `storeutl -certs -text` test expecting parse failure in [80-test_pkcs12.t:402](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:402).
- **Risks/study notes:** Guards ASN1 type-validation regressions in `PKCS12_parse`; compare with SHA256MAC variant to isolate MAC-path-independent parser behavior.

### `BOOLEAN-in-friendlyName-of-cert-pkcs12-sha256mac.p12`
- **Purpose:** Same malformed `friendlyName`-as-BOOLEAN cert case, but using classic PKCS#12 SHA-256 MAC path.
- **Important symbols/config:** Cert-bag attribute type mismatch; SHA256 MAC (non-PBMAC1) container.
- **Dependencies/integration:** Used in FIPS-gated loop (`unless $no_fips`) at [80-test_pkcs12.t:383](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:383), expecting `PKCS12_parse:parse error`.
- **Risks/study notes:** Ensures fix is not limited to PBMAC1 parser branch.

### `BOOLEAN-in-friendlyName-of-key-pbmac1.p12`
- **Purpose:** Key-bag variant of malformed `friendlyName` BOOLEAN attribute.
- **Important symbols/config:** PBMAC1 + key extraction path (`-keys`), invalid ASN1 attribute type.
- **Dependencies/integration:** Exercised via `storeutl -keys -text` at [80-test_pkcs12.t:442](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:442), expected failure.
- **Risks/study notes:** Covers key-path parser logic separately from cert-path.

### `BOOLEAN-in-friendlyName-of-key-pkcs12-sha256mac.p12`
- **Purpose:** Key-bag malformed-attribute case with SHA256 MAC.
- **Important symbols/config:** Same BOOLEAN injection, different MAC family.
- **Dependencies/integration:** FIPS-gated key-loop at [80-test_pkcs12.t:422](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:422), parse error required.
- **Risks/study notes:** Verifies key-side ASN1 validation across both MAC implementations.

### `BOOLEAN-in-localKeyID-of-cert-pbmac1.p12`
- **Purpose:** Cert fixture with `localKeyID` encoded as BOOLEAN.
- **Important symbols/config:** `localKeyID` attribute type corruption under PBMAC1 MAC.
- **Dependencies/integration:** Included in cert/PBMAC1 CVE loop at [80-test_pkcs12.t:402](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:402).
- **Risks/study notes:** Validates strict `localKeyID` type checks, not just `friendlyName`.

### `BOOLEAN-in-localKeyID-of-cert-pkcs12-sha256mac.p12`
- **Purpose:** SHA256MAC companion to malformed `localKeyID` cert case.
- **Important symbols/config:** Attribute BOOLEAN where `localKeyID` value should be octet-like.
- **Dependencies/integration:** FIPS-gated cert loop at [80-test_pkcs12.t:383](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:383).
- **Risks/study notes:** Catches cert-bag type-confusion bugs in non-PBMAC1 path.

### `BOOLEAN-in-localKeyID-of-key-pbmac1.p12`
- **Purpose:** Key-bag `localKeyID` BOOLEAN corruption fixture under PBMAC1.
- **Important symbols/config:** Invalid ASN1 attribute type in key object.
- **Dependencies/integration:** Used in key/PBMAC1 failure loop at [80-test_pkcs12.t:442](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:442).
- **Risks/study notes:** Ensures key attribute parser rejects malformed `localKeyID`.

### `BOOLEAN-in-localKeyID-of-key-pkcs12-sha256mac.p12`
- **Purpose:** SHA256MAC key-bag malformed `localKeyID` testcase.
- **Important symbols/config:** Same BOOLEAN type mismatch, different MAC layer.
- **Dependencies/integration:** FIPS-gated key loop at [80-test_pkcs12.t:422](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:422).
- **Risks/study notes:** Helps prove fix coverage across key parsing and MAC variants.

### `bad1.p12`
- **Purpose:** Minimal malformed PKCS#12 structural negative test.
- **Important symbols/config:** Tiny structure with MAC fields but invalid/insufficient auth-safe content.
- **Dependencies/integration:** Parsed with `openssl pkcs12` (plain, `-nomacver`, and `-info`) under expected exit-1 block at [80-test_pkcs12.t:249](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:249).
- **Risks/study notes:** Regression sentinel for crashy early parse paths and option-dependent behavior.

### `bad2.p12`
- **Purpose:** Malformed ContentInfo negative fixture (different corruption shape than `bad1`/`bad3`).
- **Important symbols/config:** Inner `[0]` OCTET contains short embedded structure with mismatched content OID chain.
- **Dependencies/integration:** Same failure matrix as `bad1` at [80-test_pkcs12.t:249](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:249).
- **Risks/study notes:** Exercises robustness of nested content decoding and error unwinding.

### `bad3.p12`
- **Purpose:** Third malformed ContentInfo variant for parser hardening.
- **Important symbols/config:** Similar envelope to `bad2` but altered inner OID payload.
- **Dependencies/integration:** Same expected-fail block at [80-test_pkcs12.t:249](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:249).
- **Risks/study notes:** Useful for differential debugging between “almost similar” malformed encodings.

### `nomac_parse.p12`
- **Purpose:** Positive fixture proving PKCS#12 parsing works when `macData` is absent.
- **Important symbols/config:** AuthSafe present; no top-level MAC block.
- **Dependencies/integration:** Must succeed at [80-test_pkcs12.t:279](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:279).
- **Risks/study notes:** Prevents regressions that incorrectly require MAC presence.

### `pbmac1_256_256.bad-iter.p12`
- **Purpose:** PBMAC1 negative fixture for invalid PBKDF2 iteration parameter handling.
- **Important symbols/config:** PBKDF2 iteration value mutated (`0x0801` vs baseline `0x0800` in good corpus).
- **Dependencies/integration:** Included in bad-PBMAC1 loop (expected exit 1) at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Targets parameter-validation logic tied to CVE-2025-11187 hardening.

### `pbmac1_256_256.bad-len.p12`
- **Purpose:** Negative PBMAC1 fixture with invalid PBKDF2 `keyLength` encoding.
- **Important symbols/config:** `keyLength` encoded as `0x0100` instead of expected 32-byte value (`0x20`).
- **Dependencies/integration:** Same bad-fixture loop at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Ensures derived-key length bounds/consistency checks are enforced.

### `pbmac1_256_256.bad-salt-type.p12`
- **Purpose:** Negative fixture where PBKDF2 salt is wrong ASN.1 type.
- **Important symbols/config:** Salt encoded as INTEGER (`6F473C...`) instead of OCTET STRING.
- **Dependencies/integration:** Bad-PBMAC1 failure set at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Directly probes NULL/invalid-pointer risk class from salt-type misuse.

### `pbmac1_256_256.bad-salt.p12`
- **Purpose:** Negative fixture with semantically invalid salt value (`NOT USED`) in PBKDF2 params.
- **Important symbols/config:** Salt field present as OCTET STRING text payload `NOT USED`.
- **Dependencies/integration:** Expected failure in bad-PBMAC1 loop at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Checks validation beyond basic ASN1 type acceptance.

### `pbmac1_256_256.good.p12`
- **Purpose:** Baseline valid PBMAC1 PKCS#12 file (`hmacWithSHA256`, PBKDF2) for RFC9579-path success.
- **Important symbols/config:** PBKDF2 salt present, iter `0x0800`, keyLength `0x20`, PRF `hmacWithSHA256`.
- **Dependencies/integration:** Must parse successfully at [80-test_pkcs12.t:213](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:213).
- **Risks/study notes:** Golden control for diffing all `pbmac1_256_256.*` bad fixtures.

### `pbmac1_256_256.negative-len.p12`
- **Purpose:** Negative fixture for signed/negative PBKDF2 `keyLength`.
- **Important symbols/config:** `keyLength` encoded as `INTEGER FF` (negative/invalid in this context).
- **Dependencies/integration:** Bad-PBMAC1 loop at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Prevents integer-sign handling bugs and downstream buffer misuse.

### `pbmac1_256_256.no-len.p12`
- **Purpose:** Negative fixture with missing PBKDF2 `keyLength`.
- **Important symbols/config:** PBKDF2 params omit keyLength field entirely.
- **Dependencies/integration:** Expected failure in bad loop at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Validates RFC9579-required keyLength enforcement.

### `pbmac1_256_256.no-salt.p12`
- **Purpose:** Negative fixture with missing PBKDF2 salt.
- **Important symbols/config:** Params keep iter/keyLength/prf but omit salt element.
- **Dependencies/integration:** Same bad-fixture block at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Ensures salt presence checks prevent undefined KDF behavior.

### `pbmac1_256_256.very-big-len.p12`
- **Purpose:** Negative fixture for oversized PBKDF2 `keyLength`.
- **Important symbols/config:** Very large INTEGER (`01FFFFFFFFFFFFFFFF`) used for keyLength.
- **Dependencies/integration:** Expected-fail list at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Stresses overflow/allocation guards in MAC verification path.

### `pbmac1_256_256.zero-len.p12`
- **Purpose:** Negative fixture for zero PBKDF2 `keyLength`.
- **Important symbols/config:** `keyLength = 0`.
- **Dependencies/integration:** Included in bad loop at [80-test_pkcs12.t:221](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:221).
- **Risks/study notes:** Prevents acceptance of degenerate derived-key sizes.

### `pbmac1_512_256.good.p12`
- **Purpose:** Valid PBMAC1 fixture with SHA-512 PRF and SHA-256 MAC.
- **Important symbols/config:** PBKDF2 PRF `hmacWithSHA512`, keyLength `0x20`, MAC alg `hmacWithSHA256`.
- **Dependencies/integration:** Success expected in good-loop at [80-test_pkcs12.t:213](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:213).
- **Risks/study notes:** Confirms non-default PRF + different MAC algorithm combination works.

### `pbmac1_512_512.good.p12`
- **Purpose:** Valid PBMAC1 fixture with SHA-512 PRF and SHA-512 MAC.
- **Important symbols/config:** KeyLength `0x40`, PRF/MAC both `hmacWithSHA512`.
- **Dependencies/integration:** Also part of good-loop at [80-test_pkcs12.t:213](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:213).
- **Risks/study notes:** Covers 64-byte MAC/output sizing path.

### `pbmac1_cert.oct-is-null.p12`
- **Purpose:** CVE-2025-69421 regression fixture for NULL-vs-OCTET parameter dereference in PBMAC1-backed cert processing.
- **Important symbols/config:** Crafted encrypted cert material where expected octet parameter is NULL.
- **Dependencies/integration:** `storeutl -certs -text` expected to fail without null-deref signature at [80-test_pkcs12.t:366](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:366).
- **Risks/study notes:** Hardens null-parameter checks in item decrypt/deserialize path.

### `pbmac1_sha1_hmac_and_prf.p12`
- **Purpose:** Positive compatibility fixture where PBKDF2 PRF is SHA-1 and PBMAC1 uses HMAC-SHA1.
- **Important symbols/config:** PBKDF2 params with keyLength `0x14`; file models absent/implicit PRF edge expected by spec behavior.
- **Dependencies/integration:** Explicit success test at [80-test_pkcs12.t:238](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:238).
- **Risks/study notes:** Prevents over-strict parser rejecting legacy/default-SHA1 PRF encodings.

### `sha256mac_cert.oct-is-null.p12`
- **Purpose:** CVE-2025-69421 regression fixture for SHA256MAC path (non-PBMAC1) with NULL where OCTET is expected.
- **Important symbols/config:** Malformed decrypt parameter encoding in cert object.
- **Dependencies/integration:** FIPS-gated fail test with null-deref string blacklist at [80-test_pkcs12.t:350](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/80-test_pkcs12.t:350).
- **Risks/study notes:** Ensures null-parameter hardening is consistent across MAC families.

