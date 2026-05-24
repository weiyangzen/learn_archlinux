# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_dsa_rfc6979.txt

Source group: `group-027166-171cdb828037`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmac_blake.txt`
- **Purpose:** Data-driven EVP MAC vectors for keyed `BLAKE2BMAC`/`BLAKE2SMAC`, including standard and custom/salt variants.
- **Important symbols/config:** `MAC`, `Key`, `Input`, `Output`, `OutputSize`, `BlockSize`, `Custom`, `Salt`, `Ctrl = size:*`, expected `MAC_INIT_ERROR`.
- **Dependencies:** EVP_MAC implementations for BLAKE2 in loaded provider(s); recipe parser semantics.
- **Integration role:** Validates correctness, truncation behavior, parameterization (`salt`, `custom`), and init-time validation.
- **Risks:** Policy/implementation changes in allowed output sizes or salt/custom handling will break many fixed vectors.
- **Study notes:** Includes boundary-style long inputs and explicit negative size tests for both BLAKE2b and BLAKE2s.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmac_cmac_des.txt`
- **Purpose:** CMAC with 3DES vectors, especially FIPS behavioral split before/after 3.4.0.
- **Important symbols/config:** `FIPSversion`, `Availablein = fips`, `Unapproved = 1`, `Ctrl = encrypt-check:0`, expected `MAC_INIT_ERROR`.
- **Dependencies:** CMAC provider implementation, FIPS indicator/policy logic.
- **Integration role:** Guards the 3DES-CMAC approval transition in FIPS provider.
- **Risks:** Version-gated expectations are brittle if FIPS policy toggles again.
- **Study notes:** Same input/key appears in approved/unapproved paths to isolate policy from algorithm math.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmac_common.txt`
- **Purpose:** Central MAC regression corpus for HMAC, CMAC, GMAC, KMAC (incl XOF), with provider/FIPS policy checks.
- **Important symbols/config:** `Availablein`, `FIPSversion`, `Unapproved`, `Ctrl` knobs (`size`, `xof`, `key-check`, `no-short-mac`), `Reason` strings for failures.
- **Dependencies:** Multiple EVP_MAC backends + provider gating (default/fips).
- **Integration role:** Broad conformance + policy coverage in one file; catches algorithm and compliance regressions.
- **Risks:** Very dense file; easy to miss coupling between ctrl flags and expected outcomes.
- **Study notes:** Strong KMAC coverage: long customization strings, size limits, XOF via both `XOF=1` and `Ctrl=xof:1`, plus FIPS short-output/key checks.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmac_poly1305.txt`
- **Purpose:** Poly1305 MAC correctness and edge-case arithmetic regression vectors.
- **Important symbols/config:** `MAC = Poly1305` / `Poly1305 by EVP_PKEY`, `NoReinit = 1`, many crafted overflow/reduction/carry cases.
- **Dependencies:** EVP MAC and EVP_PKEY Poly1305 paths; architecture-specific implementations.
- **Integration role:** Protects against subtle bigint/reduction bugs and backend-specific breakage.
- **Risks:** High sensitivity to implementation details; SIMD refactors can silently regress without these vectors.
- **Study notes:** Contains historical bug repro comments (IEEE754, AVX2 split cases), plus duplicated EVP_PKEY coverage for parity.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmac_siphash.txt`
- **Purpose:** SipHash MAC vectors for default and non-default output/round configurations.
- **Important symbols/config:** `Ctrl = size:*`, `Ctrl = digestsize:*` (EVP_PKEY path), `Ctrl = c-rounds:*`, `d-rounds:*`, expected init/ctrl errors.
- **Dependencies:** SipHash MAC backend in EVP MAC and EVP_PKEY wrappers.
- **Integration role:** Verifies default 2-4 rounds behavior, output length constraints, and control-plane consistency.
- **Risks:** API-path divergence (`MAC_INIT_ERROR` vs `EVPPKEYCTXCTRL_ERROR`) can mask inconsistencies.
- **Study notes:** Explicitly tests invalid 13-byte output size and non-default 4-8 rounds vector.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmac_sm3.txt`
- **Purpose:** HMAC-SM3 vector validation from GM/T and RFC2104-style cases.
- **Important symbols/config:** `MAC = HMAC`, `Algorithm = SM3`, text and hex inputs.
- **Dependencies:** SM3 digest + HMAC integration in EVP MAC.
- **Integration role:** Regional algorithm coverage for SM3 HMAC correctness.
- **Risks:** Fewer negative/pathological cases than other MAC files.
- **Study notes:** Mixes Chinese standard vectors and familiar HMAC canonical patterns (`Hi There`, `Jefe`).

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmd_blake.txt`
- **Purpose:** Digest tests for unkeyed BLAKE2s/BLAKE2b outputs and truncation.
- **Important symbols/config:** `Digest`, `OutputSize`, `DIGESTINIT_ERROR` for oversize digest length.
- **Dependencies:** EVP digest backends for BLAKE2 variants.
- **Integration role:** Confirms base digests and variable output-length validation.
- **Risks:** Comments note keyed vectors were unavailable for EVP digest path; only unkeyed digest behavior tested.
- **Study notes:** Includes RFC-known `abc` values and multi-length message coverage.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmd_md.txt`
- **Purpose:** Legacy/classic digest KATs for MD2, MD4, MD5, and composite MD5-SHA1.
- **Important symbols/config:** `Availablein = legacy` for MD2/MD4; default MD5 and MD5-SHA1 vectors.
- **Dependencies:** Legacy provider for MD2/MD4, default provider for MD5/MD5-SHA1.
- **Integration role:** Provider-routing and backward-compat digest regression checks.
- **Risks:** Legacy-provider availability/config can affect test execution.
- **Study notes:** Uses canonical RFC-style test strings.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmd_mdc2.txt`
- **Purpose:** MDC2 digest vectors, including padding mode behavior.
- **Important symbols/config:** `Digest = MDC2`, `Padding = 1/2`, `Availablein = legacy`.
- **Dependencies:** Legacy provider MDC2 implementation.
- **Integration role:** Ensures MDC2 remains stable and padding control is honored.
- **Risks:** Small vector set; may not catch deeper edge cases.
- **Study notes:** Same input tested under different `Padding` values to verify mode effect.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmd_ripemd.txt`
- **Purpose:** RIPEMD160 digest vectors across standard message set.
- **Important symbols/config:** `Availablein = legacy default` dual-provider availability.
- **Dependencies:** RIPEMD160 implementation in providers.
- **Integration role:** Confirms RIPEMD160 correctness and provider exposure.
- **Risks:** Mostly positive vectors; little failure-path coverage.
- **Study notes:** Includes standard long canonical test messages.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmd_sha.txt`
- **Purpose:** Large digest corpus: SHA1/2/3, SHAKE, KECCAK, CSHAKE, case-insensitive names, plus FIPS-version gating.
- **Important symbols/config:** `Count`/`Ncopy` stress patterns, `FIPSversion`, `Ctrl` (`function-name`, `customization`, `properties`), negative `DIGESTINIT_ERROR` for bad function names.
- **Dependencies:** EVP digest implementations across providers; FIPS 4.0+ behavior for CSHAKE naming/customization rules.
- **Integration role:** Core regression coverage for modern hash/XOF family and provider policy differences.
- **Risks:** Extremely broad file; expected outputs tightly coupled to canonical vectors and provider policy/version.
- **Study notes:** Includes KECCAK competition vectors, NIST SHAKE/cSHAKE sources, and explicit equivalence tests (empty fn/customization).

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmd_sm3.txt`
- **Purpose:** SM3 digest vectors including SM2/ZA-style long structured inputs.
- **Important symbols/config:** `Digest = SM3`, long hex payloads from drafts/GmSSL; case-insensitive digest-name checks at end.
- **Dependencies:** SM3 EVP digest implementation.
- **Integration role:** Validates SM3 correctness on both simple and protocol-structured inputs.
- **Risks:** One output includes mixed-case hex; parser must be case-insensitive for hex output comparison.
- **Study notes:** Good for studying SM3 usage in SM2 context, not just plain message hashing.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpmd_whirlpool.txt`
- **Purpose:** Whirlpool digest KATs (legacy provider).
- **Important symbols/config:** `Availablein = legacy`, includes `Count = 100000` repeated-input test.
- **Dependencies:** Whirlpool in legacy provider.
- **Integration role:** Regression guard for Whirlpool implementation and long-run accumulation behavior.
- **Risks:** Legacy-only algorithm; runtime depends on provider config.
- **Study notes:** Vector set references ISO/IEC test corpus.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppbe_pbkdf2.txt`
- **Purpose:** PBKDF2 derivation vectors via `PBE = pbkdf2` across digests and edge inputs.
- **Important symbols/config:** `iter`, `MD`, password/salt as text/hex/empty/NULL, FIPS salt-length rejection, `PBKDF2_ERROR`.
- **Dependencies:** PBKDF2 PBE path + digest backends (SHA1/2/3).
- **Integration role:** Validates derivation correctness and FIPS policy checks.
- **Risks:** Policy-sensitive expectations (`invalid salt length` in FIPS) can change with compliance rules.
- **Study notes:** Explicitly demonstrates `Password = ""` and `Password = NULL` equivalence.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppbe_pkcs12.txt`
- **Purpose:** PKCS#12 KDF (`PBE = pkcs12`) vectors for id 1/2/3 and varying iterations.
- **Important symbols/config:** `id`, `iter`, `MD = SHA1`, UCS-2-like encoded password bytes.
- **Dependencies:** PKCS12 PBE derivation implementation.
- **Integration role:** Ensures legacy PKCS#12 key/IV/MAC derivation compatibility.
- **Risks:** Encoding assumptions (password byte format) are easy to break in refactors.
- **Study notes:** Useful reference for PKCS#12 diversifier IDs and iteration effects.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppbe_scrypt.txt`
- **Purpose:** scrypt KDF vectors and memory-limit failure behavior.
- **Important symbols/config:** `N`, `r`, `p`, one high-memory test expecting `SCRYPT_ERROR`.
- **Dependencies:** scrypt PBE implementation and memory limit enforcement.
- **Integration role:** Verifies both normal derivation and safe failure on excessive memory demand.
- **Risks:** Runtime/memory-policy changes can alter expected pass/fail of large-`N` case.
- **Study notes:** Comment documents how to flip behavior with `maxmem`.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_brainpool.txt`
- **Purpose:** Extensive Brainpool EC keypair and ECDH shared-secret KATs (many curves, plus RFC 7027 sets).
- **Important symbols/config:** `PrivateKey`, `PublicKey`, `PrivPubKeyPair`, `Derive`, `PeerKey`, `SharedSecret`.
- **Dependencies:** EVP_PKEY EC/EC-DH, Brainpool curve support in providers.
- **Integration role:** Confirms key parsing, pair matching, and deterministic ECDH across Brainpool families.
- **Risks:** Very large fixture set; curve availability/policy differences can cause broad failures.
- **Study notes:** Contains two styles of vectors (`cf_` and non-`cf_`) and explicit RFC 7027 interoperability secrets.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_dh.txt`
- **Purpose:** DH derive tests with explicit peer-key validation and negative peer/domain checks.
- **Important symbols/config:** `PeerKeyValidate`, mismatched `p,g` case, too-large/too-small pubkey failures, `DERIVE_SET_PEER_ERROR`.
- **Dependencies:** EVP_PKEY DH derive path and public-key range/domain validation logic.
- **Integration role:** Protects against unsafe peer key acceptance and ensures correct shared secret derivation.
- **Risks:** Validation strictness changes can alter expected failures.
- **Study notes:** Includes `Security-Category = 0`, indicating policy metadata is tracked in test expectations.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_dsa.txt`
- **Purpose:** DSA verify/sign policy tests, keypair mismatch checks, FIPS restrictions/indicators, and keygen behavior.
- **Important symbols/config:** `DigestSign`, `DigestVerify`, `Securitycheck`, `Unapproved`, `CtrlInit` (`sign-check`, `key-check`, `digest-check`), `FIPSversion`, `KeyGen`, `ParamKey`.
- **Dependencies:** EVP_PKEY DSA ops, FIPS provider policy engine, indicator callback handling.
- **Integration role:** Enforces DSA compliance behavior across key sizes, hash choices, and FIPS versions.
- **Risks:** FIPS policy evolution (notably >=3.4.0 behavior) can invalidate many expected results.
- **Study notes:** Also includes negative parsing/signature-format checks and explicit “XOF disallowed” (`SHAKE256`) init failure.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_dsa_rfc6979.txt`
- **Purpose:** Deterministic DSA nonce (`NonceType = deterministic`) conformance against RFC 6979 vectors.
- **Important symbols/config:** Multiple digests (SHA1/224/256/384/512), fixed outputs for inputs `"sample"` and `"test"`, verify mirrors sign.
- **Dependencies:** RFC6979 deterministic nonce generation in DSA signing path.
- **Integration role:** Catches regressions in deterministic-k generation and digest-dependent signature determinism.
- **Risks:** Any nonce-generation change breaks all fixed signatures.
- **Study notes:** Includes FIPSversion >=3.6.0 case with `Security-Category = 0` annotation for SHA1.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_dsa_sigalg.txt`
- **Purpose:** DSA policy/behavior tests using explicit signature-algorithm names (e.g., `DSA-SHA256:KEY`) rather than legacy ctrl digest flow.
- **Important symbols/config:** `Sign-Message`, `Verify-Message`, `KEYOP_INIT_ERROR`, `KEYOP_MISMATCH`, FIPS indicator flags and controls.
- **Dependencies:** EVP signature-algorithm dispatch layer + DSA provider implementation.
- **Integration role:** Ensures sigalg-string API path enforces same cryptographic/policy rules as classic DSA API path.
- **Risks:** Potential drift between sigalg-dispatch and legacy operation behavior.
- **Study notes:** Mirrors much of `evppkey_dsa.txt` policy matrix, useful for comparing API-path equivalence under FIPS constraints.

