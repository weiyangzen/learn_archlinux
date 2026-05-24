# Research: sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_set_pqg_dsaparam.c

Source group: `group-020243-677df9bf28c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work Item `group-020243-677df9bf28c8`

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_decrypt_key.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_decrypt_key.c)
- Purpose: decrypts a short symmetric key blob produced by `dsa_encrypt_key` using a private DSA key.
- Important symbols/config: `dsa_decrypt_key`, `LTC_MDSA`, ASN.1 layout `{hash OID, g_pub INTEGER, masked_key OCTET STRING}`, `PK_PRIVATE` check.
- Dependencies: `der_decode_sequence`, `find_hash_oid`, `dsa_shared_secret`, `hash_memory`, `mp_*`, `XMALLOC/XFREE`.
- Integration role: receiver-side unwrap for LibTomCrypt’s DSA-based key transport path.
- Risks: no explicit subgroup/public-element validation on decoded `g_pub` here; XOR “encryption” depends entirely on derived secret hash quality and correct pairing.
- Study notes: buffer sizing and overflow handling are careful; stack wiping only happens if `LTC_CLEAN_STACK` is enabled.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_encrypt_key.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_encrypt_key.c)
- Purpose: wraps a small symmetric key for a DSA public key recipient.
- Important symbols/config: `dsa_encrypt_key`, `prng_is_valid`, `hash_is_valid`, `inlen <= hash_descriptor[hash].hashsize`, ephemeral `g_priv/g_pub`.
- Dependencies: PRNG descriptor, hash descriptor/OID tables, `rand_bn_upto`, `dsa_shared_secret`, DER sequence encoder.
- Integration role: sender-side companion to `dsa_decrypt_key`.
- Risks: this is nonstandard “DSA encryption” (not DSA signing); message size is capped by hash output; security relies on fresh ephemeral randomness.
- Study notes: output ASN.1 includes hash OID so decrypt side can auto-select hash.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_export.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_export.c)
- Purpose: serializes DSA keys in either legacy LTC format or standard DER/SPKI format.
- Important symbols/config: `dsa_export`, `PK_STD` flag, `PK_PUBLIC`/`PK_PRIVATE`, legacy bit flag (`0` public, `1` private).
- Dependencies: `der_encode_sequence_multi`, `der_encode_integer`, `der_encode_subject_public_key_info`, `PKA_DSA`.
- Integration role: persistence/interoperability path for generated/imported keys.
- Risks: private export is plaintext key material; callers must provide external protection.
- Study notes: standard public export builds SPKI with DSA params in algorithm parameters and `y` as subject public key.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_free.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_free.c)
- Purpose: releases all big integers in `dsa_key`.
- Important symbols/config: `dsa_free`, `mp_cleanup_multi`, resets `key->type` and `key->qord`.
- Dependencies: MP backend cleanup helpers.
- Integration role: common error-path and normal teardown utility across DSA APIs.
- Risks: assumes key fields were initialized consistently.
- Study notes: minimal and central to avoid leaks across many failure branches.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_generate_key.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_generate_key.c)
- Purpose: generates private/public key pair (`x`,`y`) from already-set parameters (`p`,`q`,`g`).
- Important symbols/config: `dsa_generate_key`, `rand_bn_upto(key->q)`, `y = g^x mod p`, sets `PK_PRIVATE`.
- Dependencies: PRNG and MP exponentiation.
- Integration role: second phase after parameter generation/import.
- Risks: quality/availability of PRNG is critical.
- Study notes: does not allocate/init `key` fields; expects caller prepared them.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_generate_pqg.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_generate_pqg.c)
- Purpose: generates DSA domain parameters `p,q,g` (internal `_dsa_make_params`) and initializes key container.
- Important symbols/config: FIPS-186-4 style flow, size guards (`LTC_MDSA_MAX_GROUP`, `LTC_MDSA_DELTA`), hash selection (`sha256/384/512` by `N`), MR test counts with/without Lucas.
- Dependencies: PRNG reads, hash registration/usage, extensive `mp_*` arithmetic/primality operations, `dsa_free` on failure.
- Integration role: foundational parameter generation used by `dsa_make_key`.
- Risks: expensive loops, probabilistic primality only, and hash registration side effects in global hash table.
- Study notes: implements both prime generation and unverifiable generator generation (`g = h^((p-1)/q) mod p`, `g != 1`).

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_import.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_import.c)
- Purpose: parses DSA keys from legacy LTC encoding and standard DER/SPKI forms.
- Important symbols/config: `dsa_import`, legacy BIT STRING flag probe, standard private sequence with version `0`, standard public via `der_decode_subject_public_key_info(PKA_DSA)`.
- Dependencies: DER decoders, ASN.1 list helpers, validation helpers `dsa_int_validate_pqg/xy`.
- Integration role: inbound interoperability path before signing/verifying/encrypting/decrypting.
- Risks: only “quick” structural checks for `p,q,g` on import (no primality test here); stronger check requires `dsa_verify_key`.
- Study notes: sets `qord` from `q` size and frees entire key on any parse/validation failure.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_make_key.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_make_key.c)
- Purpose: legacy convenience API to generate full DSA key material in one call.
- Important symbols/config: `dsa_make_key` calls `dsa_generate_pqg` then `dsa_generate_key`.
- Dependencies: both generation routines.
- Integration role: compatibility wrapper for older API users.
- Risks: if second stage fails, caller must still handle partially initialized/freed state per callee behavior.
- Study notes: very thin orchestrator; behavior is entirely inherited from called functions.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_set.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_set.c)
- Purpose: imports raw numeric parameters (`p,q,g`) and raw key part (`x` or `y`).
- Important symbols/config: `dsa_set_pqg`, `dsa_set_key`, requires `key` MP fields present for `dsa_set_key`, validates via `dsa_int_validate_*`.
- Dependencies: MP binary readers, exponentiation, validation helpers, `dsa_free`.
- Integration role: low-level embedding path when key components come from non-DER sources.
- Risks: `dsa_set_key` frees whole key on failure, which may surprise callers expecting to keep prior `p,q,g`.
- Study notes: private key path recomputes `y = g^x mod p`; public key path trusts provided `y` then validates subgroup membership.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_set_pqg_dsaparam.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_set_pqg_dsaparam.c)
- Purpose: loads `p,q,g` from DER `dsaparam` blob (OpenSSL-compatible sequence of integers).
- Important symbols/config: `dsa_set_pqg_dsaparam`, DER sequence decode of `p,q,g`, sets `qord`.
- Dependencies: DER decoder, MP init, `dsa_int_validate_pqg`, `dsa_free`.
- Integration role: convenience bridge from `openssl dsaparam` output into LibTomCrypt key struct.
- Risks: quick validation only; no primality test in this path.
- Study notes: suitable for parameter import before calling `dsa_generate_key`/`dsa_set_key`.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_shared_secret.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_shared_secret.c)
- Purpose: computes modular exponentiation shared secret `base^private mod p`.
- Important symbols/config: `dsa_shared_secret`, output-length contract via `outlen`, `CRYPT_BUFFER_OVERFLOW`.
- Dependencies: `mp_exptmod`, MP serialization.
- Integration role: shared primitive used by DSA key wrap encrypt/decrypt functions.
- Risks: does not validate `base` domain/subgroup membership; callers must ensure safe inputs.
- Study notes: writes minimal-length big-endian result (not fixed-width padded to `p` size).

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_sign_hash.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_sign_hash.c)
- Purpose: creates DSA signatures, both raw `(r,s)` and DER-encoded.
- Important symbols/config: `dsa_sign_hash_raw`, `dsa_sign_hash`, nonce `k` generation with retries, checks `key->type == PK_PRIVATE`, truncates hash to `key->qord` bytes.
- Dependencies: PRNG, MP inverse/mod math, DER encoder.
- Integration role: signing path for higher-level consumers.
- Risks: nonce generation must be strong; byte-based truncation may differ from strict bit-level truncation wording in standards.
- Study notes: `buf` allocation is effectively unused except optional zeroization/free, suggesting legacy residue.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_verify_hash.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_verify_hash.c)
- Purpose: verifies DSA signatures from raw `(r,s)` or DER signature blob.
- Important symbols/config: `dsa_verify_hash_raw`, `dsa_verify_hash`, range checks for `r,s`, `*stat` result contract, strict DER length re-check via `der_length_sequence`.
- Dependencies: MP inverse/exponent/mod ops, DER decoder.
- Integration role: signature validation counterpart to signing.
- Risks: same byte-truncation nuance for hash processing as signing path.
- Study notes: invalid signature is usually `CRYPT_OK` with `*stat=0`; malformed inputs can return decode/packet errors.

### FILE: [sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_verify_key.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/pk/dsa/dsa_verify_key.c)
- Purpose: full and partial DSA key validation helpers.
- Important symbols/config: `dsa_verify_key` (composite), `dsa_int_validate_primes`, `dsa_int_validate_pqg`, `dsa_int_validate_xy`, constants `LTC_MILLER_RABIN_REPS`, `LTC_MDSA_DELTA`.
- Dependencies: MP primality tests, modular arithmetic/exponentiation.
- Integration role: authoritative validation layer used post-import/set or for explicit key sanity checks.
- Risks: primality testing cost can be high for large params; partial validators can be misused if callers assume they imply full validation.
- Study notes: public-only validation uses subgroup test `y^q mod p == 1`; private validation also checks `y == g^x mod p`.

