# Research: sources/security/gnupg/tests/openpgp/privkeys/A0747D5F9425E6664F4FFBEED20FBCA79FDED2BD.asc

Source group: `group-026501-bb8091ce1ee7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tests/openpgp/privkeys/00FE67F28A52A8AA08FFAED20AF832DA916D1985.asc`
- **Purpose:** RSA private-key test vector in armored s-expression form.
- **Important symbols/configuration:** `private-key (rsa ...)` style payload; unprotected key material.
- **Dependencies:** GnuPG test loader, s-expression parser, `gpg --dearmor`.
- **Integration role:** Exercises import/parse of classic RSA secret keys.
- **Risks:** Real private components are present (test-only); accidental reuse outside tests is unsafe.
- **Study notes:** Good baseline for RSA field layout (`n/e/d/p/q/u`) handling.

### `sources/security/gnupg/tests/openpgp/privkeys/0D6F6AD4C4C803B25470F9104E9F4E6A4CA64255.asc`
- **Purpose:** ElGamal private-key fixture (legacy algorithm coverage).
- **Important symbols/configuration:** `private-key (elg ...)`, unprotected armored blob.
- **Dependencies:** OpenPGP ElGamal support in parser/tests.
- **Integration role:** Confirms legacy secret-key decoding/import path.
- **Risks:** Legacy crypto + embedded private material.
- **Study notes:** Useful for checking `p/g/y/x`-style parameter interpretation.

### `sources/security/gnupg/tests/openpgp/privkeys/0DD40284FF992CD24DC4AAC367037E066FCEE26A.asc`
- **Purpose:** Explicit Ed25519 test key with human-readable annotation.
- **Important symbols/configuration:** `ecc`, `curve Ed25519`, `flags eddsa`, includes `q` and `d`, keygrip in comments.
- **Dependencies:** ECC/EdDSA support and keygrip mapping logic.
- **Integration role:** Validates EdDSA secret-key import consistency with documented values.
- **Risks:** Unprotected private scalar in repo.
- **Study notes:** Best file for learning expected ECC secret-key s-expression shape.

### `sources/security/gnupg/tests/openpgp/privkeys/13FDB8809B17C5547779F9D205C45F47CE0217CE.asc`
- **Purpose:** Another unprotected RSA fixture (variant key values).
- **Important symbols/configuration:** `private-key (rsa ...)` armored.
- **Dependencies:** RSA key parser/import path.
- **Integration role:** Broadens RSA vector set for deterministic regression checks.
- **Risks:** Embedded secret CRT values.
- **Study notes:** Compare with other RSA files for parser robustness across values.

### `sources/security/gnupg/tests/openpgp/privkeys/19C87B74004E9839F3D56992B0A9943BF90B56F7.key`
- **Purpose:** Plain-text ECC fixture (brainpoolP384r1), modern generated vector.
- **Important symbols/configuration:** `Created: 20240423T121650`, `curve brainpoolP384r1`, `q`, `d`.
- **Dependencies:** Brainpool curve support in ECC backend.
- **Integration role:** Covers non-NIST/non-Curve25519 ECC import path.
- **Risks:** Secret scalar stored in clear.
- **Study notes:** `.key` format is easier to inspect than armored `.asc`.

### `sources/security/gnupg/tests/openpgp/privkeys/1DF48228FEFF3EC2481B106E0ACA8C465C662CC5.asc`
- **Purpose:** Protected RSA container using OpenPGP-native wrapper.
- **Important symbols/configuration:** `protected-private-key`; includes `protection:none` despite wrapper.
- **Dependencies:** Protected-key decoding path, OpenPGP-native protection metadata parser.
- **Integration role:** Tests wrapper semantics independent of actual encryption.
- **Risks:** Ambiguity: “protected” envelope but no cryptographic protection.
- **Study notes:** Useful edge case for policy checks around “protected but none”.

### `sources/security/gnupg/tests/openpgp/privkeys/1E28F20E41B54C2D1234D896096495FF57E08D18.asc`
- **Purpose:** Unprotected Ed25519 key fixture.
- **Important symbols/configuration:** `ecc`, `curve Ed25519`, `flags eddsa`.
- **Dependencies:** EdDSA secret-key parser.
- **Integration role:** Additional Ed25519 coverage with different key bytes.
- **Risks:** Clear private scalar.
- **Study notes:** Pair with `0DD4...asc` for consistency checks.

