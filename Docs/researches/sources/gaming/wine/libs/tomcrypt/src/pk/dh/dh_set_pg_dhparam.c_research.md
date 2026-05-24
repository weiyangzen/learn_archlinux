# Research: sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_set_pg_dhparam.c

Source group: `group-020242-1e2caa175383`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh.c`

- **Purpose**: Defines built-in Diffie-Hellman parameter sets (`p`, `g`) and exposes `dh_get_groupsize()` helper.
- **Important symbols/config**:
  - `ltc_dh_sets[]`: static table of RFC MODP groups (768..8192 bits), conditionally compiled by `LTC_DH768`, `LTC_DH1024`, etc.
  - Ordering requirement: table must remain sorted by ascending `size` (explicit comment).
  - `dh_get_groupsize(dh_key*)`: returns `mp_unsigned_bin_size(key->prime)`.
- **Dependencies**: `tomcrypt.h`, multi-precision API (`mp_unsigned_bin_size`), `LTC_MDH`.
- **Integration role**: Central source of default group parameters used by `dh_set_pg_groupsize()`; group size helper is used to drive key-size policy in generation.
- **Risks**:
  - Optional inclusion of weak legacy groups (e.g., 768/1024) if corresponding macros enabled.
  - If set ordering is broken, group selection logic in `dh_set_pg_groupsize()` can pick wrong group.
- **Study notes**: Sentinel terminator `{0,NULL,NULL,NULL}` is used for safe iteration.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_check_pubkey.c`

- **Purpose**: Internal public-key sanity checker (`dh_check_pubkey`), not public API.
- **Important symbols/config**:
  - Validates `1 < y < p-1`.
  - Requires `y` to have at least 2 set bits (rejects trivial/sparse values like powers of two).
- **Dependencies**: MP ops (`mp_sub_d`, `mp_cmp`, `mp_cmp_d`, `mp_get_digit_count`, `mp_get_digit`, `mp_clear`), `LTC_ARGCHK`.
- **Integration role**: Called after key generation/import/set and before shared-secret computation to gate unsafe peer keys.
- **Risks**:
  - Check is lightweight; it is not a full subgroup-membership/proof-of-order validation.
  - Security assumptions depend on using safe-prime standardized groups.
- **Study notes**: Returns `CRYPT_INVALID_ARG` on malformed `y`; allocates temp `p_minus1` and always clears it.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_export.c`

- **Purpose**: Exports full DH key material (public or private) into DER ASN.1 sequence.
- **Important symbols/config**:
  - `version = 0`, 1-byte `flags` (`1` private, `0` public).
  - Private export fields: `version, flags, prime, base, x`.
  - Public export fields: `version, flags, prime, base, y`.
- **Dependencies**: `der_encode_sequence_multi`, ASN.1 type tags, DH key members.
- **Integration role**: Serialization format for persistence/interchange consumed by `dh_import`.
- **Risks**:
  - Private export includes raw private exponent `x`; caller must protect storage/transport.
  - No encryption/wrapping at this layer.
- **Study notes**: Uses shared envelope for both key types; only final integer differs (`x` vs `y`).

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_export_key.c`

- **Purpose**: Exports only key component bytes (`x` or `y`) without ASN.1 wrapper.
- **Important symbols/config**:
  - Chooses `k = key->x` for `PK_PRIVATE`, else `key->y`.
  - Size negotiation via `*outlen`; returns `CRYPT_BUFFER_OVERFLOW` with required size.
- **Dependencies**: `mp_unsigned_bin_size`, `mp_to_unsigned_bin`.
- **Integration role**: Low-level/raw export path for protocols that manage parameters separately.
- **Risks**:
  - No `type` validation beyond ternary; non-`PK_PRIVATE` values default to exporting `y`.
  - Raw output omits `p`/`g`, so misuse can cause context mismatch later.
- **Study notes**: Caller must know whether bytes represent private or public part and pair with correct group.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_free.c`

- **Purpose**: Releases DH key big-integer members.
- **Important symbols/config**:
  - `dh_free(dh_key*)` calls `mp_cleanup_multi(&prime,&base,&y,&x,NULL)`.
- **Dependencies**: MP cleanup API, `LTC_ARGCHKVD`.
- **Integration role**: Common error-path cleanup target across import/set/generate functions.
- **Risks**:
  - Assumes key fields were initialized consistently with MP library expectations.
- **Study notes**: Centralizes teardown, reducing leak risk when many early returns exist.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_generate_key.c`

