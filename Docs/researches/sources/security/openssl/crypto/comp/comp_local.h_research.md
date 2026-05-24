# Research: sources/security/openssl/crypto/comp/comp_local.h

Source group: `group-026847-cbe7e62f6735`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/crypto/comp/build.info`
- **Purpose**: Build manifest for the `crypto/comp` module; adds compression support objects into `../../libcrypto`.
- **Important symbols/config**: `LIBS=../../libcrypto`; `SOURCE[../../libcrypto]` includes `comp_lib.c`, `comp_err.c`, and codec backends (`c_brotli.c`, `c_zstd.c`, `c_zlib.c`).
- **Dependencies**: Implicitly ties this subtree to libcrypto build config and feature macros (`OPENSSL_NO_*`, `*_SHARED`) used inside source files.
- **Integration role**: Central wiring point that ensures the COMP core + selected backend implementations are linked into libcrypto.
- **Risks**: If a backend source remains listed but its external dependency is absent/misconfigured, build/runtime behavior depends on feature guards and DSO path setup.
- **Study notes**: Cross-check with top-level OpenSSL build config to see when each backend is enabled/disabled.

### FILE: `sources/security/openssl/crypto/comp/c_brotli.c`
- **Purpose**: Brotli backend for OpenSSL COMP API plus Brotli BIO filter (`BIO_f_brotli`).
- **Important symbols/config**:
  - Feature gates: `OPENSSL_NO_BROTLI`, `BROTLI_SHARED`.
  - Methods: `COMP_brotli()` (stateful), `COMP_brotli_oneshot()`.
  - One-time init: `CRYPTO_ONCE brotli_once`, `ossl_comp_brotli_init`.
  - Shared-load function pointers + `DSO_load/DSO_bind_func` for encoder/decoder symbols.
  - Cleanup hook: `ossl_comp_brotli_cleanup()` (also called from global cleanup path).
- **Dependencies**: Brotli C API (`brotli/encode.h`, `brotli/decode.h`), OpenSSL memory/error APIs, internal BIO and DSO layers.
- **Integration role**: Supplies both block compression methods (`COMP_METHOD`) and streaming BIO transform for stackable I/O pipelines.
- **Risks**:
  - Stateful block compression uses `BROTLI_OPERATION_FLUSH` per call and treats leftover input/output as hard error; caller buffer sizing is strict.
  - Runtime symbol resolution under `BROTLI_SHARED` can silently disable support if any symbol is missing.
  - Error depth differs by path: BIO path reports decoder error strings; block COMP path mostly returns `-1`.
- **Study notes**: Compare with zlib/zstd behavior for flush/frame semantics; verify whether per-call flush matches expected TLS/COMP usage patterns.

### FILE: `sources/security/openssl/crypto/comp/c_zlib.c`
- **Purpose**: zlib backend for COMP API plus zlib BIO filter (`BIO_f_zlib`).
- **Important symbols/config**:
  - Feature gates: `OPENSSL_NO_ZLIB`, `ZLIB_SHARED`.
  - Methods: `COMP_zlib()` (stateful), `COMP_zlib_oneshot()`.
  - Dynamic loading path via `zlib_dso` and bound symbols (`compress`, `inflate`, `deflate`, etc.).
  - Cleanup: `ossl_comp_zlib_cleanup()`.
- **Dependencies**: `zlib.h`, OpenSSL alloc/error/BIO helpers, optional DSO loader on shared-runtime mode.
- **Integration role**: Legacy/mainstream compression backend; exposes both direct COMP block API and BIO streaming transform.
- **Risks**:
  - Mixed `size_t`/`int`/`uLongf` conversions can truncate on edge sizes; code guards some but not all paths uniformly.
  - `zlib_stateful_expand_block` returns `0` when `state == NULL` (inconsistent with many other error paths returning `-1`).
  - `BIO_C_SET_BUFF_SIZE` frees buffers and recreates state lazily; callers changing size mid-stream may hit subtle behavior.
- **Study notes**: Validate caller expectations for zero/negative returns; review compatibility assumptions with historic OpenSSL COMP users.

### FILE: `sources/security/openssl/crypto/comp/c_zstd.c`
- **Purpose**: Zstandard backend for COMP API plus zstd BIO filter (`BIO_f_zstd`).
- **Important symbols/config**:
  - Feature gates: `OPENSSL_NO_ZSTD`, `ZSTD_SHARED`.
  - Compile-time checks enforce zstd header/version (`ZSTD_H_235446`, `>=1.4.x` within major 1).
  - Methods: `COMP_zstd()` (stateful), `COMP_zstd_oneshot()`.
  - Shared runtime loading (`zstd_dso`) and function pointer binding for stream/oneshot/error helpers.
  - Static-link path can use custom allocators (`ZSTD_customMem`).
- **Dependencies**: `zstd.h`, OpenSSL error/BIO/thread-once/DSO infrastructure.
- **Integration role**: Modern high-performance backend with both block and BIO streaming support.
- **Risks**:
  - `bio_zstd_write` uses `ZSTD_e_end` for each write chunk, effectively ending frames per call; this differs from “continue then flush” style and may impact framing/perf expectations.
  - Pending-status ctrl logic is simplistic (`BIO_CTRL_WPENDING`/`PENDING`) and may over-report readiness.
  - Shared mode disables custom allocators; memory behavior differs between static and shared linkage.
- **Study notes**: Inspect upstream callers to confirm expected frame boundaries in BIO write path; compare to brotli/zlib consistency.

### FILE: `sources/security/openssl/crypto/comp/comp_err.c`
- **Purpose**: Generated COMP error-string table and loader.
- **Important symbols/config**:
  - `COMP_str_reasons[]` maps `COMP_R_*` codes (brotli/zlib/zstd errors and “not supported” cases) to text.
  - `ossl_err_load_COMP_strings()` loads strings if not already present.
  - Guards: `OPENSSL_NO_COMP`, `OPENSSL_NO_ERR`.
- **Dependencies**: OpenSSL ERR subsystem (`ERR_PACK`, `ERR_load_strings_const`, `ERR_reason_error_string`).
- **Integration role**: Human-readable diagnostics for COMP failures surfaced via ERR stack.
- **Risks**: Generated file; manual edits will be overwritten. Error-code/string drift must be handled via generator inputs, not direct edits.
- **Study notes**: Useful anchor for auditing which COMP error reasons are expected to propagate.

### FILE: `sources/security/openssl/crypto/comp/comp_lib.c`
- **Purpose**: Core COMP context lifecycle and dispatch wrappers.
- **Important symbols/config**:
  - Context APIs: `COMP_CTX_new`, `COMP_CTX_free`, `COMP_CTX_get_method`, `COMP_CTX_get_type`.
  - Method metadata accessors: `COMP_get_type`, `COMP_get_name`.
  - Dispatch: `COMP_compress_block`, `COMP_expand_block`.
  - Accounting fields incremented on success (`compress_in/out`, `expand_in/out`).
- **Dependencies**: Internal method/context layouts from `comp_local.h`; OpenSSL alloc APIs.
- **Integration role**: Backend-agnostic front door used by callers; routes operations to selected `COMP_METHOD`.
- **Risks**:
  - Public wrapper signatures use `int` lengths while method callbacks use `size_t`/`ossl_ssize_t`; large-size behavior depends on cast boundaries.
  - Minimal validation beyond null method/function pointers; backend must enforce most safety checks.
- **Study notes**: Review callers for reliance on stats counters and return-code conventions.

### FILE: `sources/security/openssl/crypto/comp/comp_local.h`
- **Purpose**: Internal definitions for COMP method vtable and context struct.
- **Important symbols/config**:
  - `struct comp_method_st`: type/name + `init/finish/compress/expand` callbacks.
  - `struct comp_ctx_st`: method pointer, byte counters, backend-private `data`.
  - Callback signatures standardized on `size_t`/`ossl_ssize_t`.
- **Dependencies**: Public `<openssl/comp.h>` for exposed types; internal-only linkage between `comp_lib.c` and backend files.
- **Integration role**: Contract layer that keeps codec-specific implementations pluggable behind one internal ABI.
- **Risks**: Any signature/layout change affects all backend implementations; counters are `unsigned long` (possible wrap on long-lived/high-volume use).
- **Study notes**: This header defines the exact extension surface for adding new compression backends.

