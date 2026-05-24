# Research: sources/security/openssl/crypto/rc4/rc4_local.h

Source group: `group-026908-0b2dbc6393ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/rc4/build.info`
- **Purpose**: Build recipe for RC4 implementation selection and wiring into OpenSSL libraries/providers.
- **Important symbols/config**:
  - `LIBS=../../libcrypto`
  - `$RC4ASM` defaults to C sources: `rc4_enc.c rc4_skey.c`
  - Arch-specific asm vars (`$RC4ASM_x86`, `_x86_64`, `_s390x`, `_parisc11`, `_parisc20_64`, `_c64xplus`)
  - Conditional `RC4_ASM` define via `$RC4DEF` when asm backend is selected.
- **Dependencies**:
  - Perlasm generators: `asm/*.pl` scripts, plus `../perlasm/x86asm.pl` dependency for `rc4-586.S`.
- **Integration role**:
  - Adds selected RC4 sources to `libcrypto`.
  - Also adds RC4 sources to `providers/liblegacy.a` when modules/shared are enabled, because deprecated RC4 symbols may not be exported by `libcrypto`.
  - Applies defines to both `libcrypto` and `liblegacy.a` to keep implementations consistent.
- **Risks/notes**:
  - Build-time behavior changes by target `asm_arch`; mismatches can silently switch between C/asm paths.
  - Legacy-provider coupling means RC4 availability depends on provider build configuration.

### `sources/security/openssl/crypto/rc4/rc4_enc.c`
- **Purpose**: Core RC4 PRGA/stream transform function `RC4()` (encrypt/decrypt are identical XOR stream ops).
- **Important symbols/config**:
  - Function: `void RC4(RC4_KEY *key, size_t len, const unsigned char *indata, unsigned char *outdata)`
  - State fields used: `key->x`, `key->y`, `key->data[256]`
  - Macro `LOOP(in, out)` performs one RC4 byte step (index update, swap, keystream byte, XOR).
  - Processes data in 8-byte unrolled loop, then tail bytes.
- **Dependencies**:
  - `internal/deprecated.h` (low-level API marked deprecated publicly)
  - `<openssl/rc4.h>` for `RC4_KEY`, `RC4_INT`
  - `"rc4_local.h"` internal compile context.
- **Integration role**:
  - Low-level primitive used by legacy/internal RC4 consumers; maintains state across calls via `key`.
- **Risks/notes**:
  - RC4 is cryptographically weak/deprecated; usage should be legacy-only.
  - Stateful API is not thread-safe if `RC4_KEY` is shared concurrently.
  - Macro-heavy, register-style C is performance-oriented but harder to audit.

### `sources/security/openssl/crypto/rc4/rc4_local.h`
- **Purpose**: Minimal internal header guard and includes for RC4 compilation unit consistency.
- **Important symbols/config**:
  - Guard: `OSSL_CRYPTO_RC4_LOCAL_H`
  - Includes `<openssl/opensslconf.h>` and `"internal/cryptlib.h"`.
- **Dependencies**:
  - Pulls OpenSSL config/platform definitions and internal cryptlib facilities.
- **Integration role**:
  - Shared local include for RC4 source files; central point for internal RC4-local declarations (currently sparse).
- **Risks/notes**:
  - Thin header now; future internal additions should avoid leaking deprecated RC4 internals beyond intended scope.

### `sources/security/openssl/crypto/rc4/rc4_skey.c`
- **Purpose**: RC4 key schedule setup (`RC4_set_key`) and capability string (`RC4_options`).
- **Important symbols/config**:
  - `RC4_options()` returns `"rc4(char)"` vs `"rc4(int)"` based on `sizeof(RC4_INT)`.
  - `RC4_set_key(RC4_KEY *key, int len, const unsigned char *data)` initializes permutation `key->data` and state `x,y`.
  - Macro `SK_LOOP` implements KSA mixing step with key byte cycling.
- **Dependencies**:
  - `internal/deprecated.h`, `<openssl/rc4.h>`, `"rc4_local.h"`, `<openssl/opensslv.h>`.
- **Integration role**:
  - Required setup step before `RC4()`; defines deterministic RC4 state from user key material.
- **Risks/notes**:
  - No local input validation in this function (e.g., `len` expectations); caller discipline is assumed.
  - RC4 KSA biases are known security issues; this is retained for compatibility, not modern secure design.
  - Uses fixed 256-byte permutation logic, tightly coupled to classic RC4 spec.

