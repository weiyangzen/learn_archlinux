# Research: sources/security/openssl/crypto/cast/cast_local.h

Source group: `group-026837-0c4280b987f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/cast/build.info`
- **Purpose:** Declares how CAST sources are built and linked into OpenSSL targets.
- **Important symbols/config:** `LIBS=../../libcrypto`, `$CASTASM`, `$ALL`, `SOURCE[...]`, conditional `IF[...]` blocks for `asm`, `pic`, `deprecated-3.0`, `module`, `shared`.
- **Dependencies:** Can generate `cast-586.S` from `asm/cast-586.pl`, with perl asm helpers `../perlasm/x86asm.pl` and `../perlasm/cbc.pl`.
- **Integration role:** Adds CAST objects to `libcrypto`; under specific legacy/deprecation build settings, also injects them into `providers/liblegacy.a` so legacy symbols remain available.
- **Risks:** Assembly is only selected when non-PIC (`$disabled{pic}`), so perf/path changes across build configs are expected; conditional legacy inclusion can cause surprising symbol availability differences.
- **Study notes:** This file is the switchboard for whether CAST comes from C vs x86 asm and whether legacy/provider packaging includes CAST code.

## FILE: `sources/security/openssl/crypto/cast/c_cfb64.c`
- **Purpose:** Implements CAST CFB64 stream-mode encryption/decryption (`CAST_cfb64_encrypt`).
- **Important symbols/config:** `*num` tracks byte position within 8-byte feedback block; `enc` selects encrypt/decrypt behavior; uses in-place `ivec` feedback updates.
- **Dependencies:** `CAST_encrypt` core primitive; byte/word macros from `cast_local.h` (`n2l`, `l2n`); public type/API from `<openssl/cast.h>`.
- **Integration role:** Provides byte-oriented feedback mode for callers needing incremental processing and IV state carry-over.
- **Risks:** Caller must preserve `ivec` and `*num` across calls; misuse breaks stream continuity. `long length` and pointer arithmetic rely on correct non-negative lengths.
- **Study notes:** Encrypt path feeds ciphertext back into IV; decrypt path feeds input ciphertext into IV while XORing with keystream byte.

## FILE: `sources/security/openssl/crypto/cast/c_ecb.c`
- **Purpose:** Implements one-block ECB operation (`CAST_ecb_encrypt`) for CAST.
- **Important symbols/config:** `enc` chooses `CAST_encrypt` vs `CAST_decrypt`; operates on exactly 8-byte block split into two `CAST_LONG` words.
- **Dependencies:** Conversion macros `n2l`/`l2n` from `cast_local.h`; core round functions from `c_enc.c`.
- **Integration role:** Minimal block wrapper used directly or by higher-level code/tests.
- **Risks:** No padding/length handling; caller must provide full 8-byte block and manage mode-level security concerns.
- **Study notes:** Clears temporary locals at end, but only local scrub (compiler optimization may affect guarantees).

## FILE: `sources/security/openssl/crypto/cast/c_enc.c`
- **Purpose:** Implements CAST block cipher rounds (`CAST_encrypt`, `CAST_decrypt`) and CBC mode (`CAST_cbc_encrypt`).
- **Important symbols/config:** `E_CAST` macro drives per-round mixing; `key->short_key` controls 12 vs 16 rounds; CBC path handles partial tail via `n2ln`/`l2nn`.
- **Dependencies:** `cast_local.h` for round macro/byte transforms; key schedule from `CAST_set_key`; CAST S-box data via externs.
- **Integration role:** Central execution engine for CAST block operations and CBC chaining.
- **Risks:** Macro-heavy cryptographic code is hard to audit; CBC function assumes caller-provided buffers/length semantics are valid and IV is mutable.
- **Study notes:** Output word swap (`data[1]=l`, `data[0]=r`) is part of CAST Feistel finalization.

## FILE: `sources/security/openssl/crypto/cast/c_ofb64.c`
- **Purpose:** Implements CAST OFB64 mode (`CAST_ofb64_encrypt`) for stream-like XOR processing.
- **Important symbols/config:** `*num` tracks byte offset in keystream block; `save` gates whether updated keystream state is written back to `ivec`.
- **Dependencies:** `CAST_encrypt` for keystream block generation; macros from `cast_local.h`.
- **Integration role:** Supports incremental OFB processing where encryption/decryption are identical XOR operations.
- **Risks:** Incorrect persistence of `ivec`/`*num` across chunks breaks continuity; mode provides no integrity/authentication.
- **Study notes:** Unlike CFB, OFB feedback is generated keystream, not ciphertext.

## FILE: `sources/security/openssl/crypto/cast/c_skey.c`
- **Purpose:** Implements CAST key schedule generation (`CAST_set_key`).
- **Important symbols/config:** `key->short_key` set when `len <= 10`; internal buffers `x/z/k/X/Z`; macro `CAST_exp`; rotation subkeys constrained via `((k[i + 16]) + 16) & 0x1f`.
- **Dependencies:** S-box constants from `cast_s.h` (`CAST_S_table4..7` here) and `<openssl/cast.h>` key structure.
- **Integration role:** Produces `key->data[]` round subkeys consumed by `CAST_encrypt/decrypt`.
- **Risks:** Complex schedule logic is error-prone to modify; key length is truncated to 16 bytes silently.
- **Study notes:** Schedule runs two major passes (first `K=&k[0]`, then `K+=16`) before packing masking/rotation subkeys into alternating slots.

## FILE: `sources/security/openssl/crypto/cast/cast_local.h`
- **Purpose:** Internal CAST helper header: byte-pack/unpack macros, rotate macro, round macro (`E_CAST`), and S-box extern declarations.
- **Important symbols/config:** `n2l`, `l2n`, `n2ln`, `l2nn`; `ROTL`; constants `C_M`, `C_0..C_3`; `E_CAST` has three variants (`CAST_PTR`, `CAST_PTR2`, default).
- **Dependencies:** `<openssl/cast.h>` and platform conditionals (`OPENSSL_SYS_WIN32`, `_MSC_VER`).
- **Integration role:** Shared low-level mechanics for all CAST C implementations.
- **Risks:** Heavy macro use can hide side effects and type-width assumptions; pointer-cast variants may be sensitive to alignment/strict-aliasing/platform behavior.
- **Study notes:** Header explicitly redefines `n2l/l2n` (undef then define), so include order matters.

## FILE: `sources/security/openssl/crypto/cast/cast_s.h`
- **Purpose:** Defines CAST S-box lookup tables (`CAST_S_table0`..`CAST_S_table7`) as fixed constants.
- **Important symbols/config:** Eight `const CAST_LONG [256]` arrays with algorithm constants.
- **Dependencies:** `<openssl/cast.h>` for `CAST_LONG` type.
- **Integration role:** Supplies non-linear substitution data for both key schedule and round function math; linked via externs declared in `cast_local.h`.
- **Risks:** Very large constant data in header would cause multiple-definition issues if included by many translation units; safe only if inclusion is tightly controlled.
- **Study notes:** In this set, `c_skey.c` includes this header directly, while other files reference tables through extern declarations.

