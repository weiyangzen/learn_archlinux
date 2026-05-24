# Research: sources/gaming/wine/libs/tomcrypt/src/ciphers/blowfish.c

Source group: `group-020199-70643991d4e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/ciphers/blowfish.c`

- **Purpose**
  - Registers and implements Blowfish in LibTomCrypt (`blowfish_desc`), including key schedule, ECB encrypt/decrypt, self-test, and keysize validation.

- **Important symbols / configuration**
  - `blowfish_desc`: descriptor metadata (name, block=8, key range 8..56 bytes, default rounds=16).
  - `ORIG_P`, `ORIG_S`: Blowfish initial P-array and 4 S-boxes (algorithm constants).
  - `blowfish_setup`: validates key/rounds, expands key into `skey->blowfish.K` and `S`, then re-encrypts zero block to finalize subkeys.
  - `F(x)` macro: Blowfish round function; has `__GNUC__` vs non-GNU path for S-box access style.
  - `LTC_CLEAN_STACK`: optional wrappers (`_blowfish_*`) + `burn_stack`/`zeromem`.
  - `blowfish_test`: known-answer vectors + 1000x encrypt/decrypt roundtrip check.

- **Dependencies**
  - `tomcrypt.h` macros/types: `LTC_ARGCHK`, `LOAD32H`, `STORE32H`, `byte`, `symmetric_key`, `compare_testvector`, `burn_stack`, `zeromem`, `CRYPT_*` codes.

- **Integration role**
  - Provides the Blowfish backend used by higher-level LibTomCrypt mode wrappers via descriptor dispatch.

- **Risks / caveats**
  - Blowfish is legacy with 64-bit block size (birthday-bound issues on large data volumes).
  - Table-driven S-box lookups are typically not constant-time.
  - Only ECB primitive here; safe usage depends on external mode selection.

- **Study notes**
  - Good reference for classic Blowfish key expansion (P xor key stream + iterative self-encryption).
  - Encryption loop is 16 rounds unrolled in groups of 4 operations for speed.

---

## `sources/gaming/wine/libs/tomcrypt/src/ciphers/des.c`

- **Purpose**
  - Implements DES and 3DES (EDE) ciphers for LibTomCrypt, with setup, ECB block ops, tests, and keysize helpers.

- **Important symbols / configuration**
  - `des_desc`, `des3_desc`: descriptors for DES/3DES.
  - `deskey` + `cookey`: key schedule generation using `pc1`, `totrot`, `pc2`.
  - `desfunc`: core Feistel transform over 16 rounds (implemented as 8 loop iterations doing 2 rounds each).
  - `SP1..SP8`: precomputed S/P transform tables.
  - `des_ip` / `des_fp` used when `LTC_SMALL_CODE` is **not** defined (speed-optimized big lookup tables); otherwise bit-manipulation IP/FP path.
  - `EN0`/`DE1`: schedule direction flags for encrypt/decrypt subkeys.
  - 3DES supports 24-byte (3-key) and 16-byte (2-key, `K3=K1`) keys.
  - `LTC_CLEAN_STACK`, `LTC_TEST`, optional `LTC_TEST_EXT` control stack scrubbing and test depth.

- **Dependencies**
  - `tomcrypt.h` utilities/macros: `LTC_ARGCHK`, `LOAD32H`, `STORE32H`, `ROLc`, `RORc`, `byte`, `XMEMCPY`, `burn_stack`, `compare_testvector`, `symmetric_key`, error constants.

- **Integration role**
  - Exposes DES/3DES primitives to LibTomCrypt’s cipher registry so other modes (CBC/CTR/etc.) can wrap them.

- **Risks / caveats**
  - DES is cryptographically broken (56-bit effective key); 3DES is legacy and slow with 64-bit block-size limits.
  - No visible DES parity/weak-key rejection in setup.
  - Heavy table lookups may leak through cache timing on shared hardware.
  - Large static tables trade memory for speed.

- **Study notes**
  - Clear split between schedule creation (`deskey`/`cookey`) and round function (`desfunc`).
  - `LTC_SMALL_CODE` branch is useful to compare table-heavy vs bitwise permutation implementations.

---

## `sources/gaming/wine/libs/tomcrypt/src/ciphers/rc2.c`

- **Purpose**
  - Registers and implements RC2 block cipher, including variable effective key bits (`rc2_setup_ex`) and default full-bit setup (`rc2_setup`), ECB ops, tests, and keysize handling.

- **Important symbols / configuration**
  - `rc2_desc`: descriptor (block=8, key up to 128 bytes).
  - `permute[256]`: RC2 key expansion permutation table.
  - `rc2_setup_ex` key schedule phases:
    1. Expand key to 128 bytes.
    2. Reduce effective key to `bits` (RC2 “effective key length” feature).
    3. Pack into 64 16-bit words (`skey->rc2.xkey`) in little-endian form.
  - `rc2_ecb_encrypt` / `rc2_ecb_decrypt`: 16 rounds on four 16-bit words, with extra “mash” steps at rounds 5 and 11.
  - `LTC_CLEAN_STACK`, `LTC_TEST` guard scrubbing/tests.

- **Dependencies**
  - `tomcrypt.h` macros/types: `LTC_ARGCHK`, `zeromem`, `burn_stack`, `compare_testvector`, `symmetric_key`, `CRYPT_*`.

- **Integration role**
  - Supplies RC2 primitive through LibTomCrypt’s cipher descriptor mechanism for mode wrappers.

- **Risks / caveats**
  - RC2 is legacy/deprecated for modern security.
  - 64-bit block size has collision limits for bulk encryption.
  - Table/data-dependent operations are not constant-time.
  - Uses `unsigned` for 16-bit word math masked with `0xFFFF`; behavior relies on correct masking discipline.

- **Study notes**
  - Good example of RC2’s unusual “effective key bits” reduction path.
  - Endianness is explicit: byte packing/unpacking is little-endian by design.

