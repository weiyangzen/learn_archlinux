# Research: sources/security/openssl/crypto/seed/seed_local.h

Source group: `group-026916-0205606611f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/seed/build.info`
- **Purpose**: Build manifest for SEED cipher sources in OpenSSL’s `crypto/seed` module.
- **Important symbols/config**
  - `LIBS=../../libcrypto`: primary target is `libcrypto`.
  - `$ALL=seed.c seed_ecb.c seed_cbc.c seed_cfb.c seed_ofb.c`: all SEED implementation units.
  - `SOURCE[../../libcrypto]=$ALL`: always compile into `libcrypto`.
  - Conditional block for `SOURCE[../../providers/liblegacy.a]=$ALL` when `deprecated-3.0` is disabled and `module/shared` are enabled.
- **Dependencies**: OpenSSL build system conditionals (`$disabled{...}`), provider legacy archive.
- **Integration role**: Ensures deprecated low-level SEED symbols remain linkable via `liblegacy.a` when no longer exported by `libcrypto`.
- **Risks**: Mis-set build flags can silently drop SEED symbol availability or duplicate symbol paths between libraries.
- **Study notes**: Track this file alongside provider/deprecation policy changes; it is the packaging contract, not crypto logic.

### `sources/security/openssl/crypto/seed/seed.c`
- **Purpose**: Core SEED block cipher implementation: key schedule, single-block encrypt/decrypt.
- **Important symbols/config**
  - Guarded by `#ifndef OPENSSL_NO_SEED`.
  - Uses `G_FUNC` nonlinear transform with either:
    - large precomputed `SS[4][256]` tables (speed), or
    - compact `SEED_Sbox[2][256]` path under `OPENSSL_SMALL_FOOTPRINT` (size reduction, noted perf penalty).
  - Round constants `KC0..KC15` (golden-ratio-derived schedule constants).
  - Exposed functions: `SEED_set_key`, `SEED_encrypt`, `SEED_decrypt`.
- **Dependencies**: `<openssl/seed.h>`, local macros/types from `seed_local.h`, deprecated internal header.
- **Integration role**: Provides primitive block operation consumed by ECB/CBC/CFB/OFB wrappers and generic OpenSSL mode helpers.
- **Risks**
  - Table-based implementation may have data-dependent memory access patterns (side-channel concern on some platforms).
  - Heavy macro use (`E_SEED`, schedule macros) makes auditing/debugging harder.
  - Correctness depends on strict 32-bit masking (`& 0xffffffff`) across platforms.
- **Study notes**: Read with `seed_local.h` open; most algorithm structure lives in macros expanded here.

### `sources/security/openssl/crypto/seed/seed_cbc.c`
- **Purpose**: CBC mode adapter for SEED.
- **Important symbols/config**
  - `SEED_cbc_encrypt(...)` dispatches by `enc` flag.
  - Calls `CRYPTO_cbc128_encrypt` / `CRYPTO_cbc128_decrypt` with `SEED_encrypt` / `SEED_decrypt`.
- **Dependencies**: `<openssl/modes.h>`, core SEED block functions.
- **Integration role**: Bridges SEED primitive to OpenSSL’s shared CBC engine.
- **Risks**: IV mutation semantics and `len` block-handling depend on generic mode helper behavior; callers must pass correct state.
- **Study notes**: Thin wrapper; most behavior is in `CRYPTO_cbc128_*`.

### `sources/security/openssl/crypto/seed/seed_cfb.c`
- **Purpose**: CFB128 mode adapter for SEED.
- **Important symbols/config**
  - `SEED_cfb128_encrypt(...)` forwards to `CRYPTO_cfb128_encrypt`.
  - Uses `num` as stream-position state and `enc` for direction.
- **Dependencies**: `<openssl/modes.h>`, `SEED_encrypt` block callback.
- **Integration role**: Enables streaming-style CFB processing using shared mode code.
- **Risks**: Incorrect `num` lifecycle by callers can corrupt stream synchronization.
- **Study notes**: No custom CFB logic here; wrapper correctness is mostly parameter wiring.

### `sources/security/openssl/crypto/seed/seed_ecb.c`
- **Purpose**: ECB mode one-block wrapper.
- **Important symbols/config**
  - `SEED_ecb_encrypt(...)` branches on `enc` and calls `SEED_encrypt` or `SEED_decrypt`.
- **Dependencies**: `<openssl/seed.h>`, core block functions.
- **Integration role**: Compatibility API for direct ECB use around primitive block operations.
- **Risks**: ECB mode is structurally insecure for patterned plaintext; this file does not enforce safe usage.
- **Study notes**: Minimal logic; useful as API compatibility shim.

### `sources/security/openssl/crypto/seed/seed_local.h`
- **Purpose**: Internal SEED implementation header with types and macroized round/key-schedule operations.
- **Important symbols/config**
  - `seed_word` type (`unsigned long` if `SEED_LONG`, else `unsigned int`) must behave as 32-bit arithmetic domain.
  - Endian conversion helpers: `char2word`, `word2char`, plus block helpers `CHAR2WORD`, `WORD2CHAR`.
  - Key schedule macros: `KEYSCHEDULE_UPDATE0/1`, `KEYUPDATE_TEMP`.
  - Round macro: `E_SEED(...)` (references `ks->data` round keys).
- **Dependencies**: `<openssl/e_os2.h>`, `<openssl/seed.h>`, `G_FUNC` supplied by `seed.c`.
- **Integration role**: Defines the low-level algorithm DSL used by `seed.c`; central to portability/performance.
- **Risks**
  - Macro side effects and implicit variable requirements reduce readability/safety.
  - Portability risk if `seed_word` width assumptions are broken.
- **Study notes**: This header is the best place to map SEED spec steps to code flow.

### `sources/security/openssl/crypto/seed/seed_ofb.c`
- **Purpose**: OFB128 mode adapter for SEED.
- **Important symbols/config**
  - `SEED_ofb128_encrypt(...)` forwards to `CRYPTO_ofb128_encrypt`.
  - Uses `num` and mutable `ivec` as OFB stream state.
- **Dependencies**: `<openssl/modes.h>`, `SEED_encrypt`.
- **Integration role**: Connects SEED primitive to shared OFB implementation.
- **Risks**: Stateful parameters (`ivec`, `num`) must be preserved correctly across calls.
- **Study notes**: Another thin mode wrapper; behavior dominated by generic `CRYPTO_ofb128_encrypt`.