### `sources/security/gnupg/tests/openpgp/privkeys/2BC997C0B8691D41D29A4EC81CCBCF08454E4961.asc`
- **Purpose:** Password-protected RSA key vector.
- **Important symbols/configuration:** `protected-private-key`, `openpgp-s2k3-sha1-aes-cbc`, `protected-at` timestamp.
- **Dependencies:** S2K v3, SHA-1, AES-CBC decrypt/unlock logic.
- **Integration role:** Regression coverage for legacy secret-key protection format.
- **Risks:** Legacy KDF/cipher suite; SHA-1-based protection is weak by modern standards.
- **Study notes:** Key file for passphrase-protected old-format compatibility.

### `sources/security/gnupg/tests/openpgp/privkeys/2F4CD0990D56D41A74456668469E3139A7960CD4.key`
- **Purpose:** Curve25519 (ECDH-style) fixture.
- **Important symbols/configuration:** `curve Curve25519`, `flags djb-tweak`, `q/d`.
- **Dependencies:** X25519/djb-tweak handling.
- **Integration role:** Tests modern ECC key agreement secret-key parsing.
- **Risks:** Clear secret `d`.
- **Study notes:** Important distinction: `djb-tweak` vs `eddsa`.

### `sources/security/gnupg/tests/openpgp/privkeys/343D8AF79796EE107D645A2787A9D9252F924E6F.asc`
- **Purpose:** DSA unprotected fixture.
- **Important symbols/configuration:** `private-key (dsa ...)`.
- **Dependencies:** DSA parser and MPI handling.
- **Integration role:** Legacy DSA secret-key test coverage.
- **Risks:** Deprecated algorithm + exposed private exponent.
- **Study notes:** Useful for old OpenPGP compatibility behavior.

### `sources/security/gnupg/tests/openpgp/privkeys/3C9D5ECA70130C2DBB1FC6AC0076BEEEC197716F.asc`
- **Purpose:** Protected RSA fixture (legacy OpenPGP S2K/AES-CBC).
- **Important symbols/configuration:** `openpgp-s2k3-sha1-aes-cbc`, `protected-at`.
- **Dependencies:** Secret-key unprotection code.
- **Integration role:** Regression vector for protected RSA import/unlock.
- **Risks:** Old protection primitives.
- **Study notes:** Similar family as `2BC9...`, `4DF9...`, etc.; good for matrix testing.

### `sources/security/gnupg/tests/openpgp/privkeys/449E644892C951A37525654730DD32C202079926.asc`
- **Purpose:** Unprotected ECC NIST P-256 fixture.
- **Important symbols/configuration:** `curve NIST P-256`, `q`, `d`.
- **Dependencies:** NIST P-256 backend.
- **Integration role:** Validates named-curve ECC private-key parsing.
- **Risks:** Plain private scalar.
- **Study notes:** Compare with `9D7C...` for same curve, different material.

### `sources/security/gnupg/tests/openpgp/privkeys/4DF9172D6FF428C97A0E9AA96F03E8BCE3B2F188.asc`
- **Purpose:** Protected RSA fixture.
- **Important symbols/configuration:** S2K3 SHA1 AES-CBC wrapper, `protected-at`.
- **Dependencies:** Protected-key decryption pipeline.
- **Integration role:** Additional compatibility coverage for encrypted secret keys.
- **Risks:** Legacy crypto profile in test data.
- **Study notes:** Useful for negative tests (wrong passphrase / decode failure).

### `sources/security/gnupg/tests/openpgp/privkeys/50B2D4FA4122C212611048BC5FC31BD44393626E.asc`
- **Purpose:** Protected DSA fixture.
- **Important symbols/configuration:** `protected-private-key (dsa ...)`, S2K3 SHA1 AES-CBC.
- **Dependencies:** DSA + protected-key unlock support.
- **Integration role:** Ensures old DSA protected secret format remains parseable.
- **Risks:** Old algorithm + old protection.
- **Study notes:** Historical interoperability vector.

### `sources/security/gnupg/tests/openpgp/privkeys/513906BEA5A40F25C9D6EBBCEF62D0784E7235A5.key`
- **Purpose:** brainpoolP512r1 ECC private key fixture.
- **Important symbols/configuration:** Created 2024-04-23; `curve brainpoolP512r1`.
- **Dependencies:** Brainpool P512 curve support.
- **Integration role:** High-bit-length ECC coverage.
- **Risks:** Clear private scalar in repo.
- **Study notes:** Complements P256/P384 brainpool vectors.

