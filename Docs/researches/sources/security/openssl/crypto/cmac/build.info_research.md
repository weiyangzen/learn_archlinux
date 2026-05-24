# Research: sources/security/openssl/crypto/cmac/build.info

Source group: `group-026842-f4bf0394c71d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/cmac/build.info`

**Purpose**
- Declares CMAC source-to-library wiring in OpenSSL’s build metadata.

**Important symbols/configuration**
- `LIBS=../../libcrypto`: CMAC code links against `libcrypto`.
- `$COMMON=cmac.c`: Defines shared CMAC implementation unit.
- `SOURCE[../../libcrypto]=$COMMON`: Compiles `cmac.c` into main crypto library.
- `SOURCE[../../providers/libfips.a]=$COMMON`: Also compiles same source into FIPS provider static archive.

**Dependencies**
- Build-system `build.info` variable expansion and per-target `SOURCE[...]` mapping.

**Integration role**
- Ensures one CMAC implementation is reused consistently across both core `libcrypto` and FIPS provider artifact, reducing drift.

**Risks**
- Dual inclusion means behavior/security fixes in `cmac.c` affect both artifacts immediately; regressions also propagate to both.
- Any divergence in compile flags between targets could create subtle runtime differences despite shared source.

**Study notes**
- Good anchor file for tracing “where CMAC lands” in OpenSSL binaries/libraries before diving into runtime call paths.

---

## `sources/security/openssl/crypto/cmac/cmac.c`

**Purpose**
- Implements low-level CMAC context lifecycle and streaming MAC operations (`Init/Update/Final/Resume`) on top of EVP ciphers.
- Comment indicates low-level CMAC API is deprecated for public use but retained for internal use.

**Important symbols/configuration**
- `struct CMAC_CTX_st`:
  - `EVP_CIPHER_CTX *cctx` (cipher state),
  - subkeys `k1`, `k2`,
  - chaining/intermediate block `tbl`,
  - buffered tail `last_block`,
  - `nlast_block` state marker (`-1` = uninitialized).
- `LOCAL_BUF_SIZE 2048`: batch buffer for `CMAC_Update` throughput optimization.
- `make_kn(...)`: CMAC subkey derivation (left shift + reduction polynomial `0x87` for 128-bit blocks, else `0x1b`).
- Core APIs:
  - Allocation/cleanup: `CMAC_CTX_new`, `CMAC_CTX_cleanup`, `CMAC_CTX_free`, `CMAC_CTX_copy`.
  - Init path: `ossl_cmac_init` (parameterized EVP init) + wrapper `CMAC_Init` (legacy `ENGINE *impl`, asserted NULL).
  - Streaming: `CMAC_Update`.
  - Finalization: `CMAC_Final`.
  - Continuation after final: `CMAC_resume`.

**Dependencies**
- Internal headers: `internal/deprecated.h`, `internal/cryptlib.h`, `crypto/cmac.h`, `internal/common.h`.
- OpenSSL public headers: `<openssl/cmac.h>`, `<openssl/err.h>`.
- EVP APIs: `EVP_EncryptInit_ex2`, `EVP_CIPHER_CTX_get_block_size`, `EVP_CIPHER_CTX_set_key_length`, `EVP_Cipher`, `EVP_CIPHER_CTX_copy`, etc.
- Memory/security primitives: `OPENSSL_malloc/free`, `OPENSSL_cleanse`, `ossl_assert`.

**Integration role**
- Bridges CMAC semantics to generic EVP block cipher machinery, so CMAC can operate with different block ciphers/providers.
- Included in both `libcrypto` and FIPS archive per `build.info`, making this implementation a shared cryptographic core path.

**Risks**
- Stateful API misuse risk: operations fail/invalid when `nlast_block == -1`; callers must respect init/final/resume ordering.
- `CMAC_Update` buffer and block math are performance-tuned and subtle; edge-case regressions likely if modified.
- `CMAC_resume` depends on preserved `tbl`/`last_block` semantics; changes in finalization behavior can silently break resumability.
- Legacy API surface (`CMAC_Init` with `ENGINE`) is constrained (`impl` must be NULL), so compatibility assumptions may fail in old integrations.
- Security-sensitive code: incorrect cleansing, block handling, or subkey logic could cause MAC forgery/interoperability issues.

**Study notes**
- Read flow in this order: `ossl_cmac_init` -> `CMAC_Update` -> `CMAC_Final` -> `CMAC_resume`.
- Verify invariants around `nlast_block`, block size retrieval, and when `tbl` is meaningful.
- For audits, focus on:
  - partial-block transitions in `CMAC_Update`,
  - subkey derivation in `make_kn`,
  - final block selection (`k1` for full block, `k2` + `0x80` padding otherwise),
  - cleansing on failure paths.

