# Research: sources/security/openssl/crypto/hmac/hmac_local.h

Source group: `group-026876-f237ffe1b9d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/crypto/hmac/build.info`

**Purpose**
- Build recipe for OpenSSL’s low-level HMAC implementation, including optional s390x accelerated source selection.

**Important symbols / configuration**
- `LIBS=../../libcrypto`: ties this unit to libcrypto build context.
- `$COMMON=hmac.c`: baseline implementation always included.
- Conditional asm block:
  - Only active when asm is enabled and `perlasm_scheme != '31'`.
  - Sets s390x-specific source: `$HMACASM_s390x=hmac_s390x.c`.
  - Sets macro gate: `$HMACDEF_s390x=OPENSSL_HMAC_S390X`.
- `DEFINE[...]=$HMACDEF` applies the same feature macro to:
  - `../../libcrypto`
  - `../../providers/libfips.a`
- `SOURCE[...]=$COMMON $HMACASM` ensures both normal and FIPS provider static lib can compile with/without s390x path.

**Dependencies**
- Build-system variable expansion by target arch (`$target{asm_arch}`).
- Source files `hmac.c` and optionally `hmac_s390x.c`.

**Integration role**
- Central switch that keeps HMAC source selection consistent between libcrypto and FIPS provider build artifacts.

**Risks**
- Mis-set target/perlasm conditions could silently disable hardware path.
- Macro/source mismatch would break `#ifdef OPENSSL_HMAC_S390X` expectations.

**Study notes**
- Track this file first when investigating “why s390x KMAC path is/isn’t compiled.”
- Important that both libcrypto and provider receive identical macro define.

---

### FILE: `sources/security/openssl/crypto/hmac/hmac.c`

**Purpose**
- Core low-level HMAC API implementation (`HMAC_Init_ex`, `HMAC_Update`, `HMAC_Final`, context lifecycle, one-shot `HMAC` wrapper).

**Important symbols / configuration**
- `HMAC_MAX_MD_CBLOCK_SIZE` usage for pad/key buffers.
- `HMAC_Init_ex`:
  - Rejects digest changes without valid key.
  - Rejects non-NULL `ENGINE *impl` (legacy engine path not supported here).
  - Rejects XOF digests (`EVP_MD_xof`), e.g., SHAKE.
  - Conditionally delegates to `s390x_HMAC_init` when enabled.
- Internal HMAC construction:
  - Key normalization (hash if key longer than block size; zero-pad).
  - Inner pad `0x36`, outer pad `0x5c`.
- Context management:
  - `HMAC_CTX_new/reset/free/copy`, plus internal cleanup/allocation helpers.
- One-shot `HMAC(...)` now uses `EVP_Q_mac` with algorithm name `"HMAC"` and digest name from `EVP_MD`.

**Dependencies**
- EVP digest APIs (`EVP_Digest*`, `EVP_MD_CTX_*`, `EVP_Q_mac`).
- OpenSSL memory/sanitization (`OPENSSL_zalloc`, `OPENSSL_cleanse`, `OPENSSL_free`).
- Optional s390x hooks from `hmac_local.h`.

**Integration role**
- Compatibility layer for deprecated public low-level APIs while internally bridging to modern EVP/provider MAC operations.
- Runtime branch point into platform acceleration without changing caller API.

**Risks**
- Static buffer in one-shot `HMAC` (`static_md`) is not thread-safe when caller passes `md == NULL`.
- Correctness depends on strict context state flow (`Init` -> `Update` -> `Final`).
- Sensitive material handling relies on explicit cleanse paths; early-return paths must remain audited.
- Deprecated API surface may hide subtle behavior differences vs direct EVP_MAC usage.

**Study notes**
- For migration research: compare this legacy flow with provider-native EVP_MAC HMAC behavior.
- For security review: inspect all error paths around key processing and context copy/reset.

---

### FILE: `sources/security/openssl/crypto/hmac/hmac_local.h`

