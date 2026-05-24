# Research: sources/security/openssl/crypto/idea/idea_local.h

Source group: `group-026879-cb3dacfa2f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/idea/build.info`
- **Purpose**: Build wiring for IDEA cipher implementation sources in OpenSSL.
- **Important symbols/config**:
  - `LIBS=../../libcrypto`
  - `$ALL=i_cbc.c i_cfb64.c i_ofb64.c i_ecb.c i_skey.c`
  - `SOURCE[../../libcrypto]=$ALL`
  - Conditional inclusion into `../../providers/liblegacy.a` when `deprecated-3.0` is not disabled and both `module`/`shared` are disabled.
- **Dependencies**: OpenSSL build system conditionals (`IF[...]`, `$disabled{...}`), `libcrypto`, `liblegacy` provider archive.
- **Integration role**: Ensures IDEA code is compiled into `libcrypto`; also keeps legacy provider availability in static/non-module builds where deprecated exports may be absent.
- **Risks**: Mis-set deprecation/module/shared flags can silently drop IDEA symbols from expected binary location.
- **Study notes**: This file is the policy bridge between legacy algorithm lifecycle and actual object placement.

### `sources/security/openssl/crypto/idea/i_cbc.c`
- **Purpose**: Implements IDEA CBC mode and core block transform entry (`IDEA_encrypt`).
- **Important symbols/config**:
  - `IDEA_cbc_encrypt(...)` handles both encrypt/decrypt paths, including partial final block handling via `n2ln`/`l2nn`.
  - `IDEA_encrypt(unsigned long *d, IDEA_KEY_SCHEDULE *key)` performs 8 IDEA rounds using `E_IDEA` macro and final transform.
- **Dependencies**: `<openssl/idea.h>`, `idea_local.h` macros (`n2l`, `l2n`, `n2ln`, `l2nn`, `E_IDEA`, `idea_mul`), `internal/deprecated.h`.
- **Integration role**: Low-level primitive used by EVP legacy IDEA ciphers; CBC state updates IV in place.
- **Risks**:
  - Uses deprecated low-level API surface.
  - Macro-heavy arithmetic and pointer mutation are audit-hostile.
  - `long length` and manual block math require strict caller correctness.
- **Study notes**: Decrypt path reuses `IDEA_encrypt` (IDEA’s invertible key schedule model), so correctness depends on proper decrypt key setup elsewhere.

### `sources/security/openssl/crypto/idea/i_cfb64.c`
- **Purpose**: Implements IDEA CFB64 stream-style mode with resumable byte position.
- **Important symbols/config**:
  - `IDEA_cfb64_encrypt(..., int *num, int encrypt)`
  - `*num` tracks byte offset within 8-byte feedback register; masked with `& 0x07`.
  - In-place `ivec` mutation differs between encrypt/decrypt as expected for CFB.
- **Dependencies**: `IDEA_encrypt`, `n2l/l2n` macros from `idea_local.h`.
- **Integration role**: Enables non-block-multiple processing for EVP CFB64 operations.
- **Risks**:
  - Caller must preserve `num`/`ivec` across chunks; wrong state breaks ciphertext continuity.
  - Negative `*num` is treated as error sentinel (`-1`) and returns early.
- **Study notes**: Good file for understanding OpenSSL’s classic “stateful streaming mode over block cipher” pattern.

### `sources/security/openssl/crypto/idea/i_ecb.c`
- **Purpose**: Implements single-block IDEA ECB transform and capability string.
- **Important symbols/config**:
  - `IDEA_options()` returns `"idea(int)"`.
  - `IDEA_ecb_encrypt(...)` converts 8-byte block to two words, calls `IDEA_encrypt`, writes back.
- **Dependencies**: `IDEA_encrypt`, `n2l/l2n`, `<openssl/opensslv.h>` (included though minimal visible use here).
- **Integration role**: Base block operation used directly for ECB and indirectly conceptually by other modes.
- **Risks**: ECB mode itself is pattern-leaking/insecure for structured data; should only exist for compatibility.
- **Study notes**: Minimal wrapper around core round function; useful baseline before reading CBC/CFB/OFB complexity.

### `sources/security/openssl/crypto/idea/i_ofb64.c`
- **Purpose**: Implements IDEA OFB64 keystream mode with resumable position.
- **Important symbols/config**:
  - `IDEA_ofb64_encrypt(..., int *num)`
  - Local `d[8]` stores current keystream bytes; `save` tracks whether IV should be refreshed.
- **Dependencies**: `IDEA_encrypt`, `n2l/l2n` macros, `idea_local.h`.
- **Integration role**: Provides byte-granular OFB processing for EVP legacy path.
- **Risks**:
  - Stateful (`ivec`, `num`) API is easy to misuse across fragmented I/O.
  - Reused IV/keystream in OFB is catastrophic if caller repeats state.
- **Study notes**: OFB encrypt/decrypt symmetry is visible: same function handles both since XOR with keystream is identical.

### `sources/security/openssl/crypto/idea/i_skey.c`
- **Purpose**: Key schedule generation for IDEA encrypt/decrypt keys plus modular inverse helper.
- **Important symbols/config**:
  - `IDEA_set_encrypt_key(...)` expands 128-bit key into round subkeys via 25-bit-equivalent rotational progression (implemented as chained 9-bit shifts across words).
  - `IDEA_set_decrypt_key(...)` derives inverse schedule from encrypt schedule (`inverse()`, additive negation, subkey reordering).
  - `static IDEA_INT inverse(unsigned int xin)` implements multiplicative inverse mod `0x10001`.
- **Dependencies**: `IDEA_KEY_SCHEDULE` layout from `<openssl/idea.h>`, `n2s` macro from `idea_local.h`.
- **Integration role**: Cryptographic correctness anchor; all mode functions depend on accurate schedule derivation.
- **Risks**:
  - Dense arithmetic/indexing is fragile and hard to maintain.
  - Legacy/deprecated algorithm code may receive less test focus in modern deployments.
- **Study notes**: `inverse()` uses extended Euclidean logic; this is central to IDEA decryption key derivation.

### `sources/security/openssl/crypto/idea/idea_local.h`
- **Purpose**: Internal macro layer for IDEA arithmetic, round function, and byte/word marshaling.
- **Important symbols/config**:
  - `idea_mul(...)`: IDEA modular multiplication semantics with zero special-case behavior.
  - Packing/unpacking macros: `n2l`, `l2n`, `n2s`, `s2n`, plus partial-block helpers `n2ln`, `l2nn`.
  - `E_IDEA(num)`: one IDEA round macro operating on `x1..x4`, `t0/t1`, and key pointer `p`.
- **Dependencies**: Relies on `IDEA_INT` type and schedule shape from public IDEA headers.
- **Integration role**: Shared implementation substrate across all IDEA source files; centralizes performance-oriented primitive ops.
- **Risks**:
  - Macro side effects and pointer arithmetic complicate static analysis and debugging.
  - Endianness/width assumptions are encoded in macros; portability depends on strict type behavior.
- **Study notes**: This header is the best starting point to map round math and data representation before reading per-mode C files.

