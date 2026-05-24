# Research: sources/security/openssl/crypto/dso/dso_openssl.c

Source group: `group-026855-60f5c0ffdb0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/dso/build.info`
- **Purpose:** Registers DSO subsystem sources into `libcrypto`.
- **Important symbols/configuration:** `LIBS=../../libcrypto`; `SOURCE[../../libcrypto]` includes platform backends (`dso_dl.c`, `dso_dlfcn.c`, `dso_win32.c`, `dso_vms.c`) plus core/error/null-method files.
- **Dependencies:** OpenSSL unified build metadata format; compile-time platform macros decide which backend object is active.
- **Integration role:** Ensures one `DSO_METHOD_openssl()` implementation is selected per platform build.
- **Risks:** Multiple backend files define `DSO_METHOD_openssl`; build guards must stay mutually exclusive or link conflicts occur.
- **Study notes:** Start here to see full DSO module surface and platform coverage.

## `sources/security/openssl/crypto/dso/dso_dl.c`
- **Purpose:** HP-UX `dl.h`/`shl_*` backend implementation of `DSO_METHOD`.
- **Important symbols/configuration:** `DSO_METHOD dso_meth_dl`; `dl_load`, `dl_unload`, `dl_bind_func`, `dl_name_converter`, `dl_merger`, `dl_pathbyaddr`, `dl_globallookup`; guarded by `#ifdef DSO_DL`.
- **Dependencies:** `dso_local.h`, HP-UX `<dl.h>`, `shl_load/shl_unload/shl_findsym/shl_get_r`, OpenSSL error/memory/stack helpers.
- **Integration role:** Supplies platform-native load/unload/symbol/path/global lookup hooks used by `dso_lib.c` via `DSO_METHOD_openssl()`.
- **Risks:**  
  - Uses generic `sk_push/sk_pop` with pointer casts (`shl_t` assumptions).  
  - `dl_merger` is string-concat based and assumes `filespec2` is a directory.  
  - Duplicated logic with `dso_dlfcn.c` can drift.
- **Study notes:** Compare with `dso_dlfcn.c` to isolate backend differences vs common DSO flow.

## `sources/security/openssl/crypto/dso/dso_dlfcn.c`
- **Purpose:** POSIX `dlopen/dlsym/dlclose` backend.
- **Important symbols/configuration:** `dso_meth_dlfcn`; `DLOPEN_FLAG` selection for BSD portability; optional `RTLD_GLOBAL` and AIX `RTLD_MEMBER`; custom `dladdr` shims for IRIX/AIX; guarded by `DSO_DLFCN`.
- **Dependencies:** `dso_local.h`, `internal/e_os.h`, `<dlfcn.h>` when available, platform-specific loader headers on AIX/IRIX.
- **Integration role:** Default Unix-like runtime linker path; implements path discovery (`dlfcn_pathbyaddr`) and global symbol lookup (`dlfcn_globallookup`).
- **Risks:**  
  - Many platform branches increase maintenance/test matrix complexity.  
  - `dlerror()`-driven diagnostics can be environment-dependent.  
  - AIX custom `dladdr` alloc/free behavior must remain paired correctly.
- **Study notes:** Key file for understanding OpenSSL’s portable loader policy and historical platform compatibility hacks.

## `sources/security/openssl/crypto/dso/dso_err.c`
- **Purpose:** Registers DSO reason-code strings for OpenSSL error stack.
- **Important symbols/configuration:** `DSO_str_reasons[]`; `ossl_err_load_DSO_strings()`.
- **Dependencies:** `<openssl/err.h>`, `internal/dsoerr.h`; compiled out under `OPENSSL_NO_ERR`.
- **Integration role:** Makes `ERR_raise(..., DSO_R_*)` human-readable across all DSO backends.
- **Risks:** Auto-generated file; manual edits will be overwritten.
- **Study notes:** Use reason IDs here to map runtime DSO failures to source paths quickly.

## `sources/security/openssl/crypto/dso/dso_lib.c`
- **Purpose:** Backend-agnostic DSO lifecycle and API glue.
- **Important symbols/configuration:** `DSO_new`, `DSO_free`, `DSO_load`, `DSO_bind_func`, `DSO_ctrl`, `DSO_set_filename`, `DSO_convert_filename`, `DSO_merge`, `DSO_pathbyaddr`, `DSO_dsobyaddr`, `DSO_global_lookup`; refcount via `CRYPTO_*_REF`.
- **Dependencies:** `dso_local.h`, `internal/refcount.h`, OpenSSL stack/memory/error subsystems, backend-provided `DSO_METHOD_openssl()`.
- **Integration role:** Central orchestrator; dispatches to selected platform method while enforcing common state/flags/error behavior.
- **Risks:**  
  - `DSO_new_method(DSO_METHOD *meth)` currently ignores `meth` parameter and always uses `DSO_METHOD_openssl()`.  
  - Correctness depends on backend honoring `loaded_filename` contract documented in header.  
  - Refcount/unload ordering mistakes would be high impact.
