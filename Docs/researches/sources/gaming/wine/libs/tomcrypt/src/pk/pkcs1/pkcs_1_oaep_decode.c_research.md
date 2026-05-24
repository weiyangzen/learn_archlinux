# Research: sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_oaep_decode.c

Source group: `group-020245-ca110a18c866`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_i2osp.c`
- **Purpose:** Implements PKCS#1 I2OSP (integer-to-octet-string) conversion with fixed output length.
- **Important symbols/config:** `pkcs_1_i2osp`, `LTC_PKCS_1`, `mp_unsigned_bin_size`, `mp_to_unsigned_bin`, `zeromem`, `CRYPT_BUFFER_OVERFLOW`.
- **Dependencies:** LibTomMath-style multiprecision API (`mp_*`) and LibTomCrypt memory helpers.
- **Integration role:** Used when serializing RSA big integers to modulus-sized blocks before/after padding and RSA core ops.
- **Risks:** Caller must supply valid `out` buffer of `modulus_len`; no explicit `NULL` arg checks here.
- **Study notes:** Left-pads with zeros to exactly modulus length, which is required for RSA encoded message formats.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_mgf1.c`
- **Purpose:** Implements MGF1 mask generation used by OAEP/PSS.
- **Important symbols/config:** `pkcs_1_mgf1`, `hash_descriptor[]`, `STORE32H(counter, buf)`, `hash_is_valid`, `LTC_CLEAN_STACK`.
- **Dependencies:** Hash descriptor vtable (`init/process/done`), dynamic allocators `XMALLOC/XFREE`.
- **Integration role:** Core primitive for OAEP seed/DB masking and PSS DB masking.
- **Risks:** Heap allocation on each call (performance/fragmentation); function is not constant-time at macro level (loop depends on `masklen`, which is public).
- **Study notes:** Counter is 32-bit big-endian as per MGF1 spec; robust cleanup on allocation/hash errors.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_oaep_decode.c`
- **Purpose:** Decodes/validates PKCS#1 v2 OAEP encoded block.
- **Important symbols/config:** `pkcs_1_oaep_decode`, `res` validity flag, `hash_memory`, `pkcs_1_mgf1`, `XMEM_NEQ`, `LTC_CLEAN_STACK`.
- **Dependencies:** Hash API, MGF1 helper, secure compare macro, memory helpers.
- **Integration role:** Post-RSA-decryption unpadding path for OAEP-encrypted messages.
- **Risks:** Returns `CRYPT_OK` vs `CRYPT_INVALID_PACKET` depending on path; caller must inspect `res`. Branching on padding structure may leak timing if used in sensitive oracle-prone contexts.
- **Study notes:** Reconstructs `seed` and `DB`, verifies `lHash`, scans `PS` to `0x01`, then extracts message.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_oaep_encode.c`
- **Purpose:** Builds PKCS#1 v2 OAEP encoded block from plaintext.
- **Important symbols/config:** `pkcs_1_oaep_encode`, `prng_is_valid`, `prng_descriptor[].read`, `hash_memory`, `pkcs_1_mgf1`.
- **Dependencies:** Hash API, PRNG API, MGF1 helper, memory helpers.
- **Integration role:** Pre-RSA-encryption padding path for OAEP mode.
- **Risks:** Strongly depends on PRNG quality; output size must match modulus length; multiple dynamic allocations.
- **Study notes:** Constructs `DB = lHash || PS || 0x01 || M`, randomizes `seed`, applies dual MGF1 masking, outputs `0x00 || maskedSeed || maskedDB`.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_os2ip.c`
- **Purpose:** Implements PKCS#1 OS2IP (octet-string-to-integer).
- **Important symbols/config:** `pkcs_1_os2ip`, `mp_read_unsigned_bin`, `LTC_PKCS_1`.
- **Dependencies:** Multiprecision integer read function.
- **Integration role:** Converts modulus-sized RSA blocks into big integers for RSA core operations.
- **Risks:** Minimal wrapper; trusts caller input pointer/length validity.
- **Study notes:** Symmetric counterpart to `pkcs_1_i2osp`.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_pss_decode.c`
- **Purpose:** Verifies/decodes PKCS#1 v2 PSS-encoded signature block.
- **Important symbols/config:** `pkcs_1_pss_decode`, trailer byte `0xBC`, top-bit clearing/checking, `res` flag, `pkcs_1_mgf1`.
- **Dependencies:** Hash API (`hash_descriptor`), MGF1 helper, memory helpers.
- **Integration role:** Post-RSA-verification unpadding/consistency check for PSS signatures.
- **Risks:** Caller must handle `res` correctly (validity separate from API success); data-dependent checks/loops may be timing-sensitive.
- **Study notes:** Uses `EMBits = modulus_bitlen-1` convention, unmasks DB, checks `PS || 0x01`, recomputes `H(0x00*8 || mHash || salt)` and compares.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_pss_encode.c`
- **Purpose:** Produces PKCS#1 v2 PSS encoded message for signing.
- **Important symbols/config:** `pkcs_1_pss_encode`, `saltlen`, trailer `0xBC`, MSB masking of first byte, `prng_descriptor`.
- **Dependencies:** Hash API, PRNG API, MGF1 helper, memory helpers.
- **Integration role:** Pre-RSA-signing padding path for PSS signatures.
- **Risks:** Security relies on unpredictable salt generation; wrong `modulus_bitlen` handling could break interop.
- **Study notes:** Computes `hash = H(0x00*8 || mHash || salt)`, builds `DB = PS || 0x01 || salt`, masks DB with MGF1(hash), appends hash and trailer.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_v1_5_decode.c`
- **Purpose:** Decodes/validates PKCS#1 v1.5 padded block (EME or EMSA style).
- **Important symbols/config:** `pkcs_1_v1_5_decode`, `block_type` (`LTC_PKCS_1_EME` vs EMSA), minimum `PS` length 8, `is_valid`.
- **Dependencies:** Basic memory helpers only; no hash/PRNG here.
- **Integration role:** Legacy RSA unpadding path after raw RSA operation.
- **Risks:** Classic PKCS#1 v1.5 parsing is oracle-sensitive if error handling/timing is exposed; caller must use `is_valid` carefully.
- **Study notes:** Validates `0x00 || BT`, parses PS differently for EME (non-zero until separator) vs EMSA (`0xFF...00`), then extracts message.

### `sources/gaming/wine/libs/tomcrypt/src/pk/pkcs1/pkcs_1_v1_5_encode.c`
- **Purpose:** Encodes message with PKCS#1 v1.5 padding for encryption/signature formatting.
- **Important symbols/config:** `pkcs_1_v1_5_encode`, `block_type` validation, EME random non-zero PS generation, EMSA `0xFF` PS fill.
- **Dependencies:** PRNG API for EME mode; memory helpers.
- **Integration role:** Legacy pre-RSA padding path for v1.5 operations.
- **Risks:** EME loop may re-read PRNG bytes until non-zero (variable runtime); insecure if weak PRNG is used.
- **Study notes:** Produces `0x00 || BT || PS || 0x00 || M`, enforces `msglen + 11 <= modulus_len` and reports required output length on overflow.

