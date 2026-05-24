# Research: sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_projective_dbl_point.c

Source group: `group-020244-af753970de22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc.c`
- **Purpose:** Defines built-in ECC domain parameters table `ltc_ecc_sets[]` (NIST-style prime curves) used across keygen/import/sign/verify/ECDH.
- **Important symbols/config:** `LTC_MECC` gate; per-curve compile gates (`LTC_ECC112`, `...521`); sentinel `{0,NULL,...}`; comment requires table sorted by ascending `size`.
- **Dependencies:** `ltc_ecc_set_type` structure from `tomcrypt.h`; consumers rely on `size`, `name`, `prime`, `B`, `order`, `Gx`, `Gy`.
- **Integration role:** Central registry for curve lookup by size/index in multiple ECC APIs.
- **Risks/study notes:** Security posture depends on which curve macros are enabled (legacy 112/128/160 entries exist); ordering invariant is critical for size-based selection logic.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_ansi_x963_export.c`
- **Purpose:** Exports public key as ANSI X9.63 uncompressed form: `0x04 || X || Y`.
- **Important symbols/config:** `ecc_ansi_x963_export`; fixed temp `buf[ECC_BUF_SIZE]`; uses `key->dp->size` for coordinate width.
- **Dependencies:** `ltc_ecc_is_valid_idx`, `mp_unsigned_bin_size`, `mp_to_unsigned_bin`, `zeromem`, `XMEMCPY`.
- **Integration role:** Interop serializer for public keys outside LibTomCrypt DER format.
- **Risks/study notes:** Only size/index checks here; no fresh point validation during export.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_ansi_x963_import.c`
- **Purpose:** Imports ANSI X9.63-style public key (`ecc_ansi_x963_import`, `_ex` with optional domain params).
- **Important symbols/config:** Accepts first byte `4/6/7`; requires odd `inlen`; autodetects `dp` by coordinate byte length if `dp==NULL`; sets `key->type=PK_PUBLIC`.
- **Dependencies:** `mp_init_multi`, `mp_read_unsigned_bin`, `mp_set`, global `ltc_ecc_sets`.
- **Integration role:** Public-key ingestion path for X9.63 encodings.
- **Risks/study notes:** No on-curve check in this file; accepts hybrid/compressed markers but still reads full X/Y payload directly.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_decrypt_key.c`
- **Purpose:** Decrypts ECC-encrypted symmetric key packet (ECIES-like): parse DER, derive shared secret, hash, XOR.
- **Important symbols/config:** Packet fields: hash OID, ephemeral pubkey octets, encrypted key octets; requires recipient `PK_PRIVATE`.
- **Dependencies:** `der_decode_sequence`, `find_hash_oid`, `ecc_import`, `ecc_shared_secret`, `hash_memory`, dynamic buffers (`ECC_BUF_SIZE`, `MAXBLOCKSIZE`).
- **Integration role:** Counterpart to `ecc_encrypt_key`; key encapsulation/transport utility.
- **Risks/study notes:** Confidentiality-only construction (XOR with hashed ECDH); no integrity/authentication tag, so malleability/tampering detection is absent.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_encrypt_key.c`
- **Purpose:** Encrypts short symmetric key to ECC recipient using ephemeral ECDH + hash + XOR, then DER encodes.
- **Important symbols/config:** Validates PRNG/hash; rejects `inlen > hash_descriptor[hash].hashsize`; uses `ecc_make_key_ex(..., key->dp)` for ephemeral key.
- **Dependencies:** `prng_is_valid`, `hash_is_valid`, `ecc_export`, `ecc_shared_secret`, `hash_memory`, `der_encode_sequence_multi`.
- **Integration role:** Sender-side pair for `ecc_decrypt_key`.
- **Risks/study notes:** Same unauthenticated design issue; key length constrained by hash output size, not by generic KDF expansion.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_export.c`
- **Purpose:** Exports LibTomCrypt-native ECC key packet in DER sequence.
- **Important symbols/config:** `flags[0]=1` private / `0` public; always includes curve `key_size` plus public coordinates; private export also includes scalar `k`.
- **Dependencies:** `ltc_ecc_is_valid_idx`, `der_encode_sequence_multi`.
- **Integration role:** Internal serialization format used by `ecc_import` and higher-level flows.
- **Risks/study notes:** Format is library-specific (not standard PKCS#8/SPKI).

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_free.c`
- **Purpose:** Frees ECC key big integers.
- **Important symbols/config:** `ecc_free` calls `mp_clear_multi(x,y,z,k)`.
- **Dependencies:** Multi-precision backend clear routine.
- **Integration role:** Standard key cleanup used across error/normal paths.
- **Risks/study notes:** No explicit structure zeroing beyond MP clear semantics.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_get_size.c`
- **Purpose:** Returns configured curve size (bytes) for a key.
- **Important symbols/config:** Returns `INT_MAX` on invalid index as deliberate failure sentinel.
- **Dependencies:** `ltc_ecc_is_valid_idx`.
- **Integration role:** Utility for callers needing buffer sizing / key property checks.
- **Risks/study notes:** `INT_MAX` sentinel must be handled correctly by callers.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_import.c`
- **Purpose:** Imports LibTomCrypt-native DER ECC key (`ecc_import`, `_ex`) and validates point equation.
- **Important symbols/config:** `_is_point()` checks `y^2 == x^3 - 3x + b (mod p)`; decodes private/public by bit-string flag; supports optional caller-supplied `dp`.
- **Dependencies:** ASN.1 decode, MP arithmetic, global `ltc_ecc_sets`, `mp_read_radix` for curve params.
- **Integration role:** Main internal deserializer and key validator for exported keys.
- **Risks/study notes:** Validates curve equation but not subgroup membership/cofactor constraints; private scalar consistency/range is not explicitly checked.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_make_key.c`
- **Purpose:** Generates ECC keypair (`ecc_make_key` by requested size, `ecc_make_key_ex` by explicit domain params).
- **Important symbols/config:** Size-based curve selection from `ltc_ecc_sets`; random `k` from PRNG then reduced modulo order; public key via `ltc_mp.ecc_ptmul`.
- **Dependencies:** PRNG descriptor, MP init/radix parsing, ECC point allocation/multiplication.
- **Integration role:** Core keygen routine used directly and for ephemeral keys in signing/encryption.
- **Risks/study notes:** Mod-reduction approach can introduce slight bias vs rejection sampling; no explicit retry for `k==0` after reduction.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_shared_secret.c`
- **Purpose:** Performs ECDH-like shared secret derivation and outputs padded affine X coordinate.
- **Important symbols/config:** Requires `private_key->type == PK_PRIVATE`; checks both key indices and identical `dp->name`.
- **Dependencies:** `ltc_mp.ecc_ptmul`, MP radix load of prime, point allocation.
- **Integration role:** Shared primitive used by ECC key encrypt/decrypt flows.
- **Risks/study notes:** Relies on caller-provided public key validity; curve match is name-string based.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_sign_hash.c`
- **Purpose:** ECDSA signing for digest input; supports ASN.1 `(r,s)` and RFC7518 fixed-width raw format.
- **Important symbols/config:** `_ecc_sign_hash`; hash truncation-to-order logic; nonce from ephemeral keygen; blinding factor `b`; retry loop `LTC_PK_MAX_RETRIES`.
- **Dependencies:** `ecc_make_key_ex`, `rand_bn_upto`, MP modular ops, DER encoder.
- **Integration role:** Signature generation API (`ecc_sign_hash`, `ecc_sign_hash_rfc7518`).
- **Risks/study notes:** Security depends on PRNG quality for nonce; compile/runtime timing hardening depends on lower-level MP/ECC ops.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_sizes.c`
- **Purpose:** Reports min/max available curve byte sizes from `ltc_ecc_sets`.
- **Important symbols/config:** `ecc_sizes(int *low, int *high)` scans until sentinel.
- **Dependencies:** Global curve table.
- **Integration role:** Capability discovery helper.
- **Risks/study notes:** Output reflects compile-time enabled curves only.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ecc_verify_hash.c`
- **Purpose:** ECDSA verification for ASN.1 and RFC7518 signatures.
- **Important symbols/config:** Parses `(r,s)`, range-checks against order, truncates hash similarly to signer, computes `u1*G + u2*Q`, checks `v == r`.
- **Dependencies:** MP arithmetic, curve params in `key->dp`, optional fast path `ltc_mp.ecc_mul2add`, fallback ptmul+ptadd+map.
- **Integration role:** Signature verification API (`ecc_verify_hash`, `_rfc7518`).
- **Risks/study notes:** Assumes trusted/validated public key object; verification returns `CRYPT_OK` even for invalid signature (`*stat=0`).

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_is_valid_idx.c`
- **Purpose:** Validates ECC curve index values.
- **Important symbols/config:** Accepts `-1` as valid sentinel for user-supplied domain params.
- **Dependencies:** Counts entries in `ltc_ecc_sets`.
- **Integration role:** Common guard used before many key operations.
- **Risks/study notes:** `-1` validity does not guarantee `key->dp` pointer correctness.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_map.c`
- **Purpose:** Converts Jacobian/projective point back to affine coordinates under Montgomery arithmetic.
- **Important symbols/config:** Computes `z^-1`, then scales `x`/`y`, sets `z=1`.
- **Dependencies:** `mp_montgomery_reduce`, `mp_invmod`, squaring/multiplication/mod.
- **Integration role:** Finalization step after point arithmetic/multiplication.
- **Risks/study notes:** Fails if inversion of `z` is impossible (e.g., invalid/infinite point representation).

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_mul2add.c`
- **Purpose:** Optional Shamir’s trick implementation for `kA*A + kB*B`.
- **Important symbols/config:** Enabled by `LTC_ECC_SHAMIR`; 16-entry precompute table; processes 2-bit chunks from both scalars.
- **Dependencies:** Point dbl/add/map via `ltc_mp`, Montgomery setup, temp scalar buffers sized by `ECC_BUF_SIZE`.
- **Integration role:** Acceleration path primarily used in ECDSA verify.
- **Risks/study notes:** Data-dependent control/table access (not constant-time); scalar size hard-limited by `ECC_BUF_SIZE`.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_mulmod.c`
- **Purpose:** Default non-timing-resistant scalar multiplication (`ltc_ecc_mulmod`) using sliding window.
- **Important symbols/config:** Compiled when `!LTC_ECC_TIMING_RESISTANT`; `WINSIZE=4`; precomputes `8G..15G`.
- **Dependencies:** Montgomery setup/normalization, point dbl/add, optional map to affine.
- **Integration role:** Core scalar multiplication backend for keygen/ECDH/sign/verify unless timing-resistant variant is selected.
- **Risks/study notes:** Side-channel exposure from branch/table patterns with secret scalars.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_mulmod_timing.c`
- **Purpose:** Timing-resistant alternative scalar multiplication implementation.
- **Important symbols/config:** Compiled under `LTC_ECC_TIMING_RESISTANT`; uses two running points plus dummy operations per bit.
- **Dependencies:** Same core MP and point ops as default backend.
- **Integration role:** Drops in as `ltc_ecc_mulmod` symbol when hardening flag is enabled.
- **Risks/study notes:** More side-channel-aware than sliding window, but constant-time guarantees still depend on MP backend primitives.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_points.c`
- **Purpose:** Allocates and frees `ecc_point` objects.
- **Important symbols/config:** `ltc_ecc_new_point` allocates struct + initializes `x,y,z`; `ltc_ecc_del_point` clears and frees.
- **Dependencies:** `XCALLOC`, `XFREE`, `mp_init_multi`, `mp_clear_multi`.
- **Integration role:** Fundamental memory utility for all ECC arithmetic routines.
- **Risks/study notes:** Correctness relies on consistent ownership/lifetime in callers.

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_projective_add_point.c`
- **Purpose:** Software fallback for projective/Jacobian point addition.
- **Important symbols/config:** Built when MECC software path is active (`!LTC_MECC_ACCEL || LTM_DESC`); detects doubling case and dispatches to dbl routine.
- **Dependencies:** Extensive MP ops and Montgomery reductions; calls `ltc_ecc_projective_dbl_point`.
- **Integration role:** Backend `ecc_ptadd` implementation for ECC arithmetic descriptors.
- **Risks/study notes:** Highly branchy arithmetic; careful review needed for edge cases (equal/opposite points, representation assumptions).

### `sources/gaming/wine/libs/tomcrypt/src/pk/ecc/ltc_ecc_projective_dbl_point.c`
- **Purpose:** Software fallback for projective/Jacobian point doubling.
- **Important symbols/config:** Same compile gate as add routine; in-place safe when `P==R`.
- **Dependencies:** MP arithmetic + Montgomery reductions.
- **Integration role:** Backend `ecc_ptdbl` primitive used by multiplication and addition strategies.
- **Risks/study notes:** Arithmetic is performance-critical and sensitive to modular reduction correctness; not constant-time oriented.

