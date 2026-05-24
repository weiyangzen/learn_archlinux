# Research: sources/security/openssl/crypto/camellia/cmll_local.h

Source group: `group-026835-05f3e8c090ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/camellia/build.info`
- **Purpose**: Build recipe for Camellia objects linked into `../../libcrypto`, including C and optional architecture-specific assembly.
- **Important symbols/config**:
  - `LIBS=../../libcrypto`
  - `$CMLLASM` default: `camellia.c cmll_misc.c cmll_cbc.c`
  - Arch overrides: `$CMLLASM_x86`, `$CMLLASM_x86_64`, `$CMLLASM_sparcv9`
  - `DEFINE[../../libcrypto]=$CMLLDEF` where `$CMLLDEF=CMLL_ASM` when asm path selected
  - `SOURCE[../../libcrypto]` adds mode wrappers (`cmll_ecb/ofb/cfb/ctr.c`) plus `$CMLLASM`
  - `GENERATE[...]` rules produce asm from perl generators.
- **Dependencies**: OpenSSL unified build system, perl asm scripts under `asm/` and `../perlasm/`.
- **Integration role**: Decides whether Camellia core comes from portable C or optimized asm, and wires mode wrappers into libcrypto.
- **Risks**: Target/asm-arch mismatch can silently choose non-optimized path; generated asm depends on perl tooling correctness.
- **Study notes**: Key control point for performance behavior and symbol set (`CMLL_ASM`) used by conditional code.

---

### `sources/security/openssl/crypto/camellia/camellia.c`
- **Purpose**: Core Camellia algorithm implementation: key schedule + block encrypt/decrypt (round-based and key-length wrappers).
- **Important symbols/config**:
  - Endian helpers: `GETU32`, `PUTU32`
  - Bit ops: `RightRotate`, `LeftRotate`, `RotLeft128`
  - Tables/constants: `Camellia_SBOX[4][256]`, `SIGMA[]`
  - Core macro: `Camellia_Feistel(...)`
  - APIs: `Camellia_Ekeygen`, `Camellia_EncryptBlock_Rounds`, `Camellia_DecryptBlock_Rounds`, plus `Camellia_EncryptBlock/DecryptBlock`.
- **Dependencies**: `openssl/camellia.h`, local `cmll_local.h`; relies on `KEY_TABLE_TYPE`/`CAMELLIA_KEY` layout from OpenSSL headers.
- **Integration role**: Cryptographic primitive used by `cmll_misc.c` and all cipher-mode wrappers.
- **Risks**:
  - Table-based S-box lookups are not constant-time cache-wise on typical CPUs.
  - Macro-heavy logic is sensitive to type/shift assumptions (`u32` width, rotate constraints).
  - Key schedule branching for 128/192/256 must stay spec-exact.
- **Study notes**: Read alongside Camellia spec sections on Feistel and FL/FLINV layers; map `grandRounds` (`3` for 128-bit, `4` for 192/256).

---

### `sources/security/openssl/crypto/camellia/cmll_cbc.c`
- **Purpose**: CBC mode adapter for Camellia using generic OpenSSL mode helpers.
- **Important symbols/config**:
  - `Camellia_cbc_encrypt(...)`
  - Selects `CRYPTO_cbc128_encrypt` vs `CRYPTO_cbc128_decrypt` by `enc`.
  - Casts `Camellia_encrypt/decrypt` to `block128_f`.
- **Dependencies**: `openssl/modes.h`, `openssl/camellia.h`.
- **Integration role**: Thin compatibility wrapper exposing low-level Camellia CBC API.
- **Risks**: No padding handling here (caller responsibility); IV mutation semantics inherited from `CRYPTO_cbc128_*`.
- **Study notes**: Behavior mostly delegated; correctness depends on shared modes implementation.

---

### `sources/security/openssl/crypto/camellia/cmll_cfb.c`
- **Purpose**: CFB mode wrappers (128/1/8-bit feedback variants) for Camellia.
- **Important symbols/config**:
  - `Camellia_cfb128_encrypt`, `Camellia_cfb1_encrypt`, `Camellia_cfb8_encrypt`
  - Uses `CRYPTO_cfb128_encrypt`, `_1_encrypt`, `_8_encrypt`.
  - Stateful `*num` tracks partial-block position.