- **Purpose**: Generates DH private/public pair from preloaded group (`p`,`g`).
- **Important symbols/config**:
  - `_dh_groupsize_to_keysize(groupsize)` maps group size to private exponent byte length (RFC3526 estimate-2 based).
  - `max_iterations = LTC_PK_MAX_RETRIES`; retries random `x` until `dh_check_pubkey` passes.
  - Sets `key->type = PK_PRIVATE`; computes `y = g^x mod p`.
- **Dependencies**: PRNG descriptor table (`prng_descriptor`), `prng_is_valid`, MP ops (`mp_read_unsigned_bin`, `mp_exptmod`), `dh_check_pubkey`, `dh_free`.
- **Integration role**: Main keypair generation primitive after `dh_set_pg*` initialized group.
- **Risks**:
  - Does not explicitly constrain `x` range to `[2, q-2]`; relies on generation + public-key validation.
  - Keysize mapping tops out at 8192-bit groups; larger groups return `CRYPT_INVALID_KEYSIZE`.
  - Retry behavior depends on `LTC_PK_MAX_RETRIES`.
- **Study notes**: Sensitive random buffer is zeroized (`zeromem`) before free, good hygiene.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_import.c`

- **Purpose**: Imports DER-encoded DH key packet (matching `dh_export` format).
- **Important symbols/config**:
  - Initializes `x,y,base,prime` first via `mp_init_multi`.
  - Probes `version` + `flags` with short decode.
  - `flags[0]==1`: parse private (`x`) and recompute `y`.
  - `flags[0]==0`: parse public (`y`).
  - Requires `version==0`; then runs `dh_check_pubkey`.
- **Dependencies**: `der_decode_sequence_multi`, MP init/exponentiation, `dh_check_pubkey`, `dh_free`.
- **Integration role**: Deserialization counterpart to export; canonical entry for external key material.
- **Risks**:
  - Rejects unknown version/flag values (`CRYPT_INVALID_PACKET`), so format changes require coordinated updates.
  - No explicit prime validation (e.g., primality test) in this function.
- **Study notes**: Accepts `CRYPT_INPUT_TOO_LONG` during probe decode to allow partial decode for type detection.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_set.c`

- **Purpose**: Set DH parameters and key components from raw bytes or built-in groups.
- **Important symbols/config**:
  - `dh_set_pg`: load `prime`/`base` from byte arrays.
  - `dh_set_pg_groupsize`: choose first built-in group with `size >= requested`.
  - `dh_set_key`: load private `x` (and derive `y`) or public `y`; validates via `dh_check_pubkey`.
- **Dependencies**: `ltc_dh_sets`, MP read/exptmod/radix APIs, `dh_check_pubkey`, `dh_free`.
- **Integration role**: Flexible assembly API for constructing DH key context from external params, presets, and key bytes.
- **Risks**:
  - `dh_set_key` assumes `prime/base` already initialized; misuse can fail or free partially built state.
  - Group selection rounds up to next available size, which may surprise callers expecting exact match.
- **Study notes**: Error handling always funnels to `dh_free`, so caller receives cleaned key on failure.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_set_pg_dhparam.c`

- **Purpose**: Imports DH `p` and `g` from OpenSSL-style DER `dhparam`.
- **Important symbols/config**:
  - Expected ASN.1 sequence of two INTEGERs: `prime`, `base`.
  - Input guards include non-null and `dhparamlen > 0`.
- **Dependencies**: `der_decode_sequence_multi`, MP init, `dh_free`.
- **Integration role**: Bridge for interoperating with existing DH parameter files/tools (`openssl dhparam`).
- **Risks**:
  - No extra validation of parameter strength/structure beyond successful decode.
- **Study notes**: Only sets group params; caller still needs key generation/import step.

## `sources/gaming/wine/libs/tomcrypt/src/pk/dh/dh_shared_secret.c`

- **Purpose**: Computes DH shared secret `K = y_peer^x_local mod p`.
- **Important symbols/config**:
  - Requires `private_key->type == PK_PRIVATE`.
  - Enforces same group by comparing both `prime` and `base`.
  - Revalidates peer public key via `dh_check_pubkey`.
  - Standard outlen negotiation and `CRYPT_BUFFER_OVERFLOW` handling.
- **Dependencies**: MP compare/init/exptmod/serialization APIs, `dh_check_pubkey`.
- **Integration role**: Core key agreement primitive consumed by higher-level KDF/session logic.
- **Risks**:
  - Returns raw DH secret bytes; secure usage requires immediate KDF, not direct key use.
  - Output length is variable (`mp_unsigned_bin_size(tmp)`), so protocol framing must handle that.
- **Study notes**: Cleans temporary big integer on all paths; leaves final key material management to caller.