### `sources/security/gnupg/tests/openpgp/privkeys/58FFE844087634E62440224908BDE44BEA7EB730.asc`
- **Purpose:** Protected RSA fixture (large key).
- **Important symbols/configuration:** `protected-private-key`, S2K3 SHA1 AES-CBC.
- **Dependencies:** Large-MPI RSA + protected-key decrypt path.
- **Integration role:** Stresses parser on longer protected blobs.
- **Risks:** Legacy KDF/cipher.
- **Study notes:** Good for performance and boundary tests.

### `sources/security/gnupg/tests/openpgp/privkeys/6E6B7ED0BD4425018FFC54F3921D5467A3AE00EB.asc`
- **Purpose:** Protected RSA fixture.
- **Important symbols/configuration:** S2K3 SHA1 AES-CBC; protected timestamp metadata.
- **Dependencies:** Same protected-key stack as other RSA protected vectors.
- **Integration role:** Expands protected RSA corpus.
- **Risks:** Legacy protection method.
- **Study notes:** Useful in fuzz/regression sets due long payload.

### `sources/security/gnupg/tests/openpgp/privkeys/6EC551A7895031EE4543A1C789E16E6A6C229CFC.key`
- **Purpose:** Kyber1024 private key fixture (post-quantum).
- **Important symbols/configuration:** `private-key (kyber1024 (p ...)(s ...))`; very large parameter blocks.
- **Dependencies:** PQC key type support and large-object parsing.
- **Integration role:** Validates non-classical secret-key serialization/import.
- **Risks:** Massive fixture size can impact test runtime/memory.
- **Study notes:** Track separately from classic OpenPGP curves/algorithms.

### `sources/security/gnupg/tests/openpgp/privkeys/702F599E35E6E0BE68E6FDF25D887229D42780F7.key`
- **Purpose:** brainpoolP384r1 ECC fixture.
- **Important symbols/configuration:** Created 2024-04-23, `q/d`.
- **Dependencies:** ECC brainpool support.
- **Integration role:** Modern generated vector for deterministic tests.
- **Risks:** Clear secret key material.
- **Study notes:** Pair with other brainpool files for curve-family coverage.

### `sources/security/gnupg/tests/openpgp/privkeys/76F7E2B35832976B50A27A282D9B87E44577EB66.asc`
- **Purpose:** Protected DSA fixture.
- **Important symbols/configuration:** DSA in protected wrapper; S2K3 SHA1 AES-CBC.
- **Dependencies:** DSA secret-key decrypt/import path.
- **Integration role:** Legacy protected DSA compatibility.
- **Risks:** Weak legacy primitives retained for compatibility tests only.
- **Study notes:** Good for testing old timestamp/protected-at metadata parsing.

### `sources/security/gnupg/tests/openpgp/privkeys/7C31A4A632A49C4E8B1C8CBA53976ADFF714510F.key`
- **Purpose:** Kyber1024 fixture (second large PQ vector).
- **Important symbols/configuration:** Huge `p/s` data blocks; Created 2024-04-23.
- **Dependencies:** PQ key parser and memory-safe large-field handling.
- **Integration role:** Confirms reproducible handling across independent Kyber vectors.
- **Risks:** Large fixture can bloat repo/tests.
- **Study notes:** Useful for serialization round-trip and corruption tests.

### `sources/security/gnupg/tests/openpgp/privkeys/7E201E28B6FEB2927B321F443205F4724EBE637E.asc`
- **Purpose:** Protected ElGamal fixture.
- **Important symbols/configuration:** `protected-private-key (elg ...)`, S2K3 SHA1 AES-CBC.
- **Dependencies:** ElGamal + protected-key decode.
- **Integration role:** Legacy protected ElGamal regression path.
- **Risks:** Very old crypto profile.
- **Study notes:** Covers algorithm/protection combination not common in modern keys.

### `sources/security/gnupg/tests/openpgp/privkeys/891067FFFC6D67D37BD4BFC399191C5F3989D1B5.key`
- **Purpose:** Curve25519 fixture from 2022 set.
- **Important symbols/configuration:** `curve Curve25519`, `flags djb-tweak`.
- **Dependencies:** X25519 handling.
- **Integration role:** Older-but-modern ECC vector continuity.
- **Risks:** Clear secret scalar.
- **Study notes:** Compare created dates to track fixture generations.

