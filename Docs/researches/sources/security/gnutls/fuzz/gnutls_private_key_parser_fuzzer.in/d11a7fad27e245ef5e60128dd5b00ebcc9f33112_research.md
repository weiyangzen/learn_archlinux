# Research: sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/d11a7fad27e245ef5e60128dd5b00ebcc9f33112

Source group: `group-026568-eb42e51ba2cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/040bcd0473a93154fa0bbd7c4f2afb2e85e220b7`
- Purpose: PKCS#8-like `PrivateKeyInfo` with a deliberately invalid AlgorithmIdentifier OID.
- Important symbols/config: `version=0`, `algorithm=BAD OBJECT (DSA-like prefix)`, empty params SEQUENCE, `privateKey` OCTET with nested tiny malformed key blob.
- Dependencies/integration role: Hits `gnutls_x509_privkey_import(..., GNUTLS_X509_FMT_DER)` OID decoding + algorithm dispatch + inner key decoding.
- Risks/study notes: Good for OID validation and malformed-inner-key handling; compare against `0f502f...` (same pattern, longer bad OID).

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/066bdf357e451e5d505fd0d9d23e4c10aaf7a201`
- Purpose: DSA-labeled PKCS#8 with malformed DSA parameter encoding.
- Important symbols/config: `dsaEncryption` OID, parameter INTEGERs carry non-canonical bytes (embedded EC-like OID bytes), parse ends in encoding error.
- Dependencies/integration role: Exercises DSA parameter parser after successful outer PKCS#8 frame parse.
- Risks/study notes: Targets integer canonicalization and bounds checks in DSA param path.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/06cf8bee48a8408801dac5e71b9bc0ba867f29cb`
- Purpose: Large PKCS#1-style RSA private key with many big INTEGER components.
- Important symbols/config: Outer SEQUENCE, `version=0`, large `n/e/d/p/q/...`-like integer series; structurally deep and high-entropy.
- Dependencies/integration role: Drives big-integer import code paths (MPI allocation, long DER lengths).
- Risks/study notes: High memory/CPU stress seed; useful for integer-size boundary behavior. Near-duplicates: `ef5337...`, `f0a8f3...`.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/0956556101a9a877d2e37d934f45f18904d70294`
- Purpose: EC PKCS#8 with mostly valid shell and mutated inner ECPrivateKey.
- Important symbols/config: `id-ecPublicKey`, `prime256v1`, OCTET carrying nested EC key where inner OIDs are partly corrupted.
- Dependencies/integration role: Exercises EC outer/inner consistency checks.
- Risks/study notes: Good for curve-OID mismatch and nested ASN.1 decode robustness.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/0e1dad7d02de6d79a023eb6bbe267de37f42174d`
- Purpose: Minimal malformed INTEGER-only sequence.
- Important symbols/config: Repeated zero-length INTEGERs (`BAD INTEGER`).
- Dependencies/integration role: Hits generic ASN.1 INTEGER validation before algorithm-specific parsing.
- Risks/study notes: Checks rejection of empty INTEGER encoding.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/0f502f1d97fc38f122be697e09847bb021bec7bb`
- Purpose: Variant of bad-OID PKCS#8 seed.
- Important symbols/config: `version=0`, longer invalid algorithm OID than `040bcd...`, malformed nested OCTET payload.
- Dependencies/integration role: Same entry path, different OID tokenization branch.
- Risks/study notes: Useful for OID length/arc overflow handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/10a5c92fa30ddb6cbb4286d7699b2b7a7e032b17`
- Purpose: X25519-labeled PKCS#8 with too-short private key bytes.
- Important symbols/config: OID `X25519`, OCTET length `2` (`24FA`).
- Dependencies/integration role: Exercises modern-curve key-size validation.
- Risks/study notes: Key-length checks and error-path cleanup.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/14d0e2c9c64ba4c9c25ffafda88fa3f51c202897`
- Purpose: DSA PKCS#8 with non-canonical/negative-looking parameter integers.
- Important symbols/config: `dsaEncryption`, malformed parameter INTEGERs, OCTET with mutated integer sequence.
- Dependencies/integration role: Drives DSA param import and sign/size normalization logic.
- Risks/study notes: Good for signedness bugs and invalid-domain-parameter rejection.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/1718bae5cf52eb67055b76c7ad0efbcbcba2b2d2`
- Purpose: Integer-list fuzz blob (not a coherent key structure).
- Important symbols/config: Empty INTEGER, small positive/negative INTEGER mix.
- Dependencies/integration role: Front-end DER parser hardening seed.
- Risks/study notes: Ensures parser does not misclassify arbitrary INTEGER sequences as keys.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/17cb6a1e91adc3959d05aaaff053226221502b40`
- Purpose: EC-labeled structure with invalid BOOLEAN placement in AlgorithmIdentifier.
- Important symbols/config: `id-ecPublicKey`, constructed BOOLEAN field, encoding failure.
- Dependencies/integration role: Exercises strict AlgorithmIdentifier schema checks.
- Risks/study notes: Useful for type confusion between OID params and unrelated ASN.1 types.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/209e46284da91f64b69d3c66f646ba7020323582`
- Purpose: EC PKCS#8 shell with malformed inner ECPrivateKey scalar/public-key data.
- Important symbols/config: `id-ecPublicKey`, `prime256v1`, inner OCTET starts as ECPrivateKey but uses abnormal scalar marker/length.
- Dependencies/integration role: Tests nested parser resilience under semi-valid outer wrapper.
- Risks/study notes: Targets length-field trust and EC scalar size enforcement.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/20b08cbed9eed930ea39fbad0d80647958184d54`
- Purpose: RSASSA-PSS-labeled PKCS#8 with empty privateKey payload.
- Important symbols/config: OID `rsassaPss`, empty params SEQUENCE, zero-length OCTET.
- Dependencies/integration role: Exercises RSA-PSS algorithm selection with missing key material.
- Risks/study notes: Null/empty payload handling path.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/2119af7c39441cbfcdafe178e50b8b3f882c5a86`
- Purpose: RFC5915-like EC private key (near-valid baseline).
- Important symbols/config: `version=1`, 32-byte scalar, `[0]` curve `prime256v1`, `[1]` public key BIT STRING container.
- Dependencies/integration role: Positive-ish EC path seed for coverage beyond immediate parse failures.
- Risks/study notes: Useful anchor seed for differential mutations (`d028...`, `d11a...`, `d3fe...`).

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/2264827721fc568392434d2f21e4b874ee5d9eb7`
- Purpose: EC PKCS#8 with `secp521r1` but undersized inner private key.
- Important symbols/config: `id-ecPublicKey`, curve `secp521r1`, tiny inner ECPrivateKey blob.
- Dependencies/integration role: Exercises curve-dependent minimum key-size checks.
- Risks/study notes: Mismatch between declared curve strength and provided scalar length.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/25b31a5286fa568605f07a5f6dfea1d572445d60`
- Purpose: Partially encoded RSASSA-PSS PKCS#8.
- Important symbols/config: `rsassaPss` OID with truncated/inconsistent params; parse error.
- Dependencies/integration role: Targets AlgorithmIdentifier parameter parser for PSS.
- Risks/study notes: Truncation handling and rollback on mid-parse failure.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/2cb49a0f7d4ada676674995c0ad7fabdb732e602`
- Purpose: EC PKCS#8 with uncommon/possibly unknown curve OIDs.
- Important symbols/config: Outer curve OID `1.2.840.10045.3.3.7`, inner curve OID mutated (`...3.1.6`), scalar/public fields inconsistent.
- Dependencies/integration role: OID lookup and outer/inner curve consistency logic.
- Risks/study notes: Good for unsupported-curve rejection without crashes.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/316927fbb04ea67b904bcae5e8186aafa699d33e`
- Purpose: Integer-heavy malformed sequence.
- Important symbols/config: Repeated small INTEGERs (`0x4C`, `0x014C`) plus empty INTEGERs.
- Dependencies/integration role: Generic ASN.1 integer decoder hardening.
- Risks/study notes: Non-canonical INTEGER forms and bad terminal fields.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/333bf65824e9cf3e1999a1f8121e5217d38983be`
- Purpose: Large RSA private key corpus seed with many long INTEGERs.
- Important symbols/config: PKCS#1-like structure, multiple 300+ byte integers, high entropy.
- Dependencies/integration role: Stresses MPI import and multi-prime/CRT component parsing logic.
- Risks/study notes: Boundary conditions for huge values and sign bits; compare with `06cf...` family.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/35c2b1ff6b9aa70a986b85f3c28654535df4e885`
- Purpose: Truncated DER object.
- Important symbols/config: Short SEQUENCE with inconsistent internal bytes.
- Dependencies/integration role: Immediate DER length-check path.
- Risks/study notes: Guards against short-read and overrun in minimal inputs.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/40ab9b6de4e0965ddd11ccf3e05d2f7224fa6874`
- Purpose: DSA-labeled key with tiny params and invalid tail.
- Important symbols/config: `dsaEncryption`, minimal param SEQUENCE, trailing malformed bytes.
- Dependencies/integration role: DSA algorithm route + parameter shape validation.
- Risks/study notes: Tests tolerance to near-valid headers followed by broken tails.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/4ad8acdc7d317bace5a721f8568239232861e83a`
- Purpose: Signature OID used where key algorithm OID is expected.
- Important symbols/config: `md5WithRSAEncryption` in AlgorithmIdentifier, empty key OCTET.
- Dependencies/integration role: Algorithm-class validation (signature-vs-key OID confusion).
- Risks/study notes: Prevents accidental acceptance of wrong OID class.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/569493294998a3a5f470f112fc44d3ba4c1e62cb`
- Purpose: Single-byte invalid DER.
- Important symbols/config: Incomplete top-level tag/length.
- Dependencies/integration role: Earliest parser rejection path.
- Risks/study notes: Must fail safely with no allocations/leaks.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/56ac65e7813ed0078113d7ef8c6465246d714404`
- Purpose: RSASSA-PSS outer wrapper around nested small integer blob.
- Important symbols/config: `rsassaPss`, 45-byte OCTET containing two repeated mini-sequences.
- Dependencies/integration role: Exercises nested decode when outer algorithm and inner payload disagree.
- Risks/study notes: Good for parser state machine consistency and error unwind.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/5997e28f39dec8accd72123999805fe70853ab31`
- Purpose: Integer-list malformed DER sample.
- Important symbols/config: Empty INTEGERs mixed with `0` values.
- Dependencies/integration role: ASN.1 primitive validation path.
- Risks/study notes: Canonical INTEGER enforcement.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/6973a0fd9233bf9398f665ec2e3fda32ec995aa8`
- Purpose: Ed25519-labeled key with unusual version and malformed key OCTET body.
- Important symbols/config: `version=0x0F`, OID `ED25519`, 56-byte OCTET containing invalid nested-like bytes.
- Dependencies/integration role: EdDSA algorithm path and key-length/type checks.
- Risks/study notes: Version bounds and strict Ed25519 private-key format validation.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/6b6d69627878b26d178edb35404a3b07cd97e11c`
- Purpose: DSA PKCS#8 with mixed-size malformed parameters and embedded extra OID-like bytes.
- Important symbols/config: `dsaEncryption`, tiny/oversized parameter INTEGERs, mutated OCTET payload.
- Dependencies/integration role: DSA parameter and private value parser stress.
- Risks/study notes: Cross-contamination of OID bytes into INTEGER fields.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/70aeb24f3f1394122705ef96254b3baec3ccb668`
- Purpose: RSA PKCS#8 with syntactically plausible but very small RSA private components.
- Important symbols/config: `rsaEncryption`, NULL params, OCTET wraps mini RSAPrivateKey-like sequence (`n=2`, small CRT fields).
- Dependencies/integration role: RSA inner-key semantic validation after successful decode.
- Risks/study notes: Checks rejection of cryptographically invalid but structurally valid RSA keys.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/70b46238d21419c93bce99662119f3e896e67b98`
- Purpose: Malformed integer-only corpus seed.
- Important symbols/config: Empty INTEGER, value `0x1F03`, several empties.
- Dependencies/integration role: Primitive DER parser branch coverage.
- Risks/study notes: Bad INTEGER forms should not propagate into algorithm decoders.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/730fa19321cef3c144c7bc2e695540e45f39b38d`
- Purpose: Integer-list variant with mixed valid and invalid encodings.
- Important symbols/config: Empty INTEGER + small values + `0x0100` tail.
- Dependencies/integration role: DER integer decode edge cases.
- Risks/study notes: Useful for canonical-length and sign-extension handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/738d531fa27b4fcd4dc241f084e9651ff8ad7628`
- Purpose: Integer-list seed containing embedded bytes resembling ASN.1 tags (`0x300A`) as integer values.
- Important symbols/config: Multiple empty INTEGERs; values `300A`, `18`, `300A`, `08`.
- Dependencies/integration role: Prevents parser confusion between data bytes and structural bytes.
- Risks/study notes: Tag/value boundary robustness.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/7487eb4764f6805444c04912f6227ec14d6dff42`
- Purpose: DSA-labeled structure with malformed params (including empty INTEGER) and nested mutated OCTET.
- Important symbols/config: `dsaEncryption`, malformed 28-byte param SEQUENCE.
- Dependencies/integration role: DSA parameter and private key decode error path.
- Risks/study notes: Null/empty param member handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/7f7fe3f809f9f44b2e466cac670161b7f0cd5c56`
- Purpose: Ed25519 seed with negative version and tiny key payload.
- Important symbols/config: `version=-49`, OID `ED25519`, OCTET `2480`.
- Dependencies/integration role: Version validation + EdDSA private-key parsing.
- Risks/study notes: Signed INTEGER misinterpretation risk.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/8300e529e5f1802f523ead248dc5ac834ae64d61`
- Purpose: EC-labeled seed with invalid curve OID.
- Important symbols/config: `id-ecPublicKey`, bogus curve OID `0.2.1.1.1.41`, parse error.
- Dependencies/integration role: Curve OID resolver hardening.
- Risks/study notes: Unsupported/invalid OID must fail cleanly.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/85968a60c37e02633bb048524aa34ca03f49552e`
- Purpose: Extremely short malformed sequence.
- Important symbols/config: Empty INTEGER followed by invalid trailing bytes.
- Dependencies/integration role: Minimal parser reject path.
- Risks/study notes: Short-buffer handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/94ec7b56d6456c0c4a15f88162b42fcecff51bb4`
- Purpose: EC PKCS#8 similar to `095655...` with inner ECPrivateKey mutation.
- Important symbols/config: `id-ecPublicKey`, `prime256v1`, inner blob includes altered OID segment.
- Dependencies/integration role: Nested EC decode and inner/outer consistency checks.
- Risks/study notes: Differential mutation seed for EC parser stability.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/98dad1345b5577932bc9e2368b613c76f4cdd421`
- Purpose: Short malformed PKCS#8-like shell with bad OBJECT.
- Important symbols/config: Empty version INTEGER, tiny SEQUENCE with `BAD OBJECT:[82]`.
- Dependencies/integration role: OID decode error branch.
- Risks/study notes: Ensures bad OID byte handling does not overrun.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/9ad2be8ae8b20a761987086bc417cb8bf0eab03e`
- Purpose: Invalid integer sequence with non-canonical zero INTEGER (`0000`) and empties.
- Important symbols/config: Multiple `BAD INTEGER` elements.
- Dependencies/integration role: ASN.1 INTEGER parser robustness.
- Risks/study notes: Canonical DER rejection path.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/9adbb966c939d7bcdb66c288ff0803d85a68e7cf`
- Purpose: Tiny malformed key-like sequence.
- Important symbols/config: INTEGER value `0x3000`, empty OCTET STRING.
- Dependencies/integration role: Tests parser behavior on minimal two-field structure.
- Risks/study notes: Data resembling tag bytes inside INTEGER.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/9aee5242084ac98f0e4da6e92945fce79ad09d25`
- Purpose: Two-field malformed sequence with negative large INTEGER.
- Important symbols/config: INTEGER `-FEFDFEFE`, empty OCTET.
- Dependencies/integration role: Signed INTEGER conversion and bounds checking.
- Risks/study notes: Negative version/value handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/9ea328b3a652c7f397deaef0c3d46fb1b6ccbcdf`
- Purpose: Ed25519-labeled malformed PKCS#8.
- Important symbols/config: `version=0x0A`, OID `ED25519`, malformed OCTET length/content (`FF0000` tail).
- Dependencies/integration role: EdDSA parse path with length inconsistencies.
- Risks/study notes: Good for length-validation and short-read protection.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/aac08c99b26c3b886da6c18dfb597e69f52f6a96`
- Purpose: EC outer key with intentionally corrupted algorithm OID (mixing EC/Ed bytes).
- Important symbols/config: `id-ecPublicKey` then `BAD OBJECT:[2B6570...]`, inner EC-like OCTET.
- Dependencies/integration role: OID decoder and fallback error handling.
- Risks/study notes: Hybrid-OID mutation stresses arc parsing and algorithm selection.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/b142a702a8789d531ceaae23548f2f0f876ccb67`
- Purpose: RSASSA-PSS wrapper with malformed short OCTET payload.
- Important symbols/config: OID `rsassaPss`, OCTET `30A0`.
- Dependencies/integration role: RSA-PSS plus inner ASN.1 decode rejection.
- Risks/study notes: Truncated nested sequence parsing.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/b15dc1503b9628465cdeebe44fe6d6dc3873dc5e`
- Purpose: Integer-only malformed DER seed.
- Important symbols/config: `BAD INTEGER` + values `2107`, `07`, `02`, trailing empties.
- Dependencies/integration role: Generic primitive decode hardening.
- Risks/study notes: Regression guard for bad INTEGER acceptance.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/b86faa49341f9454b1930589d1fb472e24b8c74e`
- Purpose: ECPrivateKey-like content packed unusually into a large OCTET; OIDs are corrupted.
- Important symbols/config: `version=1`, 114-byte OCTET with EC scalar + malformed OID/public key block.
- Dependencies/integration role: Nested decode resilience when expected container layout is altered.
- Risks/study notes: Good for parser assumptions about RFC5915 placement.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/b888bb6f2c4de1a3147c6c198fa73d7612a177a9`
- Purpose: Cross-algorithm confusion seed.
- Important symbols/config: Algorithm OID `dsaEncryption`, but parameter OID is EC curve `secp224r1`; tiny EC-like inner key.
- Dependencies/integration role: Algorithm/parameter type coherence checks.
- Risks/study notes: Ensures DSA path rejects EC-curve params.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/c1c063b9151ea8aea4867702c7e57ebbb93180e6`
- Purpose: DSA-labeled malformed AlgorithmIdentifier with broken params sequence.
- Important symbols/config: `dsaEncryption` + invalid 5-byte params sequence + malformed inner OCTET.
- Dependencies/integration role: DSA parameter parser error handling.
- Risks/study notes: Type/length mismatch branch coverage.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/ca298d5f1943e58fe0427f5a2c316dbb74f30fe9`
- Purpose: Corrupted RSA-PSS OID seed.
- Important symbols/config: `BAD OBJECT:[2A864886F70D01010AFFFFFF80]`, malformed tail.
- Dependencies/integration role: OID arc parser hardening in RSA path.
- Risks/study notes: Overlong/invalid arc bytes should not cause unsafe behavior.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/d02847d90c1647f5151a7641aa17640280561625`
- Purpose: Near-valid EC private key baseline (same family as `2119...`).
- Important symbols/config: `version=1`, 32-byte scalar, `[0] prime256v1`, `[1] public key`.
- Dependencies/integration role: Provides deep EC decode coverage on successful-ish parse.
- Risks/study notes: Useful control seed for mutation-based bug isolation.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/d08c295d5340c2d5797f59b6e0fcf897c0d73a2a`
- Purpose: RSA-like inner key wrapped by corrupted RSA-PSS outer OID.
- Important symbols/config: `BAD OBJECT:[...01010AFBFC]`, OCTET with small RSAPrivateKey-like sequence.
- Dependencies/integration role: Mixed path: OID failure vs accidental inner parse attempts.
- Risks/study notes: Guards against algorithm mismatch fallthrough.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/d11a7fad27e245ef5e60128dd5b00ebcc9f33112`
- Purpose: EC private key variant with different curve from baseline.
- Important symbols/config: Same shape as `2119...` but `[0] prime192v1`.
- Dependencies/integration role: Curve-specific validation and point/scalar size handling.
- Risks/study notes: Cross-curve size mismatches may expose subtle checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/d3fe818ab3b45ee40a894489612120398de20435`
- Purpose: Heavily mutated ECPrivateKey-like structure.
- Important symbols/config: `version=1`, scalar differs by byte, `[1]` public key/container is malformed/concatenated.
- Dependencies/integration role: Exercises resilient failure in deep EC nested fields.
- Risks/study notes: High value for malformed optional-field parsing logic.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/d5b60dde7886003e848c36b565ac19fc65598060`
- Purpose: Minimal RSA-PSS wrapper with non-DECODABLE short OCTET.
- Important symbols/config: `rsassaPss`, OCTET `A0A0`.
- Dependencies/integration role: Immediate nested parse failure path.
- Risks/study notes: Truncated context-specific tag handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/db8ebabcbc64c82135c11eecb4f2db2974161176`
- Purpose: DSA-labeled key with oversized inner INTEGER length marker in OCTET payload.
- Important symbols/config: `dsaEncryption`, params present, private key OCTET starts `02 A2 ...` with many zeros.
- Dependencies/integration role: Length accounting and large-allocation guard logic.
- Risks/study notes: Potential for integer overflow/DoS if length checks are weak.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/dd3e018f7f2fffe433f14c6346a46ab292acf81c`
- Purpose: RSASSA-PSS PKCS#8 wrapper around large malformed RSA key data with boundary constants.
- Important symbols/config: OID `rsassaPss`, 607-byte OCTET embedding RSAPrivateKey-like sequence with many all-`FF`/all-`00` regions.
- Dependencies/integration role: Deep nested decode with extensive big-int edge values.
- Risks/study notes: Prime candidate for arithmetic edge bugs and costly parse paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/e4ee299cfdcd37bb36f88e08e34927dba37efb8a`
- Purpose: EC PKCS#8 with `secp224r1` and tiny inner key.
- Important symbols/config: `id-ecPublicKey`, curve `secp224r1`, short inner ECPrivateKey.
- Dependencies/integration role: EC curve handling with undersized scalar.
- Risks/study notes: Same family as `b888...` but without DSA mismatch.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/e8b92c3da3aae723a2c3cb76b059c5e4ff3f2278`
- Purpose: Integer-list malformed sequence variant.
- Important symbols/config: Empty INTEGER + values `00,07,03,02,07,00` + empty tail INTEGER.
- Dependencies/integration role: ASN.1 primitive parser branch coverage.
- Risks/study notes: Canonical encoding rejection and parser state integrity.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/ea7c9ecd746f9aa3ac0f5977c319dfb990784d95`
- Purpose: Malformed integer-heavy seed with many empty fields.
- Important symbols/config: Empty INTEGERs mixed with `01` values; trailing encoding error.
- Dependencies/integration role: Low-level DER error handling.
- Risks/study notes: Ensures no undefined behavior on repeated malformed primitives.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/edd1af081ad3750992be1121241935bd1ce87330`
- Purpose: Short malformed sequence with single multi-byte INTEGER and broken remainder.
- Important symbols/config: INTEGER `013A0102`, then invalid tail (`OCTET` not fully formed).
- Dependencies/integration role: Primitive decode + truncation path.
- Risks/study notes: Tight regression seed for short malformed inputs.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/ef5337b334d7c205fe86bb6e8d126aa472768e75`
- Purpose: Large RSA seed (near-duplicate family of `06cf...`).
- Important symbols/config: Same large PKCS#1-style multi-INTEGER layout with minor byte mutations.
- Dependencies/integration role: Reaches deep RSA big-int import branches.
- Risks/study notes: Differential mutations can expose non-deterministic or sign-bit-sensitive behaviors.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/f0a8f354188825eefa96b635c805b7b853b33b09`
- Purpose: Another large RSA variant in the same corpus cluster.
- Important symbols/config: Large INTEGER series (`n,e,d,...`) with slight payload differences from `06cf.../ef53...`.
- Dependencies/integration role: Increases mutation neighborhood around deep RSA parsing.
- Risks/study notes: Useful for reproducibility checks of prior RSA parser bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/f1038f0135db54a404eac8058db14643713e47ff`
- Purpose: EC PKCS#8 with `secp384r1` and undersized inner key.
- Important symbols/config: `id-ecPublicKey`, curve `secp384r1`, small inner EC key sequence.
- Dependencies/integration role: Curve-dependent scalar/public-key size checks.
- Risks/study notes: Curve/key-size mismatch rejection path.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/f1708dc1dd6cc44a811535185f531fb06aa84067`
- Purpose: Tiny malformed sequence with one integer and empty OCTET.
- Important symbols/config: INTEGER `013000`, empty OCTET.
- Dependencies/integration role: Minimal parse-to-reject flow.
- Risks/study notes: Input-length sanity checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/f3fed4f89de53185ae5ea13731fd8d890e2d8e47`
- Purpose: Integer list with mostly zero values and empty leading INTEGER.
- Important symbols/config: Repeated `INTEGER 00` entries plus malformed starter.
- Dependencies/integration role: Primitive INTEGER handling coverage.
- Risks/study notes: Canonical DER enforcement for zero encodings.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/f6b47191453a4aa5b0154f8beecc3012f188e00d`
- Purpose: Malformed integer-only sequence with a single non-zero value.
- Important symbols/config: `INTEGER 02` amid many empty INTEGERs.
- Dependencies/integration role: Generic ASN.1 reject logic.
- Risks/study notes: Repeated malformed element handling without cascading faults.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/f7bc9fcabcfcc5afb1a7c3337a8fe30dcb3e7f49`
- Purpose: EC-like PKCS#8 with heavily corrupted algorithm OID and malformed constructed OCTET.
- Important symbols/config: `BAD OBJECT:[2A8648CE3D0201EAFAFE...]`, constructed/invalid OCTET subtree.
- Dependencies/integration role: OID parse + nested OCTET decode failure path.
- Risks/study notes: Targets parser confusion with constructed-vs-primitive OCTET handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/f837ed5a4320d9b4346c1828bfc351b733298101`
- Purpose: Integer-list variant with small positive values and malformed leader.
- Important symbols/config: Empty INTEGER, sequence of `03,00,07,01,02,07,00,...`.
- Dependencies/integration role: ASN.1 primitive decoder robustness.
- Risks/study notes: Similar to `1718.../730f...` cluster; useful for dedup minimization decisions.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/fd1bcd41cc4490458e62e91da404d2a104327152`
- Purpose: Short malformed integer sequence with invalid terminal integer length.
- Important symbols/config: Empty lead INTEGER, several `00` values, trailing malformed integer.
- Dependencies/integration role: Length/error propagation in primitive parsing.
- Risks/study notes: Good short reproducer for strict DER-length checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in/fd2e8b5da95ca9421fe1648d834e836732e34e7b`
- Purpose: Ed25519-labeled seed with malformed oversized OCTET containing mixed protocol bytes.
- Important symbols/config: `version=0x0F`, OID `ED25519`, 56-byte OCTET embedding sequences resembling RSA/EC fragments.
- Dependencies/integration role: EdDSA path under adversarial mixed-format payloads.
- Risks/study notes: Valuable for algorithm confusion resistance and strict per-algorithm private-key format checks.

---

Study-wide integration note: all files are corpus seeds for `gnutls_private_key_parser_fuzzer.c`, which calls `gnutls_x509_privkey_import()` on DER input only; these seeds primarily probe DER decoding, algorithm OID resolution, and per-algorithm key material validation/error-unwind behavior.

