# Research: sources/security/openssl/crypto/err/err_all_legacy.c

Source group: `group-026868-90bfa8bca846`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/err/README.md`
- **Purpose:** Maintainer instructions for extending OpenSSL’s error subsystem (new library IDs and new error codes).
- **Important symbols/configuration:** `ERR_LIB_XXX`, `XXXerr()`, `ERR_str_libraries[]`, `ERR_load_XXX_strings()`, `crypto/err/openssl.ec`, `BEGIN ERROR CODES` marker, `make errors`, `make update`.
- **Dependencies:** Error-code generation scripts and build targets (`make errors`, `make update`) plus `openssl.ec` metadata.
- **Integration role:** Defines the required cross-file edits so generated `xxx_err.c`/header error constants and runtime string loaders stay in sync.
- **Risks:** Text after `BEGIN ERROR CODES` is overwritten; manual edits in `openssl.txt` can block future auto-generation updates; missing one registration step yields unresolved or untranslated errors.
- **Study notes:** This is the authoritative workflow doc for adding error libraries/codes; use it as a checklist before touching `err.c`, `err_all.c`, and `openssl.ec`.

## FILE: `sources/security/openssl/crypto/err/build.info`
- **Purpose:** Build manifest for `crypto/err` objects linked into `../../libcrypto`.
- **Important symbols/configuration:** `LIBS=../../libcrypto`, `SOURCE[../../libcrypto]= err_blocks.c err_mark.c err.c err_all.c err_all_legacy.c err_prn.c err_save.c`.
- **Dependencies:** OpenSSL unified build system parsing `build.info`.
- **Integration role:** Controls which error subsystem translation units are compiled into libcrypto.
- **Risks:** Omitting a source file here silently removes runtime functionality; ordering changes can affect link-time symbol resolution in some toolchains.
- **Study notes:** Good quick map of the error subsystem’s implementation surface.

## FILE: `sources/security/openssl/crypto/err/err.c`
- **Purpose:** Core error framework: thread-local error queue lifecycle, error string registry, lookup/format APIs, and library ID allocation.
- **Important symbols/configuration:** `ERR_str_libraries[]`, `ERR_str_reasons[]`, `CRYPTO_ONCE err_string_init`, `int_error_hash`, `ossl_err_get_state_int()`, `get_error_values()`, `ERR_get_error*`/`ERR_peek_*`, `ERR_lib_error_string()`, `ERR_reason_error_string()`, `ERR_get_next_error_library()`.
- **Dependencies:** Threading (`CRYPTO_THREAD_*`, TLS key), one-time init (`RUN_ONCE`), hash tables (`LHASH_OF(ERR_STRING_DATA)`), memory APIs, system-error helpers, and internals from `err_local.h`/`internal/err.h`.
- **Integration role:** Central bridge between low-level error producers and public error-consumption APIs; also loads base library/reason strings.
- **Risks:** Concurrency and lifecycle correctness are critical (TLS state sentinel `-1`, lock initialization/cleanup); ownership of error data pointers is subtle; stack-clearing behavior (`ERR_FLAG_CLEAR`) affects observability and timing side channels.
- **Study notes:** Focus first on ring-buffer semantics (`top`/`bottom`), then string-table initialization and lookup path, then data ownership in `ERR_set_error_data`/`ERR_add_error_vdata`.

## FILE: `sources/security/openssl/crypto/err/err_all.c`
- **Purpose:** Bulk loader that registers error strings for most libcrypto subcomponents.
- **Important symbols/configuration:** `ossl_err_load_crypto_strings()`, long conditional chain of `ossl_err_load_*_strings()`, feature guards (`OPENSSL_NO_*`).
- **Dependencies:** Per-library generated error loaders and compile-time feature macros.
- **Integration role:** One-stop initialization path to make numeric error codes human-readable across subsystems.
- **Risks:** Missing a loader entry causes opaque diagnostics; conditional compilation can create config-specific coverage gaps.
- **Study notes:** Compare this file with `README.md`’s “Adding new libraries” steps; this function is one required registration point.

## FILE: `sources/security/openssl/crypto/err/err_all_legacy.c`
- **Purpose:** Deprecated 3.0 compatibility layer exposing old `ERR_load_<LIB>_strings()` names.
- **Important symbols/configuration:** `IMPLEMENT_LEGACY_ERR_LOAD(lib)` macro, `#ifndef OPENSSL_NO_DEPRECATED_3_0`, `OPENSSL_NO_ERR` behavior (stub returns 1).
- **Dependencies:** New-style `ossl_err_load_<LIB>_strings()` functions and legacy public header `openssl/cryptoerr_legacy.h`.
- **Integration role:** Preserves ABI/API compatibility while internally delegating to modern loaders.
- **Risks:** Legacy APIs can mask migration debt; no-op behavior under `OPENSSL_NO_ERR` may hide missing diagnostics in tests.
- **Study notes:** Useful for understanding public API continuity guarantees during OpenSSL 3.x transitions.

## FILE: `sources/security/openssl/crypto/err/err_blocks.c`
- **Purpose:** Block-style error construction APIs (`ERR_new`, `ERR_set_debug`, `ERR_set_error`, `ERR_vset_error`).
- **Important symbols/configuration:** `ERR_vset_error()` formatting path, `ERR_MAX_DATA_SIZE`, buffer realloc/shrink logic, flags `ERR_TXT_MALLOCED | ERR_TXT_STRING`.
- **Dependencies:** Thread-local state accessor `ossl_err_get_state_int()` and inline mutators from `err_local.h`.
- **Integration role:** Main write-path for producing structured error entries (code + debug metadata + optional formatted text).
- **Risks:** Memory ownership transfer is delicate when reusing existing error-data buffers; formatted text truncation/realloc failures can degrade diagnostics.
- **Study notes:** Pair with `err_local.h` to track exact mutation of `err_data`, flags, and queue slot selection.