### `sources/security/gnupg/tests/openpgp/privkeys/8B2E1355C97C34E0AC1CBC9DFDF2526BFE8990A7.key`
- **Purpose:** Kyber768 private key fixture.
- **Important symbols/configuration:** `private-key (kyber768 (p ...)(s ...))`.
- **Dependencies:** PQC variant support (768 parameter set).
- **Integration role:** Complements Kyber1024 vectors for parameter-set coverage.
- **Risks:** Large cleartext secret data.
- **Study notes:** Verify code paths discriminate kyber768 vs kyber1024 correctly.

### `sources/security/gnupg/tests/openpgp/privkeys/8B5ABF3EF9EB8D96B91A0B8C2C4401C91C834C34.asc`
- **Purpose:** Unprotected ElGamal fixture.
- **Important symbols/configuration:** `private-key (elg ...)`.
- **Dependencies:** ElGamal secret-key parsing.
- **Integration role:** Legacy unprotected ElGamal test vector.
- **Risks:** Exposed private parameter.
- **Study notes:** Pair with protected ElGamal (`7E20...`, `A074...`) for contrast.

### `sources/security/gnupg/tests/openpgp/privkeys/8F9ABF3E5BBFC50D168DD524EB8F7263E7B33859.key`
- **Purpose:** X448 ECC fixture.
- **Important symbols/configuration:** `curve X448`, `q/d`.
- **Dependencies:** X448 support in ECC backend.
- **Integration role:** Modern high-security curve parsing test.
- **Risks:** Clear private scalar.
- **Study notes:** Important non-25519 modern curve coverage.

### `sources/security/gnupg/tests/openpgp/privkeys/9D7CD8F53F2F14C3E2177D1E9D1D11F39513A4A4.asc`
- **Purpose:** Unprotected NIST P-256 ECC fixture.
- **Important symbols/configuration:** `curve NIST P-256`.
- **Dependencies:** ECC named-curve parser.
- **Integration role:** Additional P-256 vector for import/signing tests.
- **Risks:** Private scalar exposed.
- **Study notes:** Compare with `449E...` to detect parser assumptions.

### `sources/security/gnupg/tests/openpgp/privkeys/A0747D5F9425E6664F4FFBEED20FBCA79FDED2BD.asc`
- **Purpose:** Protected ElGamal fixture.
- **Important symbols/configuration:** S2K3 SHA1 AES-CBC, protected timestamp.
- **Dependencies:** Legacy protected secret-key logic.
- **Integration role:** Ensures old ElGamal protected keys still parse/unlock.
- **Risks:** Old protection scheme; test-only acceptable.
- **Study notes:** Good interoperability sample with GnuPG 1.x-era material.

### `sources/security/gnupg/tests/openpgp/privkeys/A1598F57316F7FEC3F946895E35A7D2EAE8D3A13.key`
- **Purpose:** Kyber1024 fixture.
- **Important symbols/configuration:** Large `p/s` arrays, Created 2024-04-19.
- **Dependencies:** PQ key serialization/parser.
- **Integration role:** Modern PQ regression input.
- **Risks:** Size/complexity may hide parser edge bugs.
- **Study notes:** Use for load/perf + validation tests.

### `sources/security/gnupg/tests/openpgp/privkeys/A1ABFD89944870D04039D40C218EE127254AEEE9.key`
- **Purpose:** brainpoolP512r1 ECC fixture.
- **Important symbols/configuration:** `q/d`, Created 2024-04-23.
- **Dependencies:** brainpool P512 support.
- **Integration role:** Confirms import for large brainpool curve key.
- **Risks:** Clear private scalar.
- **Study notes:** Similar class as `5139...`; useful duplicate-family coverage.

### `sources/security/gnupg/tests/openpgp/privkeys/A2832820DC9F40751BDCD375BB0945BA33EC6B4C.asc`
- **Purpose:** Unprotected RSA fixture.
- **Important symbols/configuration:** `private-key (rsa ...)`.
- **Dependencies:** RSA secret-key parse path.
- **Integration role:** Additional RSA vector diversity.
- **Risks:** Embedded private CRT fields.
- **Study notes:** Good candidate for round-trip encode/decode checks.

### `sources/security/gnupg/tests/openpgp/privkeys/A87B85D88DB8B2B5A62A9958C8F2878F49605D09.key`
- **Purpose:** brainpoolP256r1 ECC fixture.
- **Important symbols/configuration:** Created 2024-04-23, `curve brainpoolP256r1`.
- **Dependencies:** brainpool P256 support.
- **Integration role:** Lower-bit brainpool coverage.
- **Risks:** Clear private scalar.
- **Study notes:** Completes brainpool P256/P384/P512 span in this set.

