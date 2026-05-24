# Research: sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_sign_saltlen_get.c

Source group: `group-020246-50ca5b85302f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_decrypt_key.c`
- **Purpose:** High-level RSA decryption entrypoint (`rsa_decrypt_key_ex`) that does raw private RSA operation, then removes PKCS#1 padding (OAEP or v1.5).
- **Key symbols/config:** `LTC_MRSA`, `LTC_PKCS_1_OAEP`, `LTC_PKCS_1_V1_5`, `hash_is_valid`, `pkcs_1_oaep_decode`, `pkcs_1_v1_5_decode`, `ltc_mp.rsa_me`.
- **Dependencies:** Multi-precision backend (`mp_count_bits`, `mp_unsigned_bin_size`), heap allocators (`XMALLOC/XFREE`), RSA math dispatch (`ltc_mp`), padding decoders.
- **Integration role:** Used by higher-level consumers needing RSA private-key unwrap/decrypt with standard padding validation and `stat` validity reporting.
- **Risks/edge cases:** Requires `inlen == modulus_bytelen`; returns `CRYPT_OK` even when padding check fails (via `*stat=0`), so caller must inspect `stat`; temp plaintext exists in heap buffer until freed (no explicit wipe here).
- **Study notes:** Distinguishes transport/parsing errors vs cryptographic invalidity; OAEP path enforces hash registration, v1.5 path does not.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_encrypt_key.c`
- **Purpose:** High-level RSA encryption (`rsa_encrypt_key_ex`) that pads plaintext (OAEP or v1.5) then applies public exponentiation.
- **Key symbols/config:** `prng_is_valid`, `hash_is_valid` (OAEP only), `pkcs_1_oaep_encode`, `pkcs_1_v1_5_encode`, `ltc_mp.rsa_me(...PK_PUBLIC...)`.
- **Dependencies:** PRNG subsystem, hash registry, PKCS#1 encoders, multiprecision key size helpers.
- **Integration role:** Common API for encrypting short payloads/symmetric keys under RSA public key.
- **Risks/edge cases:** Caller must provide output buffer at least modulus size; OAEP requires valid hash+PRNG, v1.5 only PRNG; no explicit plaintext size check here (delegated to padding encoder).
- **Study notes:** Final RSA op is in-place on `out`, matching pad-then-encrypt workflow.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_export.c`
- **Purpose:** Serializes RSA keys into DER forms (`RSAPrivateKey`, `RSAPublicKey`, optional SPKI wrapper for `PK_STD`).
- **Key symbols/config:** `rsa_export`, `PK_PRIVATE`, `PK_PUBLIC`, `PK_STD`, `der_encode_sequence_multi`, `der_encode_subject_public_key_info`.
- **Dependencies:** ASN.1 DER encoder stack, mp integer fields in `rsa_key`, transient heap buffer for SPKI mode.
- **Integration role:** Bridge from internal key struct to interoperable key blobs used by files/certs/protocols.
- **Risks/edge cases:** Private export rejected when key instance is not private; SPKI temporary size estimate is heuristic; error path relies on `goto finish` cleanup correctness.
- **Study notes:** Public export supports both raw PKCS#1 `{N,e}` and X.509 SubjectPublicKeyInfo wrapping via `PK_STD`.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_exptmod.c`
- **Purpose:** Core RSA modular exponentiation engine (`rsa_exptmod`) for both public and private operations, including CRT optimization and optional hardening.
- **Key symbols/config:** `LTC_RSA_BLINDING`, `LTC_RSA_CRT_HARDENING`, `PK_PRIVATE/PK_PUBLIC`, `mp_exptmod`, CRT params (`p,q,dP,dQ,qP`).
- **Dependencies:** Big-int primitives, randomness (`mp_rand`) for blinding, modular inverse/mul/mod ops, cleanup routines.
- **Integration role:** Low-level primitive used directly/indirectly by encrypt/decrypt/sign/verify paths through `ltc_mp.rsa_me`.
- **Risks/edge cases:** Input must be `< N`; correctness/security depends on backend mp operations; blinding can fail if random inversion mod `N` fails; no constant-time guarantees visible at this layer.
- **Study notes:** If CRT params are absent, falls back to full `d` exponentiation; CRT hardening re-encrypts and compares against input to detect faults.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_free.c`
- **Purpose:** Releases RSA key big-int components.
- **Key symbols/config:** `rsa_free`, `mp_cleanup_multi`, `LTC_ARGCHKVD`.
- **Dependencies:** Multiprecision cleanup API.
- **Integration role:** Standard teardown utility used by import/generation/error paths to avoid leaks.
- **Risks/edge cases:** Assumes key fields are mp-managed objects; no explicit zeroization policy shown here beyond backend cleanup behavior.
- **Study notes:** Frees full private/public field set unconditionally.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_get_size.c`
- **Purpose:** Returns RSA modulus size in bytes.
- **Key symbols/config:** `rsa_get_size`, returns `INT_MAX` on error, `mp_unsigned_bin_size(key->N)`.
- **Dependencies:** Multiprecision size helper.
- **Integration role:** Utility for callers sizing signature/ciphertext buffers and PSS salt bounds.
- **Risks/edge cases:** `INT_MAX` sentinel requires caller-side validation; return type `int` may constrain extremely large keys.
- **Study notes:** Very thin wrapper with null-arg guard.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_import.c`
- **Purpose:** Imports RSA public/private keys from PKCS#1 or SPKI DER.
- **Key symbols/config:** `rsa_import`, `der_decode_subject_public_key_info`, `der_decode_sequence_multi`, multi-prime rejection (`N==1` path).
- **Dependencies:** ASN.1 decoders, temporary decode buffer, mp init/clear APIs.
- **Integration role:** Main parser from serialized key material into `rsa_key`.
- **Risks/edge cases:** Encrypted PKCS#8 not handled here (separate file); behavior relies on probing decode variants; supports only two-prime private keys.
- **Study notes:** Detects private key via first integer/version `0`; public key via `{N,e}` structure or SPKI unwrap.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_import_pkcs8.c`
- **Purpose:** Imports PKCS#8 private RSA keys (unencrypted only in current implementation).
- **Key symbols/config:** `rsa_import_pkcs8`, `pk_get_oid(PKA_RSA)`, ASN.1 sequence descriptors, encrypted branch returns `CRYPT_PK_INVALID_TYPE`.
- **Dependencies:** OID lookup, DER sequence decoder, mp init/cleanup, `rsa_free` on error.
- **Integration role:** Specialized parser for PKCS#8 PrivateKeyInfo containers.
- **Risks/edge cases:** Password/decryption params are accepted but ignored; encrypted PKCS#8 explicitly unimplemented; strict RSA OID match required.
- **Study notes:** Parses outer PKCS#8, then decodes embedded PKCS#1 private key integers into CRT-capable key object.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_import_x509.c`
- **Purpose:** Extracts RSA public key from an X.509 certificate DER blob.
- **Key symbols/config:** `rsa_import_x509`, `der_decode_sequence_flexi`, tree walk for `AlgorithmIdentifier + BIT STRING`, `der_decode_subject_public_key_info`.
- **Dependencies:** Flexible ASN.1 parser/tree API, temp buffer, DER public-key decoder, `rsa_free`.
- **Integration role:** Certificate-to-key bridge for signature verification workflows.
- **Risks/edge cases:** Relies on structural traversal heuristics; malformed/unusual cert layouts may fail; only RSA OID path supported.
- **Study notes:** Walks decoded ASN.1 tree until SPKI-like pattern is found, then decodes `{N,e}`.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_make_key.c`
- **Purpose:** Generates RSA private keypair with CRT parameters.
- **Key symbols/config:** `rsa_make_key`, `rand_prime`, public exponent `e` constraints (odd, >=3), `mp_lcm`, `mp_invmod`, `dP/dQ/qP` derivation.
- **Dependencies:** PRNG validation, prime generation, big-int arithmetic, `rsa_free` cleanup.
- **Integration role:** Key provisioning path for runtime/generated RSA keys.
- **Risks/edge cases:** Depends on PRNG quality; no explicit `p != q` check visible; comments around p/q minus-one assignments are slightly confusing though code computes both.
- **Study notes:** Uses `lcm(p-1,q-1)` for private exponent derivation; precomputes CRT parameters for faster private ops.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_set.c`
- **Purpose:** Constructs RSA key fields from raw byte arrays (`N,e,d`), optionally adds factors and CRT params.
- **Key symbols/config:** `rsa_set_key`, `rsa_set_factors`, `rsa_set_crt_params`, `CRYPT_PK_TYPE_MISMATCH` for non-private augmentation.
- **Dependencies:** mp init and `mp_read_unsigned_bin`, `rsa_free` for error rollback.
- **Integration role:** Programmatic key assembly API when DER parsers are not used.
- **Risks/edge cases:** Minimal semantic validation (e.g., consistency of N with p*q not checked here); caller can create incomplete private keys unless later completed.
- **Study notes:** Split design allows staged loading: base key first, then optional CRT optimization material.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_sign_hash.c`
- **Purpose:** Creates RSA signatures over hash input using PSS, PKCS#1 v1.5, or v1.5 raw-hash mode (`V1_5_NA1`).
- **Key symbols/config:** `rsa_sign_hash_ex`, padding modes, `pkcs_1_pss_encode`, `pkcs_1_v1_5_encode`, ASN.1 `DigestInfo` construction for v1.5.
- **Dependencies:** Hash descriptor table (OID availability), PRNG for PSS salt/randomized encoding, DER encoder, RSA private exponentiation.
- **Integration role:** High-level signing API used by protocol/certificate signing code.
- **Risks/edge cases:** `V1_5_NA1` bypasses hash OID encapsulation; hash OID absence causes failure for strict v1.5 mode; buffer sizing must match modulus.
- **Study notes:** v1.5 path dynamically builds DigestInfo DER, then EMSA pads before private RSA op.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_sign_saltlen_get.c`
- **Purpose:** Computes maximum permissible PSS salt length for a key/hash combination.
- **Key symbols/config:** `rsa_sign_saltlen_get_max_ex`, `rsa_get_size`, `hash_descriptor[hash_idx].hashsize`.
- **Dependencies:** Hash registry validation, key size utility.
- **Integration role:** Helper for safe/default salt selection prior to PSS signing.
- **Risks/edge cases:** Returns `INT_MAX` on invalid inputs; no floor check after subtraction (caller should ensure non-negative practical value).
- **Study notes:** Implements classic bound `emLen - hLen - 2` in bytes.

### `sources/gaming/wine/libs/tomcrypt/src/pk/rsa/rsa_verify_hash.c`
- **Purpose:** Verifies RSA signatures for PSS and PKCS#1 v1.5 variants.
- **Key symbols/config:** `rsa_verify_hash_ex`, `*stat` validity output, `pkcs_1_pss_decode`, `pkcs_1_v1_5_decode`, DigestInfo ASN.1 decode/legacy fallback.
- **Dependencies:** RSA public exponentiation, hash descriptor OIDs, DER decoder, temporary buffers.
- **Integration role:** Main verification API for certificate/protocol signature checks.
- **Risks/edge cases:** Requires `siglen == modulus_bytelen`; returns `CRYPT_OK` with `*stat=0` for invalid signature; PSS path handles `modulus_bitlen % 8 == 1` offset nuance; potential sensitivity to parser strictness.
- **Study notes:** v1.5 mode validates OID + hash bytes; `V1_5_NA1` compares decoded payload directly to provided hash bytes.