## FILE: `sources/security/openssl/crypto/err/err_local.h`
- **Purpose:** Internal definitions/helpers for error-state storage and queue manipulation.
- **Important symbols/configuration:** `struct err_state_st`, flags `ERR_FLAG_MARK`/`ERR_FLAG_CLEAR`, inline helpers `err_get_slot`, `err_clear_data`, `err_set_error`, `err_set_debug`, `err_set_data`, `err_clear`.
- **Dependencies:** `internal/err.h`, OpenSSL allocation/free APIs, and `ERR_NUM_ERRORS` sizing contract.
- **Integration role:** Shared low-level primitives used by all `crypto/err/*.c` files to mutate consistent queue state.
- **Risks:** Inline memory management and pointer duplication logic must stay consistent with producers/consumers; ring-buffer boundary handling is easy to regress.
- **Study notes:** This header defines the true data model; understanding it simplifies all higher-level API behavior.

## FILE: `sources/security/openssl/crypto/err/err_mark.c`
- **Purpose:** Implements mark/pop semantics for scoped error-stack management.
- **Important symbols/configuration:** `ERR_set_mark`, `ERR_pop`, `ERR_pop_to_mark`, `ERR_count_to_mark`, `ERR_clear_last_mark`, per-slot `err_marks[]`.
- **Dependencies:** TLS error state via `ossl_err_get_state_int()` and clearing helpers from `err_local.h`.
- **Integration role:** Lets callers roll back transient error noise and preserve meaningful stack boundaries.
- **Risks:** Off-by-one behavior around `top`/`bottom` can drop too much or too little context; nested marks rely on integer counters, not booleans.
- **Study notes:** Trace `ERR_pop_to_mark` loop conditions to understand stack unwinding guarantees.

## FILE: `sources/security/openssl/crypto/err/err_prn.c`
- **Purpose:** Error rendering/output utilities and incremental text appending helpers.
- **Important symbols/configuration:** `ERR_print_errors_cb`, `ERR_print_errors`, `ERR_print_errors_fp`, `ERR_add_error_txt`, `ERR_add_error_mem_bio`, `ERR_PRINT_BUF_SIZE`, `MAX_DATA_LEN`.
- **Dependencies:** Public error getters, BIO APIs, buffer/hex helpers (`ossl_buf2hexstr_sep`), and internal formatter `ossl_err_string_int`.
- **Integration role:** Converts queue entries into log-ready lines and supports extending existing error data safely.
- **Risks:** Output truncation/splitting behavior is non-trivial; callback contract (`<=0` abort) can silently stop reporting; assumes careful separator handling.
- **Study notes:** `ERR_add_error_txt` is key for understanding how large contextual messages are chunked across multiple queue entries.

## FILE: `sources/security/openssl/crypto/err/err_save.c`
- **Purpose:** Save/restore mechanics for `ERR_STATE`, including selective save up to mark.
- **Important symbols/configuration:** `OSSL_ERR_STATE_new`, `OSSL_ERR_STATE_save`, `OSSL_ERR_STATE_save_to_mark`, `OSSL_ERR_STATE_restore`.
- **Dependencies:** `err_local.h` primitives, TLS state accessor, `CRYPTO_zalloc`/`CRYPTO_malloc`, `memcpy`/`memset`.
- **Integration role:** Enables temporary extraction/restoration of error context across operations that would otherwise overwrite thread-local queue contents.
- **Risks:** Pointer ownership transfer is subtle (`save` zeroes thread state after `memcpy`); restore duplicates data buffers and can partially restore if allocation fails.
- **Study notes:** Distinguish “move” semantics in save paths from “copy” semantics in restore path.

## FILE: `sources/security/openssl/crypto/err/openssl.ec`
- **Purpose:** mkerr configuration mapping logical libraries to public/internal headers and generated error-table source files; also defines fixed SSL alert reason mappings.
- **Important symbols/configuration:** `L <LIB> <PUBLIC HEADER> <ERROR TABLE FILE> <INTERNAL HEADER>` records and `R SSL_R_* <code>` records.
- **Dependencies:** `util/mkerr.pl` consumes this metadata during code generation.
- **Integration role:** Source-of-truth routing layer for generating per-library error artifacts and some shared reason constants.
- **Risks:** Mis-specified paths or library rows break generation or produce stale/missing symbols; numeric reason collisions are possible if not managed centrally.
- **Study notes:** When adding a new error library, this file is mandatory alongside loader registrations.

## FILE: `sources/security/openssl/crypto/err/openssl.txt`
- **Purpose:** Master reason-code registry (`<SYMBOL>:<NUMBER>:<STRING>`) spanning crypto/ssl/provider subsystems.
- **Important symbols/configuration:** Large set of `*_R_*` reason definitions with stable numeric IDs and user-facing text.
- **Dependencies:** Error-code generation/update tooling (`make update`, mkerr pipeline) and generated headers/C tables downstream.
- **Integration role:** Canonical catalog that drives runtime reason-string resolution and stable numeric ABI for errors.
- **Risks:** Manual edits can drift from actual usage; duplicate or reused numeric IDs would be high-impact; very large file makes review mistakes likely.
- **Study notes:** Treat as generated/managed data, not hand-maintained logic; verify changes by regeneration and diff discipline rather than ad hoc edits.

