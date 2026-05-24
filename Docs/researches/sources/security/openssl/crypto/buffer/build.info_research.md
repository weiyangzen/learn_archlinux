# Research: sources/security/openssl/crypto/buffer/build.info

Source group: `group-026834-313dc629c333`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/buffer/buf_err.c`

**Purpose**
- Auto-generated error-string loader for the `BUF` library component.
- Registers reason strings with OpenSSL’s global error subsystem when enabled.

**Important symbols / configuration**
- `BUF_str_reasons[]`: `ERR_STRING_DATA` table; here it is effectively empty (`{0, NULL}` terminator only).
- `ossl_err_load_BUF_strings()`: idempotent-style loader; checks existing registration before loading.
- `#ifndef OPENSSL_NO_ERR`: compiles out error-string logic when error strings are disabled.

**Dependencies**
- Public error APIs: `<openssl/err.h>`.
- Buffer error identifiers: `<openssl/buffererr.h>`, internal `"crypto/buffererr.h"`.

**Integration role**
- Part of libcrypto error registration path for the buffer module.
- Even with no module-specific reason entries, keeps consistent module wiring with OpenSSL’s error framework.

**Risks / caveats**
- Minimal runtime impact; behavior depends on global error-string configuration.
- Empty reason table means no custom BUF reason text beyond generic error codes.

**Study notes**
- Generated via `util/mkerr.pl`; edits should be made in source definitions, not this file.
- Pattern matches other OpenSSL subsystem `*_err.c` loaders.

---

## FILE: `sources/security/openssl/crypto/buffer/buffer.c`

**Purpose**
- Implements dynamic buffer memory primitives (`BUF_MEM`) and byte-reversal utility used across crypto code.

**Important symbols / configuration**
- `LIMIT_BEFORE_EXPANSION` (`0x5ffffffc`): guard to keep `(len+3)/3*4` within signed-`int`-safe range.
- Constructors/destructor:
  - `BUF_MEM_new()`, `BUF_MEM_new_ex(flags)`, `BUF_MEM_free()`.
- Growth APIs:
  - `BUF_MEM_grow()`: resize with zero-fill of newly exposed bytes.
  - `BUF_MEM_grow_clean()`: also clears truncated tail / uses clear-realloc path.
- Secure-memory path:
  - `BUF_MEM_FLAG_SECURE` toggles secure alloc/free behavior.
  - `sec_alloc_realloc()` migrates existing data into secure allocation.
- Utility:
  - `BUF_reverse(out, in, size)`: copy-reverse if `in != NULL`, in-place reverse if `in == NULL`.

**Dependencies**
- Internal memory/error helpers via `"internal/cryptlib.h"` (e.g., `OPENSSL_zalloc`, `OPENSSL_clear_realloc`, `ERR_raise`).
- Public buffer types via `<openssl/buffer.h>`.
- C runtime: `<stdio.h>` plus memory ops (`memcpy`, `memset`).

**Integration role**
- Core low-level buffer management for libcrypto internals and callers using `BUF_MEM`.
- Also built into FIPS provider static archive (per `build.info`), indicating reuse in provider-side code paths.

**Risks / caveats**
- Expansion strategy rounds to `(len+3)/3*4`; callers should not assume exact `max == len`.
- On realloc failure, grow functions return `0` by setting `len = 0`; caller must treat return value as authoritative.
- `BUF_reverse` assumes valid non-overlapping buffers in copy mode; in-place mode only when `in == NULL`.
- Secure/non-secure transitions are explicit; incorrect flags usage can weaken expected data-clearing guarantees.

**Study notes**
- Compare `grow` vs `grow_clean` semantics carefully: truncation zeroing differs.
- Error path uses `ERR_LIB_BUF` + `ERR_R_PASSED_INVALID_ARGUMENT` for oversize requests.
- Good candidate for auditing memory-clearing guarantees and return-value handling in upstream callers.

---

## FILE: `sources/security/openssl/crypto/buffer/build.info`

**Purpose**
- Declares build targets/sources for buffer module in OpenSSL’s build metadata format.

**Important symbols / configuration**
- `LIBS=../../libcrypto`: associates module with libcrypto build.
- `SOURCE[../../libcrypto]=buffer.c buf_err.c`: both implementation and error-loader into libcrypto.
- `SOURCE[../../providers/libfips.a]=buffer.c`: only `buffer.c` included in FIPS provider static archive.

**Dependencies**
- Build-system-level dependency mapping rather than code-level includes.

**Integration role**
- Defines which artifacts consume buffer code.
- Notably excludes `buf_err.c` from `libfips.a`, consistent with provider-side constraints around error-string tables.

**Risks / caveats**
- Source list divergence across targets can create behavior differences (e.g., error string availability).
- Any future buffer source split requires synchronized updates here to avoid link/feature mismatches.

**Study notes**
- This file is the authoritative linkage map for this directory’s contribution to OpenSSL binaries/libraries.

