# Research: sources/security/openssl/crypto/rc5/rc5_local.h

Source group: `group-026910-64ca8166d68e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/rc5/build.info`

- **Purpose**: Build recipe for RC5 sources in OpenSSL’s `crypto/rc5` subtree.
- **Important symbols/config**:
  - `LIBS=../../libcrypto`
  - `$RC5ASM` defaults to `rc5_enc.c`; may switch to `rc5-586.S` for x86 asm builds.
  - `RC5_ASM` macro is set when arch-specific asm is selected.
  - `$ALL` includes key schedule + ECB + core encrypt + CFB64 + OFB64.
  - Conditional duplication into `../../providers/liblegacy.a` when deprecated symbols are enabled in a non-module/shared-disabled build combination.
  - `GENERATE[rc5-586.S]=asm/rc5-586.pl` with explicit perlasm dependencies.
- **Dependencies**: OpenSSL build-system conditionals (`$disabled{...}`, `$target{asm_arch}`), perlasm scripts.
- **Integration role**: Controls whether RC5 is provided from `libcrypto`, `liblegacy.a`, and/or architecture asm path.
- **Risks**: Feature exposure depends on multiple build flags; easy to misread RC5 availability if only runtime/provider config is inspected.
- **Study notes**: Trace `deprecated-3.0`, `module`, and `shared` flag combinations when auditing RC5 presence.

## `sources/security/openssl/crypto/rc5/rc5_ecb.c`

- **Purpose**: Implements single-block RC5-32 ECB encrypt/decrypt wrapper.
- **Important symbols/config**:
  - `RC5_32_ecb_encrypt(...)`
  - Uses `c2l`/`l2c` marshaling macros (little-endian word packing).
  - Dispatches to `RC5_32_encrypt` or `RC5_32_decrypt` by `encrypt` flag.
- **Dependencies**: `<openssl/rc5.h>`, `rc5_local.h`, deprecated internal API allowance.
- **Integration role**: Thin mode wrapper around the core block primitive.
- **Risks**: ECB mode is pattern-leaking and generally unsafe for structured data; function does no padding/length validation.
- **Study notes**: Good minimal entry point to understand data packing and block primitive interface.

## `sources/security/openssl/crypto/rc5/rc5_enc.c`

- **Purpose**: Core RC5 block operations and CBC mode implementation.
- **Important symbols/config**:
  - `RC5_32_cbc_encrypt(...)` handles both encrypt/decrypt, including partial final block logic via `c2ln`/`l2cn`.
  - `RC5_32_encrypt(...)` and `RC5_32_decrypt(...)` implement round function expansions.
  - Round-dependent behavior: explicitly supports 12 and 16 rounds branches.
  - Uses `E_RC5_32` / `D_RC5_32` macros from `rc5_local.h`.
- **Dependencies**: `RC5_32_KEY` schedule from key setup; rotation/packing macros from local header.
- **Integration role**: Central RC5 computation path used by mode wrappers and potentially asm replacement.
- **Risks**:
  - Legacy C idioms (`register`, macro-heavy arithmetic) reduce readability and increase maintenance risk.
  - Variable-time operations and legacy cipher status make it unsuitable for new secure designs.
  - CBC partial-block handling is nontrivial; misuse at API boundary can cause interoperability bugs.
- **Study notes**: Compare C path with optional asm (`rc5-586.S`) for behavior parity and performance assumptions.

## `sources/security/openssl/crypto/rc5/rc5_local.h`

- **Purpose**: Internal RC5 helpers/macros for packing, rotates, constants, and round transforms.
- **Important symbols/config**:
  - Byte/word conversion macros: `c2l`, `c2ln`, `l2c`, `l2cn`.
  - Rotate macros: compiler/arch-specific inline asm variants, with portable fallbacks.
  - RC5 constants: `RC5_32_P`, `RC5_32_Q`, mask `RC5_32_MASK`.
  - Round macros: `E_RC5_32`, `D_RC5_32`.
- **Dependencies**: Compiler/arch preprocessor branches (`_MSC_VER`, `__GNUC__`, x86/x86_64 checks, asm disable flags).
- **Integration role**: Shared low-level contract across key setup and mode/block implementations.
- **Risks**:
  - Macro side effects and pointer mutation semantics are subtle (explicit notes warn nonstandard increment behavior in `c2ln`/`l2cn`).
  - Inline asm branches may have portability/toolchain edge cases.
- **Study notes**: Understand these macros first; most RC5 source behavior is encoded here rather than in standalone functions.

## `sources/security/openssl/crypto/rc5/rc5_skey.c`

- **Purpose**: RC5 key expansion (`RC5_32_set_key`), producing round subkeys.
- **Important symbols/config**:
  - Validates `len <= 255`.
  - Accepts round counts 8/12/16; defaults to 16 otherwise.
  - Initializes `S[]` with `RC5_32_P` and increments by `RC5_32_Q`.
  - Mix loop runs `3 * max(t, c)` iterations with data-dependent rotates.
- **Dependencies**: `RC5_32_KEY` struct layout, conversion macros, rotate macro.
- **Integration role**: Required precondition for all RC5 encrypt/decrypt mode functions.
- **Risks**:
  - Silent round coercion to 16 may hide caller configuration mistakes.
  - No explicit key material cleansing in this function.
- **Study notes**: Map this implementation to RC5 spec key schedule steps to verify correctness and round handling assumptions.

## `sources/security/openssl/crypto/rc5/rc5cfb64.c`

- **Purpose**: Implements RC5 CFB-64 streaming mode (encrypt/decrypt).
- **Important symbols/config**:
  - `RC5_32_cfb64_encrypt(...)` with `*num` tracking byte offset within 64-bit feedback block.
  - Regenerates keystream by encrypting current IV when `n == 0`.
  - Decrypt path updates IV with ciphertext byte (`cc`) before XOR output.
- **Dependencies**: Core `RC5_32_encrypt`, packing macros, caller-managed `ivec` and `num`.
- **Integration role**: Stateful stream-like mode adapter for RC5 block cipher.
- **Risks**:
  - API is stateful and mutation-heavy (`ivec`, `num`); incorrect caller reuse causes corruption.
  - No misuse resistance/authentication.
- **Study notes**: Verify expected `num` lifecycle across chunked I/O; most integration bugs appear there.

## `sources/security/openssl/crypto/rc5/rc5ofb64.c`

- **Purpose**: Implements RC5 OFB-64 mode.
- **Important symbols/config**:
  - `RC5_32_ofb64_encrypt(...)` (same function for encrypt/decrypt in OFB).
  - Uses `*num` for byte offset and updates IV only if a fresh block was generated (`save` flag).
  - Maintains local `d[8]` keystream bytes from encrypted `ti`.
- **Dependencies**: Core `RC5_32_encrypt`, local conversion macros, caller-managed state.
- **Integration role**: Alternate streaming mode with feedback from keystream state rather than ciphertext.
- **Risks**:
  - Stateful API can desynchronize across calls if `ivec`/`num` not preserved correctly.
  - No integrity/authentication; bit-flip attacks remain possible at protocol level.
- **Study notes**: Contrast with CFB implementation to understand feedback-state differences and IV update timing.