- **Study notes:** This is the best entry point for call-flow comprehension before reading platform files.

## `sources/security/openssl/crypto/dso/dso_local.h`
- **Purpose:** Internal DSO structs and method vtable contract.
- **Important symbols/configuration:** `struct dso_st` state (`meth_data`, `flags`, `filename`, `loaded_filename`, callbacks); `struct dso_meth_st` function pointers for load/unload/bind/ctrl/name/merge/init/finish/path/global lookup.
- **Dependencies:** `internal/cryptlib.h`, `internal/dso.h`, `crypto/dso_conf.h`, `internal/refcount.h`.
- **Integration role:** Shared ABI-like internal contract between `dso_lib.c` and all backend implementations.
- **Risks:** Method contract comment requires unload to clear `loaded_filename`; some backends may not strictly enforce this, creating latent state inconsistencies.
- **Study notes:** Treat as authoritative spec for backend behavior expectations.

## `sources/security/openssl/crypto/dso/dso_openssl.c`
- **Purpose:** Null fallback backend when dynamic loading is unavailable.
- **Important symbols/configuration:** `dso_meth_null`; `DSO_METHOD_openssl()` returns null-method under `DSO_NONE`.
- **Dependencies:** `dso_local.h`; compile-time macro `DSO_NONE`.
- **Integration role:** Keeps DSO API linkable even without loader support.
- **Risks:** Operations beyond basic method retrieval become unsupported at runtime.
- **Study notes:** Useful for understanding “no-DSO” build behavior and unsupported-path errors.

## `sources/security/openssl/crypto/dso/dso_vms.c`
- **Purpose:** OpenVMS-specific backend using `LIB$FIND_IMAGE_SYMBOL` and RMS parsing.
- **Important symbols/configuration:** `dso_meth_vms`; internal handle `DSO_VMS_INTERNAL` (filename/image descriptors); `vms_load`, `vms_bind_sym`, `vms_merger`, `vms_name_converter`; 32-bit pointer handling macros for mixed pointer-size environments.
- **Dependencies:** VMS headers (`rms.h`, `lib$routines.h`, `starlet.h`, etc.), `vms_rms.h`, OpenSSL memory/error/stack utilities.
- **Integration role:** Emulates DSO semantics on VMS where real unload semantics differ.
- **Risks:**  
  - `dso_meth_vms` sets unload callback to `NULL` despite having `vms_unload`, so cleanup path relies on broader logic and may leak `meth_data` contents.  
  - Heavy platform-specific pointer-size and descriptor handling is error-prone.  
  - VMS cannot truly unload image; lifetime semantics differ from Unix/Windows.
- **Study notes:** Focus on descriptor construction and RMS merge logic; this backend is semantically special.

## `sources/security/openssl/crypto/dso/dso_win32.c`
- **Purpose:** Windows loader backend (`LoadLibrary`/`GetProcAddress`/`FreeLibrary`) plus path and global symbol utilities.
- **Important symbols/configuration:** `dso_meth_win32`; `win32_load/unload/bind_func`; path parser/combiner (`win32_splitter`, `win32_joiner`, `win32_merger`); converter (`*.dll` appending); `win32_pathbyaddr`; toolhelp-based `win32_globallookup`; guarded by `DSO_WIN32`.
- **Dependencies:** `internal/e_os.h`, `dso_local.h`, Win32 APIs (`GetModuleHandleExW`, `GetModuleFileNameW`, Toolhelp32, WideChar conversion); legacy `_WIN32_WCE` shims.
- **Integration role:** Windows equivalent of Unix dlfcn backend with extra path normalization and UTF-8 conversion behavior.
- **Risks:**  
  - `win32_pathbyaddr` uses `CloseHandle(hModule)` after `GetModuleHandleExW(...UNCHANGED_REFCOUNT...)`; module handles are not standard closeable object handles, so this is a potential API misuse risk.  
  - Global lookup scans loaded modules and depends on optional Toolhelp exports; behavior varies across Windows variants.  
  - Complex path split/join logic can mishandle edge-case paths.
- **Study notes:** Review handle-lifetime semantics and UTF-16/UTF-8 conversions when auditing Windows loader issues.

