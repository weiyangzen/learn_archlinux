# Research: sources/security/openssl/crypto/des/des_local.h

Source group: `group-026851-08e3814c8181`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/des/build.info`
- **Purpose:** Build recipe for DES sources, including C and arch-specific assembly selection.
- **Important symbols/config:** `$DESASM`, `$DESDEF=DES_ASM`, `$COMMON`, `$ALL`, conditional `IF[...]` on `asm`, `module/shared`, `deprecated-3.0`, `des`.
- **Dependencies:** Perlasm generators (`asm/des-586.pl`, `asm/crypt586.pl`) and SPARC generators (`m4`/`pl` scripts).
- **Integration role:** Wires DES objects into `libcrypto`, `providers/libfips.a`, and optionally `providers/liblegacy.a`.
- **Risks:** Build-time behavior varies by target arch and deprecation flags; symbol/export layout changes when deprecated APIs are disabled.
- **Study notes:** Key file for understanding why some DES code exists in provider static libs even when libcrypto exports are reduced.

## FILE: `sources/security/openssl/crypto/des/cbc_cksm.c`
- **Purpose:** Implements `DES_cbc_cksum` (CBC-based checksum).
- **Important symbols/config:** `DES_cbc_cksum`, `c2l/c2ln/l2c`, `DES_encrypt1`, final byte-order transform of `tout1`.
- **Dependencies:** `des_local.h` macros and DES block primitive.
- **Integration role:** Used by legacy key-derivation paths (e.g., `DES_string_to_key`).
- **Risks:** Not a modern MAC; compatibility-driven return-value byte swap for MIT Kerberos can confuse readers.
- **Study notes:** Writes full block to `output` but returns transformed 32-bit value.

## FILE: `sources/security/openssl/crypto/des/cbc_enc.c`
- **Purpose:** Exposes `DES_cbc_encrypt` via shared implementation include.
- **Important symbols/config:** `CBC_ENC_C__DONT_UPDATE_IV` before including `ncbc_enc.c`.
- **Dependencies:** `ncbc_enc.c`.
- **Integration role:** Creates CBC API variant that does **not** update IV state.
- **Risks:** IV update semantics differ from `DES_ncbc_encrypt`; easy misuse if caller assumes chaining IV mutation.
- **Study notes:** This file is mostly compile-time behavior control.

## FILE: `sources/security/openssl/crypto/des/cfb64ede.c`
- **Purpose:** 3DES CFB mode implementations (`DES_ede3_cfb64_encrypt`, `DES_ede3_cfb_encrypt`).
- **Important symbols/config:** `*num` byte-offset state, `DES_encrypt3`, variable-width CFB-r bit shifting logic.
- **Dependencies:** `des_local.h`, `memmove`.
- **Integration role:** Legacy low-level 3DES streaming modes.
- **Risks:** Complex partial-bit logic; compatibility behavior may differ from EVP expectations (noted in comment).
- **Study notes:** Handles both 64-bit CFB and generic CFB-r in one file.

## FILE: `sources/security/openssl/crypto/des/cfb64enc.c`
- **Purpose:** Single-DES CFB64 streaming encrypt/decrypt.
- **Important symbols/config:** `DES_cfb64_encrypt`, rolling IV byte updates, `*num` carry state.
- **Dependencies:** `DES_encrypt1`, serialization macros.
- **Integration role:** Legacy byte-stream CFB mode primitive.
- **Risks:** Stateful API (`ivec`, `num`) is easy to misuse across chunked calls.
- **Study notes:** Encryption/decryption both use block encryption function as expected for CFB.

## FILE: `sources/security/openssl/crypto/des/cfb_enc.c`
- **Purpose:** Generic CFB-r for single DES with arbitrary bit widths (1..64 bits).
- **Important symbols/config:** `DES_cfb_encrypt`, `numbits`, endian-conditional `ovec` handling, assert for 32-bit words.
- **Dependencies:** `des_local.h`, `internal/e_os.h`, `assert.h`, `memmove`.
- **Integration role:** Historical low-level API for bit-granular CFB.
- **Risks:** Prior compatibility break noted (pre-Aug-2003 behavior incorrect); bit-shift paths are subtle.
- **Study notes:** Good reference for CFB-r mechanics and endian-specific optimization paths.

## FILE: `sources/security/openssl/crypto/des/des_enc.c`
- **Purpose:** Core DES/3DES block transforms and CBC wrappers.
- **Important symbols/config:** `DES_encrypt1`, `DES_encrypt2`, `DES_encrypt3`, `DES_decrypt3`, optional `DES_ncbc_encrypt`, `DES_ede3_cbc_encrypt`.
- **Dependencies:** `des_local.h` macros (`IP/FP`, `D_ENCRYPT`, `ROTATE`), `spr.h` tables.
- **Integration role:** Central execution engine used by mode files.
- **Risks:** Table/macro-heavy bit operations are fragile to modify; legacy cipher (DES/3DES) is cryptographically weak.
- **Study notes:** `DES_encrypt2` expects pre/post permutations handled externally; `DES_encrypt1` includes them.

## FILE: `sources/security/openssl/crypto/des/des_local.h`
- **Purpose:** Internal DES header with serialization macros, permutation macros, rotate abstraction, and core declarations.
- **Important symbols/config:** `c2l/c2ln/l2c/l2cn`, `ROTATE`, `LOAD_DATA`, `D_ENCRYPT`, `IP/FP`, `DES_SPtrans` extern.
- **Dependencies:** `<openssl/des.h>`, compiler/arch conditionals for inline asm rotate.
- **Integration role:** Shared low-level substrate for nearly all DES C files.
- **Risks:** Macro side effects and pointer arithmetic are error-prone; portability depends on compiler/arch defines.
- **Study notes:** Read this first to decode almost all DES source operations.

## FILE: `sources/security/openssl/crypto/des/ecb3_enc.c`
- **Purpose:** 3DES ECB single-block wrapper.
- **Important symbols/config:** `DES_ecb3_encrypt`, selects `DES_encrypt3`/`DES_decrypt3` by `enc`.
- **Dependencies:** `des_local.h`.
- **Integration role:** Legacy low-level ECB API entrypoint for 3-key DES.
- **Risks:** ECB mode has known structural leakage.
- **Study notes:** Minimal glue around block conversion macros.

## FILE: `sources/security/openssl/crypto/des/ecb_enc.c`
- **Purpose:** Single-DES ECB block function + runtime options string.
- **Important symbols/config:** `DES_options`, `DES_ecb_encrypt`.
- **Dependencies:** `des_local.h`, OpenSSL string helpers.
- **Integration role:** Legacy public DES ECB routine and build/runtime descriptor.
- **Risks:** ECB insecurity; options string is mostly historical.
- **Study notes:** `DES_options` reports whether `DES_LONG` tracks `int` or `long`.

## FILE: `sources/security/openssl/crypto/des/fcrypt.c`
- **Purpose:** Implements Unix-style DES `crypt` (`DES_crypt`, `DES_fcrypt`).
- **Important symbols/config:** `con_salt`, `cov_2char`, EBCDIC conversion path, salt-to-Eswap mapping, 13-char output format.
- **Dependencies:** `DES_set_key_unchecked`, `fcrypt_body`, optional `<openssl/ebcdic.h>`.
- **Integration role:** Compatibility password-hash interface for legacy systems.
- **Risks:** DES crypt is obsolete for password storage; static buffer in `DES_crypt` is not thread-safe.
- **Study notes:** Shows historical DES crypt encoding and salt perturbation behavior.

## FILE: `sources/security/openssl/crypto/des/fcrypt_b.c`
- **Purpose:** Internal DES-crypt round body (`fcrypt_body`) used by `DES_fcrypt`.
- **Important symbols/config:** `DES_FCRYPT` alters `LOAD_DATA`; 25 repeated DES rounds with E-expansion salt swaps.
- **Dependencies:** `des_local.h` plus local `PERM_OP`/`HPERM_OP`.
- **Integration role:** Performance-critical core for legacy `crypt(3)` emulation.
- **Risks:** Tight macro-heavy logic is hard to audit; accidental changes can silently break compatibility.
- **Study notes:** Distinct from normal DES block path due to `DES_FCRYPT` behavior.

## FILE: `sources/security/openssl/crypto/des/ncbc_enc.c`
- **Purpose:** Shared implementation for `DES_ncbc_encrypt` and `DES_cbc_encrypt` (via include-time macro).
- **Important symbols/config:** `CBC_ENC_C__DONT_UPDATE_IV` toggles function name and IV update.
- **Dependencies:** `des_local.h`, `DES_encrypt1`.
- **Integration role:** Canonical CBC core reused from multiple compilation contexts.
- **Risks:** Include-based multi-definition pattern can obscure which API mutates IV.
- **Study notes:** Partial final blocks handled via `c2ln/l2cn`.

## FILE: `sources/security/openssl/crypto/des/ofb64ede.c`
- **Purpose:** 3DES OFB64 streaming function.
- **Important symbols/config:** `DES_ede3_ofb64_encrypt`, `*num` byte-offset state, local keystream block `d`.
- **Dependencies:** `DES_encrypt3`, serialization macros.
- **Integration role:** Legacy stream mode for 3DES.
- **Risks:** Stateful API (`ivec`/`num`) misuse can desynchronize stream.
- **Study notes:** IV only written back if at least one new keystream block was generated.

## FILE: `sources/security/openssl/crypto/des/ofb64enc.c`
- **Purpose:** Single-DES OFB64 streaming function.
- **Important symbols/config:** `DES_ofb64_encrypt`, `save` flag controlling IV write-back.
- **Dependencies:** `DES_encrypt1`, serialization macros.
- **Integration role:** Legacy OFB byte-stream primitive.
- **Risks:** Same statefulness concerns as CFB/OFB family.
- **Study notes:** Uses `ti` as rolling keystream state and byte buffer `d` for output XOR.

## FILE: `sources/security/openssl/crypto/des/ofb_enc.c`
- **Purpose:** Generic OFB-r implementation with configurable bit width.
- **Important symbols/config:** `DES_ofb_encrypt`, `numbits` masks (`mask0/mask1`), shift-based feedback update.
- **Dependencies:** `des_local.h`, `DES_encrypt1`.
- **Integration role:** Historical bit-granular OFB API.
- **Risks:** Complex shift/mask branches; unsupported `numbits > 64` is silently ignored (early return).
- **Study notes:** Distinct update logic for `<32`, `32`, `>32`, `64` cases.

## FILE: `sources/security/openssl/crypto/des/pcbc_enc.c`
- **Purpose:** Implements PCBC mode (`DES_pcbc_encrypt`).
- **Important symbols/config:** Propagating XOR update (`xor = plaintext ^ ciphertext`), enc/dec branches.
- **Dependencies:** `DES_encrypt1`, serialization macros.
- **Integration role:** Provides Kerberos-era/legacy PCBC compatibility.
- **Risks:** PCBC is nonstandard and uncommon; partial-block handling differs by branch.
- **Study notes:** IV is consumed but not explicitly written back at end.

## FILE: `sources/security/openssl/crypto/des/qud_cksm.c`
- **Purpose:** Implements `DES_quad_cksum` checksum algorithm based on 1985 paper.
- **Important symbols/config:** `NOISE` constant, iterative `(z0,z1)` nonlinear update, optional multiple outputs.
- **Dependencies:** `des_local.h` for types.
- **Integration role:** Legacy checksum routine (explicitly noted as likely not MIT-compatible).
- **Risks:** Not a cryptographic MAC; compatibility uncertainty documented in source.
- **Study notes:** Output layout assumes MIT-style `2*out_count` 32-bit words.

## FILE: `sources/security/openssl/crypto/des/rand_key.c`
- **Purpose:** Generates random DES key with weak-key rejection.
- **Important symbols/config:** `DES_random_key`, loop on `RAND_priv_bytes` + `DES_is_weak_key`, then `DES_set_odd_parity`.
- **Dependencies:** OpenSSL RAND API and DES key validation helpers.
- **Integration role:** Utility for legacy DES key generation.
- **Risks:** Produces DES keys (algorithm deprecated/weak) even if generation itself is careful.
- **Study notes:** Uses private RNG interface (`RAND_priv_bytes`) rather than generic RNG call.

## FILE: `sources/security/openssl/crypto/des/set_key.c`
- **Purpose:** DES key parity checks, weak-key checks, and key schedule generation.
- **Important symbols/config:** `DES_set_odd_parity`, `DES_check_key_parity`, `DES_is_weak_key`, `DES_set_key(_checked/_unchecked)`, large `des_skb` tables, `shifts2`.
- **Dependencies:** constant-time helpers (`constant_time_*`), `CRYPTO_memcmp`, `des_local.h` macros.
- **Integration role:** Entrypoint for preparing `DES_key_schedule` consumed by all DES mode functions.
- **Risks:** Table/macro complexity; subtle bit-permutation math is hard to safely modify.
- **Study notes:** Checked variants enforce parity/weak-key policy; unchecked always builds schedule.

## FILE: `sources/security/openssl/crypto/des/spr.h`
- **Purpose:** Defines `DES_SPtrans[8][64]` S-box/permutation lookup tables.
- **Important symbols/config:** Global constant table used by `D_ENCRYPT`.
- **Dependencies:** `<openssl/des.h>` for `DES_LONG`.
- **Integration role:** Core performance table for DES round function.
- **Risks:** Any corruption/change breaks cipher correctness; high-value target for accidental regression.
- **Study notes:** Included directly by `des_enc.c`, not just declared.

## FILE: `sources/security/openssl/crypto/des/str2key.c`
- **Purpose:** String-to-DES-key derivation (`DES_string_to_key`, `DES_string_to_2keys`).
- **Important symbols/config:** XOR folding with alternating/reversed bit order, `DES_cbc_cksum` mixing, parity reset.
- **Dependencies:** `DES_set_key_unchecked`, `DES_cbc_cksum`, `OPENSSL_cleanse`.
- **Integration role:** Legacy password/passphrase-to-key conversion utilities.
- **Risks:** Non-modern KDF design; uses `strlen` semantics (NUL-terminated text only).
- **Study notes:** Caps length at `INT_MAX`; for short input, 2-key variant may duplicate key1 into key2.

## FILE: `sources/security/openssl/crypto/des/xcbc_enc.c`
- **Purpose:** Implements DESX CBC-style mode (`DES_xcbc_encrypt`) with input/output whitening.
- **Important symbols/config:** `inW0/inW1` and `outW0/outW1` whitening words, CBC chaining logic.
- **Dependencies:** `DES_encrypt1`, `des_local.h` macros.
- **Integration role:** Legacy RSA DESX compatibility path.
- **Risks:** DES-family security limitations remain despite whitening; stateful IV behavior must be handled correctly.
- **Study notes:** Decrypt path removes output whitening before block decrypt, then XORs chaining and input whitening.