**Purpose**
- Internal HMAC context definition and private platform-extension interface (especially s390x).

**Important symbols / configuration**
- `HMAC_MAX_MD_CBLOCK_SIZE 144` (comment indicates SHA3-224 block size as current max case).
- `struct hmac_ctx_st` fields:
  - Generic state: `md`, `md_ctx`, `i_ctx`, `o_ctx`.
  - `plat` union for platform-specific state.
- Under `OPENSSL_HMAC_S390X`:
  - s390x fields: `fc`, `blk_size`, `ikp`, `iimp`, buffering (`buf`, `size`, `num`), and aligned parameter union for 224/256 vs 384/512 families.
  - `HMAC_S390X_BUF_NUM_BLOCKS 64`.
  - Function prototypes for s390x init/update/final/copy/cleanup.

**Dependencies**
- Internal headers for alignment/types (`internal/common.h`, `internal/numbers.h`).
- SHA digest length/types (`openssl/sha.h`).
- Compile-time macro `OPENSSL_HMAC_S390X`.

**Integration role**
- Shared contract between generic HMAC logic (`hmac.c`) and s390x optimized backend (`hmac_s390x.c`).

**Risks**
- Struct layout and type correctness are architecture-sensitive; mistakes can break low-level instruction parameter passing.
- Macro-gated fields/functions require build config consistency with `build.info`.

**Study notes**
- This header is the authoritative map for HMAC state ownership and cleanup obligations.
- `plat.s390x` lifecycle should be reviewed alongside `HMAC_CTX_reset/free/copy`.

---

### FILE: `sources/security/openssl/crypto/hmac/hmac_s390x.c`

**Purpose**
- s390x hardware-accelerated HMAC backend using KMAC instructions for SHA2-224/256/384/512.

**Important symbols / configuration**
- File is fully gated by `#ifdef OPENSSL_HMAC_S390X`.
- `s390x_fc_from_md`:
  - Maps EVP digest identity to s390x function code constants.
  - Verifies hardware capability bits (`OPENSSL_s390xcap_P.kmac`).
- `s390x_call_kmac`:
  - Builds function-code flags (`IKP`, `IIMP`).
  - Updates message bit-length accumulator (`imbl`) by family width.
  - Invokes `s390x_kmac(...)`.
- Init/update/final flow:
  - `s390x_HMAC_init`: digest suitability, block size, buffer allocation/reset, key preprocessing.
  - `s390x_HMAC_update`: buffered streaming with full-block direct processing.
  - `s390x_HMAC_final`: marks last block (`iimp=0`), final call, result extraction by digest.
- State management:
  - `s390x_HMAC_CTX_copy` deep-copies platform state and buffered data.
  - `s390x_HMAC_CTX_cleanup` clears sensitive memory and resets flags.

**Dependencies**
- `arch/s390x_arch.h` for instruction interface/constants/capability bits.
- EVP digest functions for key hashing when key > block size.
- OpenSSL error and memory APIs (`ERR_raise`, `OPENSSL_clear_free`, `OPENSSL_memdup`, `OPENSSL_cleanse`).

**Integration role**
- Optional fast-path called by generic `hmac.c`; returns `-1` from init when unsupported so generic code can continue on software path.

**Risks**
- State flags (`ikp`, `iimp`) enforce strict call ordering; misuse triggers update/final errors.
- Bit-length accounting correctness is critical; overflow/width handling relies on correct `uint64_t`/`uint128_t` usage.
- Buffering logic is performance-sensitive and easy to regress with off-by-one/block-boundary bugs.
- Hardware capability detection mismatch would cause fallback gaps or incorrect attempted acceleration.

**Study notes**
- Key behavioral nuance: init returns `-1` for “not supported” (not hard failure), enabling transparent fallback.
- Good candidate for targeted vector tests: zero-length update, exact block boundaries, very large input, ctx copy mid-stream.

