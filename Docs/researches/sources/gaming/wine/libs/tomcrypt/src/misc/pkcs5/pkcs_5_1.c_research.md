# Research: sources/gaming/wine/libs/tomcrypt/src/misc/pkcs5/pkcs_5_1.c

Source group: `group-020218-65ba0e5af5f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/misc/pkcs5/pkcs_5_1.c`

**Purpose**
Implements PKCS#5 v1 key derivation in two modes:
- strict PKCS#5 v1 (`pkcs_5_alg1`)
- OpenSSL `EVP_BytesToKey`-compatible extension for longer outputs (`pkcs_5_alg1_openssl`)

Core logic is centralized in static `_pkcs_5_alg1_common(..., openssl_compat)`.

**Important symbols / configuration**
- Compile guard: `#ifdef LTC_PKCS_5`
- Entry points:
  - `int pkcs_5_alg1(...)` (strict mode)
  - `int pkcs_5_alg1_openssl(...)` (OpenSSL-compatible mode)
- Internal controls:
  - `openssl_compat` toggles single-block strict behavior vs multi-block extension.
  - `iteration_count` drives rehash loop (`while (--iter)`).
  - Salt is fixed to 8 bytes in this implementation (`process(..., salt, 8)`).
- Memory/cleanup macros: `XMALLOC`, `XFREE`, `XMEMCPY`, optional `zeromem` under `LTC_CLEAN_STACK`.

**Dependencies**
- `tomcrypt.h`
- Hash subsystem APIs:
  - `hash_is_valid`, `hash_descriptor[hash_idx].{init,process,done}`
  - `hash_memory`
- Constants/types: `MAXBLOCKSIZE`, `hash_state`, error codes (`CRYPT_OK`, `CRYPT_MEM`).

**Integration role**
Provides backward-compatible password-to-key derivation for legacy schemes and OpenSSL-interoperable flows (notably `openssl enc` style derivation).

**Risks / edge cases**
- `iteration_count` is not validated for `<=0`; with `iter` as unsigned long, non-positive input can underflow semantics and produce unexpected behavior.
- Strict mode sets `*outlen = hashsize` even if caller provided smaller buffer, which may be surprising contract-wise (though copy is bounded by provided length).
- OpenSSL-compatible mode intentionally extends beyond PKCS#5 v1 spec; interoperability gain but weaker modern security posture (especially if used with MD5/low iterations).

**Study notes**
- Compare this with PBKDF2 implementation (`pkcs_5_alg2`) to understand security/compatibility tradeoffs.
- Track call sites to see whether strict or OpenSSL mode is used and what hash/iteration defaults are chosen.

---

### `sources/gaming/wine/libs/tomcrypt/src/misc/pkcs5/pkcs_5_2.c`

**Purpose**
Implements PKCS#5 v2 / PBKDF2 via HMAC PRF (`pkcs_5_alg2`), supporting arbitrary salt length and derived key length.

**Important symbols / configuration**
- Compile guard: `#ifdef LTC_PKCS_5`
- Entry point: `int pkcs_5_alg2(...)`
- PBKDF2 block flow:
  - `U1 = PRF(P, S || INT(blkno))`
  - `U2..Uc = PRF(P, Uprev)` repeated `iteration_count-1` times
  - XOR accumulation into output block buffer
- Block counter encoded with `STORE32H(blkno, ...)` (big-endian 32-bit block index).
- Output length managed through `left/stored`, supports multi-block expansion.

**Dependencies**
- `tomcrypt.h`
- Hash/HMAC APIs:
  - `hash_is_valid`
  - `hmac_init`, `hmac_process`, `hmac_done`, `hmac_memory`
- Memory helpers/macros: `XMALLOC`, `XFREE`, `XMEMCPY`, `zeromem`, `MAXBLOCKSIZE`.
- Types/constants: `hmac_state`, `ulong32`, `CRYPT_*`.

**Integration role**
This is the modern KDF path in LibTomCrypt for password-based key derivation, suitable for generating keys of arbitrary length with configurable iteration hardening.

**Risks / edge cases**
- No explicit validation that `iteration_count >= 1`; zero/negative values effectively skip intended strengthening loop behavior.
- `blkno` is `ulong32`; extremely large `outlen` could overflow block index in theory.
- Security depends heavily on caller-selected hash and iteration count; weak parameters remain possible at integration points.

**Study notes**
- Verify how callers choose `hash_idx` and `iteration_count`; that determines real security.
- Contrast with `pkcs_5_alg1` usage to identify legacy compatibility paths vs preferred PBKDF2 paths.