- **Dependencies**: `openssl/modes.h`, Camellia block encrypt function.
- **Integration role**: Exposes streaming-style CFB APIs over Camellia block primitive.
- **Risks**: Mismanaging `num`/IV across calls breaks stream continuity; `cfb1` expects MSB-first packed bits.
- **Study notes**: Good file to understand OpenSSL’s “mode glue” pattern: all logic in shared `CRYPTO_*` helpers.

---

### `sources/security/openssl/crypto/camellia/cmll_ctr.c`
- **Purpose**: CTR mode wrapper for Camellia.
- **Important symbols/config**:
  - `Camellia_ctr128_encrypt(...)`
  - Delegates to `CRYPTO_ctr128_encrypt(...)`
  - Uses `ivec`, `ecount_buf`, `*num` incremental state.
- **Dependencies**: `openssl/modes.h`, Camellia block encrypt.
- **Integration role**: Provides low-level CTR API with externalized counter/keystream state.
- **Risks**: Caller must enforce nonce/counter uniqueness; state reuse causes catastrophic confidentiality loss.
- **Study notes**: API is symmetric for encrypt/decrypt (CTR keystream XOR model).

---

### `sources/security/openssl/crypto/camellia/cmll_ecb.c`
- **Purpose**: ECB single-block wrapper for Camellia.
- **Important symbols/config**:
  - `Camellia_ecb_encrypt(...)`
  - Branch on `CAMELLIA_ENCRYPT` to call `Camellia_encrypt` or `Camellia_decrypt`.
- **Dependencies**: `openssl/camellia.h`, `cmll_local.h` (for internal symbols visibility).
- **Integration role**: Minimal compatibility entrypoint for ECB semantics.
- **Risks**: ECB mode itself is pattern-leaking/insecure for structured plaintext; wrapper does no mitigation.
- **Study notes**: Essentially dispatch-only; useful as reference for low-level API behavior.

---

### `sources/security/openssl/crypto/camellia/cmll_local.h`
- **Purpose**: Internal Camellia header shared by implementation units.
- **Important symbols/config**:
  - Type aliases: `u32`, `u8`
  - Prototypes for keygen and block functions (`*_Rounds`, key-length wrappers).
- **Dependencies**: `openssl/camellia.h` for `KEY_TABLE_TYPE` and public key struct/types.
- **Integration role**: Contract boundary between core (`camellia.c`) and wrapper/entry files (`cmll_misc.c`, ecb).
- **Risks**: Assumes `unsigned int` is suitable 32-bit type; portability depends on platform/compiler ABI expectations.
- **Study notes**: Central map of internal callable surface.

---

### `sources/security/openssl/crypto/camellia/cmll_misc.c`
- **Purpose**: Public-facing low-level Camellia key setup and block encrypt/decrypt adapters.
- **Important symbols/config**:
  - `Camellia_set_key(userKey, bits, key)` validates args and key size.
  - Sets `key->grand_rounds = Camellia_Ekeygen(...)`.
  - `Camellia_encrypt` / `Camellia_decrypt` call `*_Rounds` using precomputed key schedule.
- **Dependencies**: `camellia.c` internals via `cmll_local.h`; public `CAMELLIA_KEY` layout from `openssl/camellia.h`.
- **Integration role**: Bridges external API to internal round engine and key schedule.
- **Risks**: Returns integer error codes (`-1/-2`) rather than rich error stack; callers must check return status.
- **Study notes**: Best starting point for call graph from external API into core implementation.

---

### `sources/security/openssl/crypto/camellia/cmll_ofb.c`
- **Purpose**: OFB mode wrapper for Camellia.
- **Important symbols/config**:
  - `Camellia_ofb128_encrypt(...)`
  - Delegates to `CRYPTO_ofb128_encrypt(...)`
  - Uses mutable `ivec` and position `*num`.
- **Dependencies**: `openssl/modes.h`, Camellia block encrypt.
- **Integration role**: Streaming OFB compatibility API built on shared OpenSSL mode helper.
- **Risks**: State/IV reuse across messages leaks keystream XOR; caller must manage IV lifecycle.
- **Study notes**: Like CTR/CFB wrappers, contains no cipher logic beyond delegation and parameter plumbing.