### `sources/security/gnupg/tests/openpgp/privkeys/ADE710D74409777B7729A7653373D820F67892E0.asc`
- **Purpose:** Unprotected RSA fixture.
- **Important symbols/configuration:** `private-key (rsa ...)`.
- **Dependencies:** RSA parser/import.
- **Integration role:** Regression vector for classic RSA secret parsing.
- **Risks:** Secret key components in plaintext.
- **Study notes:** Can be paired with protected RSA files to test policy differences.

### `sources/security/gnupg/tests/openpgp/privkeys/B2BAA7144303DF19BB6FDE23781DD3FDD97918D4.asc`
- **Purpose:** Protected RSA fixture.
- **Important symbols/configuration:** S2K3 SHA1 AES-CBC and protected timestamp.
- **Dependencies:** Protected-key decryption and integrity checks.
- **Integration role:** Legacy protected RSA compatibility coverage.
- **Risks:** Old crypto scheme retained for backwards tests.
- **Study notes:** Large blob useful for robustness/fuzz seed material.

### `sources/security/gnupg/tests/openpgp/privkeys/C6A6390E9388CDBAD71EAEA698233FE5E04F001E.asc`
- **Purpose:** Unprotected RSA fixture with full parameter set.
- **Important symbols/configuration:** `rsa` with visible multi-component structure (including CRT params).
- **Dependencies:** RSA MPI parser.
- **Integration role:** Strong parser coverage for richer RSA s-expression layouts.
- **Risks:** Full secret set in clear.
- **Study notes:** Good reference for complete RSA private-key form.

### `sources/security/gnupg/tests/openpgp/privkeys/C905D0AB6AE9655C5A35975939997BBF3325D6DD.asc`
- **Purpose:** Protected Ed25519 fixture.
- **Important symbols/configuration:** `ecc`, `curve Ed25519`, `flags eddsa`, wrapped with S2K3 SHA1 AES-CBC.
- **Dependencies:** EdDSA + protected-key unlock pipeline.
- **Integration role:** Tests protected modern ECC secret format.
- **Risks:** Legacy protection method despite modern curve.
- **Study notes:** Important cross of modern key type + old protection envelope.

### `sources/security/gnupg/tests/openpgp/privkeys/CEFC51AF91F68A2904FBFF62C4F075A4785B803F.asc`
- **Purpose:** Unprotected RSA fixture.
- **Important symbols/configuration:** `private-key (rsa ...)`.
- **Dependencies:** RSA parsing/import/signing test paths.
- **Integration role:** Additional deterministic RSA vector.
- **Risks:** Clear secret key material.
- **Study notes:** Use to verify multi-vector consistency in RSA tests.

### `sources/security/gnupg/tests/openpgp/privkeys/CF60965BF51F67CF80DECE853E0D2D343468571D.asc`
- **Purpose:** Protected RSA fixture.
- **Important symbols/configuration:** S2K3 SHA1 AES-CBC, `protected-at`.
- **Dependencies:** Legacy protected secret-key handling.
- **Integration role:** Expands regression set for protected RSA parsing/decryption.
- **Risks:** Weak historical protection parameters by modern standards.
- **Study notes:** Suitable for stress and malformed-input derivative tests.

### `sources/security/gnupg/tests/openpgp/privkeys/D54E9B75C3541D95C45E430DAC9645E9FB62C668.key`
- **Purpose:** brainpoolP256r1 ECC fixture.
- **Important symbols/configuration:** Created 2024-04-23, `q/d`.
- **Dependencies:** brainpool P256 ECC engine.
- **Integration role:** Modern ECC regression vector.
- **Risks:** Plain private scalar.
- **Study notes:** Similar role as `A87B...`, offers key diversity.

### `sources/security/gnupg/tests/openpgp/privkeys/D69102E0F5AC6B6DB8E4D16DA8E18CF46D88CAE3.asc`
- **Purpose:** Unprotected RSA fixture.
- **Important symbols/configuration:** `private-key (rsa ...)`, large modulus class.
- **Dependencies:** RSA key parse/validation.
- **Integration role:** Coverage for another full RSA secret instance.
- **Risks:** Exposed key components.
- **Study notes:** Good candidate for import/sign round-trip tests.

