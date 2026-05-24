# Research: sources/security/openssl/crypto/bf/bf_ofb64.c

Source group: `group-026822-30248e773a45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/bf/bf_cfb64.c`
- **Purpose**: Implements Blowfish CFB64 streaming mode (`BF_cfb64_encrypt`) for both encrypt/decrypt paths using 8-byte feedback state.
- **Important symbols/config**:
  - `BF_cfb64_encrypt(...)`
  - `*num` tracks byte offset within current 64-bit keystream block (`n = *num & 0x07`).
  - Uses `BF_encrypt`, `n2l`, `l2n` to refresh `ivec` when `n == 0`.
- **Dependencies**: `<openssl/blowfish.h>`, `bf_local.h` macros, core block primitive `BF_encrypt`.
- **Integration role**: Mode wrapper around block primitive; updates `ivec` and `num` in place so callers can process arbitrary-length streams across multiple calls.
- **Risks**:
  - Stateful API misuse (`ivec`/`num` not preserved correctly) breaks correctness/security.
  - No authentication (mode-only confidentiality).
  - Blowfish has 64-bit block size; long streams risk birthday-bound issues.
- **Study notes**: Encrypt path feeds ciphertext back into IV; decrypt path stores input byte (`cc`) into IV and XORs prior IV byte with ciphertext.

### `sources/security/openssl/crypto/bf/bf_ecb.c`
- **Purpose**: Implements single-block Blowfish ECB transform and reports implementation options.
- **Important symbols/config**:
  - `BF_options()` returns `"blowfish(ptr)"`.
  - `BF_ecb_encrypt(...)` loads 64-bit block via `n2l`, calls `BF_encrypt`/`BF_decrypt`, stores via `l2n`.
- **Dependencies**: `<openssl/blowfish.h>`, `bf_local.h`, `<openssl/opensslv.h>`.
- **Integration role**: Minimal block-mode entrypoint used by legacy EVP/low-level call paths.
- **Risks**:
  - ECB leaks patterns and is unsafe for structured multi-block data.
  - Caller must provide exactly one block (8 bytes); no padding handled here.
- **Study notes**: Function zeroes temporary words at end; purely stateless per call.

### `sources/security/openssl/crypto/bf/bf_enc.c`
- **Purpose**: Core Blowfish block encrypt/decrypt plus CBC mode implementation.
- **Important symbols/config**:
  - `BF_encrypt`, `BF_decrypt`: Feistel rounds via `BF_ENC` macro.
  - Compile-time guard: `BF_ROUNDS` must be 16 or 20.
  - `BF_cbc_encrypt(...)` handles both encrypt/decrypt and partial tail with `n2ln`/`l2nn`.
- **Dependencies**: `<openssl/blowfish.h>`, `bf_local.h` (`BF_ENC`, endian/load-store macros).
- **Integration role**: Cryptographic core for all BF modes in this directory; CBC is higher-level mode wrapper.
- **Risks**:
  - CBC here performs raw mode logic only (no integrity, padding policy external).
  - Tail-handling logic is macro-heavy and easy to misuse if mirrored incorrectly elsewhere.
  - 64-bit block-size limits remain.
- **Study notes**: Data words are swapped at output (`data[1]=l`, `data[0]=r`) per Blowfish convention.

### `sources/security/openssl/crypto/bf/bf_local.h`
- **Purpose**: Internal macros for Blowfish byte/word conversion, partial-block handling, and round function.
- **Important symbols/config**:
  - `n2l`, `l2n`: big-endian 32-bit load/store.
  - `n2ln`, `l2nn`: variable-length (1..8 byte) helpers for CBC tail handling.
  - `BF_ENC(LL,R,S,P)`: round transformation using S-box lookups and 32-bit masking.
- **Dependencies**: `<openssl/opensslconf.h>` and `BF_LONG`/`BF_KEY` types from public header users.
- **Integration role**: Shared low-level mechanics used across BF mode and core files.
- **Risks**:
  - Macro side effects and pointer mutation are subtle.
  - Endianness assumptions are embedded; incorrect substitution can break interoperability.