### `sources/security/gnupg/tests/openpgp/privkeys/DC60E0AE48E0F14E8FD7C9C36E18C6651E99BA93.key`
- **Purpose:** Ed25519 fixture (2024).
- **Important symbols/configuration:** `curve Ed25519`, `flags eddsa`.
- **Dependencies:** EdDSA key handling.
- **Integration role:** Modern unprotected Ed25519 test input.
- **Risks:** Clear private scalar.
- **Study notes:** Pair with protected Ed25519 (`C905...`) for import-mode contrast.

### `sources/security/gnupg/tests/openpgp/privkeys/DF00E361D34F80868D06879AC21D7A7D4E4FAD76.asc`
- **Purpose:** Protected RSA fixture.
- **Important symbols/configuration:** S2K3 SHA1 AES-CBC; long protected payload.
- **Dependencies:** Protected RSA decryption/parser robustness.
- **Integration role:** Stress vector in protected-key corpus.
- **Risks:** Old protection suite and large parsing surface.
- **Study notes:** Useful for failure-mode testing (truncation/corruption).

### `sources/security/gnupg/tests/openpgp/privkeys/EAD718DCE3D2F33A20BFC8BA617844DEF3FFAF3A.key`
- **Purpose:** Kyber768 fixture.
- **Important symbols/configuration:** `private-key (kyber768 (p ...)(s ...))`.
- **Dependencies:** PQ parser and algorithm dispatch.
- **Integration role:** Post-quantum parameter-set coverage.
- **Risks:** Large in-repo secret-like blobs.
- **Study notes:** Compare with `8B2E...` for kyber768 consistency.

### `sources/security/gnupg/tests/openpgp/privkeys/EB33B687EB8581AB64D04852A54453E85F3DF62D.asc`
- **Purpose:** Unprotected Curve25519 fixture.
- **Important symbols/configuration:** `curve Curve25519`, `flags djb-tweak`.
- **Dependencies:** X25519-style key support.
- **Integration role:** Armored counterpart to `.key` Curve25519 vectors.
- **Risks:** Plain private scalar.
- **Study notes:** Useful for armored-vs-plain fixture format comparison.

### `sources/security/gnupg/tests/openpgp/privkeys/F27FC04CB01723A4CB6F5399F7B86CCD82C0169C.key`
- **Purpose:** Ed25519 fixture from 2022 set.
- **Important symbols/configuration:** `curve Ed25519`, `flags eddsa`.
- **Dependencies:** EdDSA backend.
- **Integration role:** Historical modern-ECC test vector.
- **Risks:** Unprotected secret value.
- **Study notes:** Helps ensure compatibility across fixture generations.

### `sources/security/gnupg/tests/openpgp/privkeys/F5DB116462B7BD2FA83A4453C4DFA2AE8604FB59.key`
- **Purpose:** Ed25519 fixture (2024).
- **Important symbols/configuration:** `q/d` with eddsa flags.
- **Dependencies:** Ed25519 parser/sign path.
- **Integration role:** Additional modern ECC secret-key coverage.
- **Risks:** Clear private scalar in source.
- **Study notes:** Good for deterministic sign/verify test pairing.

### `sources/security/gnupg/tests/openpgp/privkeys/FD692BD59D6640A84C8422573D469F84F3B98E53.asc`
- **Purpose:** Unprotected DSA fixture.
- **Important symbols/configuration:** `private-key (dsa ...)` legacy format.
- **Dependencies:** DSA parser and bigint handling.
- **Integration role:** Legacy unprotected DSA regression coverage.
- **Risks:** Deprecated algorithm + exposed secret exponent.
- **Study notes:** Useful for validating continued backward compatibility behavior.

### Cross-cutting observations (for this work item)
- **Purpose of the folder slice:** Secret-key fixtures for OpenPGP parser/import/protection regression tests across legacy, modern ECC, and PQC algorithms.
- **Key dependency pattern:** GnuPG test harness + s-expression decoder + OpenPGP protected-key unwrapping (`openpgp-s2k3-sha1-aes-cbc` appears repeatedly).
- **Primary risk theme:** All files intentionally contain private key material; safe only in controlled test contexts.
- **Study focus:** Separate by `private-key` vs `protected-private-key`, then by algorithm family (`RSA/DSA/ElGamal`, `Ed25519/Curve25519/X448/Brainpool/NIST`, `Kyber768/1024`) to understand coverage intent.