- **Study notes**: Comments explicitly note algorithm is big-endian in lookup behavior.

### `sources/security/openssl/crypto/bf/bf_ofb64.c`
- **Purpose**: Implements Blowfish OFB64 streaming mode (`BF_ofb64_encrypt`).
- **Important symbols/config**:
  - `*num` byte offset in current keystream block.
  - Local `d[8]` keystream bytes regenerated from encrypted `ti` when `n == 0`.
  - `save` tracks whether IV state advanced before writing back `ivec`.
- **Dependencies**: `<openssl/blowfish.h>`, `bf_local.h`, `BF_encrypt`.
- **Integration role**: Symmetric stream-style mode (same operation for encrypt/decrypt data path).
- **Risks**:
  - Reusing IV with same key in OFB is catastrophic (keystream reuse).
  - Stateful continuation (`ivec`, `num`) must be preserved exactly.
- **Study notes**: Only updates `ivec` if at least one keystream block was consumed (`save`).

### `sources/security/openssl/crypto/bf/bf_pi.h`
- **Purpose**: Defines `static const BF_KEY bf_init` with Blowfish initial P-array and S-box constants.
- **Important symbols/config**:
  - `bf_init` contains `(BF_ROUNDS+2)` P entries and `4*256` S entries.
- **Dependencies**: `<openssl/blowfish.h>` for `BF_KEY`.
- **Integration role**: Seed material copied by key schedule (`BF_set_key`) before key-dependent expansion.
- **Risks**:
  - Any accidental modification/corruption of constants breaks algorithm correctness and compatibility.
- **Study notes**: This file is data-only; no logic, but foundational for deterministic key expansion.

### `sources/security/openssl/crypto/bf/bf_skey.c`
- **Purpose**: Implements Blowfish key schedule (`BF_set_key`).
- **Important symbols/config**:
  - Copies `bf_init` into target key.
  - Caps key length to `(BF_ROUNDS + 2) * 4`.
  - XORs cyclic key bytes into `P`, then repeatedly encrypts zero block to regenerate `P` and `S`.
- **Dependencies**: `bf_pi.h` (`bf_init`), `bf_local.h`, `<openssl/blowfish.h>`, `BF_encrypt`.
- **Integration role**: Mandatory initialization step producing per-key subkeys used by all BF encryption/decryption routines.
- **Risks**:
  - `len == 0` would make `d`/`end` behavior invalid in this routine’s logic; callers must provide valid key length.
  - Legacy cipher/key schedule retained for compatibility, not modern strength expectations.
- **Study notes**: Matches canonical Blowfish expansion process: iterative self-encryption to diffuse key into all subkeys.

### `sources/security/openssl/crypto/bf/build.info`
- **Purpose**: Build-system manifest for Blowfish sources/asm selection.
- **Important symbols/config**:
  - `$BFASM` defaults to `bf_enc.c`; may switch to `bf-586.S` when x86 asm enabled.
  - `$ALL=bf_skey.c bf_ecb.c bf_cfb64.c bf_ofb64.c $BFASM`.
  - Conditional inclusion into `../../providers/liblegacy.a` when deprecated symbols are disabled from libcrypto exports.
  - Asm generation rule: `GENERATE[bf-586.S]=asm/bf-586.pl`.
- **Dependencies**: OpenSSL unified build metadata, perlasm scripts (`../perlasm/x86asm.pl`, `cbc.pl`).
- **Integration role**: Controls whether C or assembly core is built and where Blowfish objects are linked (libcrypto vs liblegacy).
- **Risks**:
  - Misconfigured deprecated/module/shared flags can hide or relocate Blowfish symbols unexpectedly.
  - Arch-specific asm path introduces platform-conditional behavior/perf differences.
- **Study notes**: Indicates Blowfish is treated as legacy-facing functionality in modern OpenSSL build layouts.

