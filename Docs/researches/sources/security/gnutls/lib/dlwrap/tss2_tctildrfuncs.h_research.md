# Research: sources/security/gnutls/lib/dlwrap/tss2_tctildrfuncs.h

Source group: `group-026653-9ac2cdd74deb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/dlwrap/README`
- **Purpose:** Documents that `lib/dlwrap` sources were initially generated via `dlwrap` (`devel/generate-dlwrap.sh`) but are now first-class tracked sources.
- **Important config/process:** Build does **not** require `dlwrap`; manual edits are allowed.
- **Integration role:** Clarifies maintenance model for all wrapper files in this directory.
- **Risks/study notes:** Regeneration can overwrite local fixes unless generation workflow and hand edits are reconciled.

### `sources/security/gnutls/lib/dlwrap/brotlidec.c`
- **Purpose:** Runtime loader/wrapper for Brotli decoder symbols when dlopen mode is enabled.
- **Important symbols/config:** `GNUTLS_BROTLIDEC_ENABLE_DLOPEN`, optional `BROTLIDEC_LIBRARY_SONAME_UNUSED`, optional `GNUTLS_BROTLIDEC_ENABLE_PTHREAD`; APIs: `gnutls_brotlidec_ensure_library`, `_unload_library`, `_is_usable`, and `gnutls_brotlidec_func_*` wrappers.
- **Dependencies:** `<dlfcn.h>`, `<errno.h>`, optional `<pthread.h>`, plus `brotlidecfuncs.h`.
- **Integration role:** Lets callers invoke `GNUTLS_BROTLIDEC_FUNC(...)` independent of static-vs-dynamic linking.
- **Risks/study notes:** Wrapper path uses `assert` on symbol pointers (abort in debug if unresolved); ensure/unload/is_usable are documented non-thread-safe; on symbol-resolution failure it closes handle and returns `-EINVAL`.

### `sources/security/gnutls/lib/dlwrap/brotlidec.h`
- **Purpose:** Public wrapper interface/macros for Brotli decode calls.
- **Important symbols/config:** `GNUTLS_BROTLIDEC_FUNC(name)` maps to wrapped function in dlopen mode, direct symbol otherwise.
- **Dependencies:** `<brotli/decode.h>`, generated `brotlidecfuncs.h`.
- **Integration role:** Single include point for Brotli decode callsites in GnuTLS.
- **Risks/study notes:** Callers must honor thread-safety note around explicit load/unload lifecycle.

### `sources/security/gnutls/lib/dlwrap/brotlidecfuncs.h`
- **Purpose:** Generated symbol list used to declare/load/wrap Brotli decoder APIs.
- **Important symbols:** `BrotliDecoderDecompress`.
- **Dependencies:** Derived from upstream `decode.h` API surface.
- **Integration role:** Macro-driven single source of truth for wrapper generation.
- **Risks/study notes:** API drift in upstream Brotli requires regeneration/update here.

### `sources/security/gnutls/lib/dlwrap/brotlienc.c`
- **Purpose:** Runtime loader/wrapper for Brotli encoder symbols.
- **Important symbols/config:** `GNUTLS_BROTLIENC_ENABLE_DLOPEN`, `BROTLIENC_LIBRARY_SONAME_UNUSED`, optional pthread once-init; lifecycle APIs mirror decoder file.
- **Dependencies:** `dlopen/dlsym/dlclose`, `brotliencfuncs.h`.
- **Integration role:** Optional runtime dependency on Brotli encoder instead of hard link.
- **Risks/study notes:** Same non-thread-safe lifecycle caveat and `assert`-based wrapper checks as other dlwrap modules.

### `sources/security/gnutls/lib/dlwrap/brotlienc.h`
- **Purpose:** Header abstraction for Brotli encoder calls.
- **Important symbols/config:** `GNUTLS_BROTLIENC_FUNC(name)` dispatch macro.
- **Dependencies:** `<brotli/encode.h>`, `brotliencfuncs.h`.
- **Integration role:** Keeps encoder callsites agnostic to link strategy.
- **Risks/study notes:** Correctness depends on calling ensure routine before wrapped use when no auto-soname path is configured.

### `sources/security/gnutls/lib/dlwrap/brotliencfuncs.h`
- **Purpose:** Generated Brotli encoder symbol manifest.
- **Important symbols:** `BrotliEncoderMaxCompressedSize`, `BrotliEncoderCompress`.
- **Dependencies:** Upstream `encode.h`.
- **Integration role:** Feeds macro expansions in `.c/.h`.
- **Risks/study notes:** Missing newly needed encoder APIs would require list regeneration.

### `sources/security/gnutls/lib/dlwrap/tss2_esys.c`
- **Purpose:** Runtime loader/wrapper for TPM2 ESAPI (`tss2-esys`) functions.
- **Important symbols/config:** `GNUTLS_TSS2_ESYS_ENABLE_DLOPEN`, `TSS2_ESYS_LIBRARY_SONAME_UNUSED`, optional pthread once-init; provides `gnutls_tss2_esys_*` lifecycle and wrapper functions.
- **Dependencies:** `dlfcn`, `tss2_esysfuncs.h`, TPM2 ESYS ABI.
- **Integration role:** Enables TPM-backed operations without mandatory hard dependency at link time.
- **Risks/study notes:** Large symbol set increases ABI-compat risk; any missing symbol causes load failure and returns `-EINVAL`.

### `sources/security/gnutls/lib/dlwrap/tss2_esys.h`
- **Purpose:** Macro/front interface for ESYS wrapper usage.
- **Important symbols/config:** `GNUTLS_TSS2_ESYS_FUNC(name)` indirection macro; lifecycle prototypes.
- **Dependencies:** `<tss2/tss2_esys.h>`, `tss2_esysfuncs.h`.
- **Integration role:** Standardizes TPM ESYS calls across build modes.
- **Risks/study notes:** Explicitly marks load/unload/is_usable as non-thread-safe.

### `sources/security/gnutls/lib/dlwrap/tss2_esysfuncs.h`
- **Purpose:** Generated ESYS symbol list for dynamic resolution.
- **Important symbols:** Core context/init/finalize, object load/read/sign/decrypt/create/flush/getcap, `Esys_Free`, optional `Esys_SetCryptoCallbacks` under `HAVE_ESYS_SETCRYPTOCALLBACKS`.
- **Dependencies:** Upstream `tss2_esys.h`.
- **Integration role:** Encodes exact ESYS API contract expected by GnuTLS TPM paths.
- **Risks/study notes:** Conditional symbol presence (`HAVE_ESYS_SETCRYPTOCALLBACKS`) must match compile environment and runtime library capabilities.

### `sources/security/gnutls/lib/dlwrap/tss2_mu.c`
- **Purpose:** Runtime loader/wrapper for TPM2 marshaling/unmarshaling utilities (`tss2-mu`).
- **Important symbols/config:** `GNUTLS_TSS2_MU_ENABLE_DLOPEN`, `TSS2_MU_LIBRARY_SONAME_UNUSED`, optional pthread.
- **Dependencies:** `dlfcn`, `tss2_mufuncs.h`.
- **Integration role:** Supports parsing TPM blobs via optional runtime library loading.
- **Risks/study notes:** Same lifecycle race/assert behavior as sibling wrappers.

### `sources/security/gnutls/lib/dlwrap/tss2_mu.h`
- **Purpose:** Wrapper header for `tss2-mu` function indirection.
- **Important symbols/config:** `GNUTLS_TSS2_MU_FUNC(name)`.
- **Dependencies:** `<tss2/tss2_mu.h>`, `tss2_mufuncs.h`.
- **Integration role:** Decouples callsites from direct symbol binding.
- **Risks/study notes:** Manual ensure/unload coordination required in multithreaded contexts.

### `sources/security/gnutls/lib/dlwrap/tss2_mufuncs.h`
- **Purpose:** Generated symbol manifest for MU operations.
- **Important symbols:** `Tss2_MU_TPM2B_PRIVATE_Unmarshal`, `Tss2_MU_TPM2B_PUBLIC_Unmarshal`.
- **Dependencies:** Upstream `tss2_mu.h`.
- **Integration role:** Defines minimal MU API needed by GnuTLS.
- **Risks/study notes:** Narrow function list suggests intentionally limited TPM parsing scope.

### `sources/security/gnutls/lib/dlwrap/tss2_tctildr.c`
- **Purpose:** Runtime loader/wrapper for TPM2 TCTI loader library.
- **Important symbols/config:** `GNUTLS_TSS2_TCTILDR_ENABLE_DLOPEN`, `TSS2_TCTILDR_LIBRARY_SONAME_UNUSED`, optional pthread once-init.
- **Dependencies:** `dlfcn`, `tss2_tctildrfuncs.h`.
- **Integration role:** Provides runtime creation/finalization of TCTI transport contexts.
- **Risks/study notes:** Failure to resolve either loader symbol disables TPM transport setup (`-EINVAL`).

### `sources/security/gnutls/lib/dlwrap/tss2_tctildr.h`
- **Purpose:** Header-level abstraction for TCTI loader APIs.
- **Important symbols/config:** `GNUTLS_TSS2_TCTILDR_FUNC(name)` and lifecycle prototypes.
- **Dependencies:** `<tss2/tss2_tctildr.h>`, `tss2_tctildrfuncs.h`.
- **Integration role:** Allows uniform TCTI calls regardless of link mode.
- **Risks/study notes:** Same non-thread-safe lifecycle warning pattern.

### `sources/security/gnutls/lib/dlwrap/tss2_tctildrfuncs.h`
- **Purpose:** Generated TCTI loader symbol list.
- **Important symbols:** `Tss2_TctiLdr_Initialize`, `Tss2_TctiLdr_Finalize`.
- **Dependencies:** Upstream `tss2_tctildr.h`.
- **Integration role:** Minimal interface needed to open/close TPM transport contexts.
- **Risks/study notes:** API list is intentionally tiny; broader TCTI features are out of scope here.

### `sources/security/gnutls/lib/dlwrap/zlib.c`
- **Purpose:** Runtime loader/wrapper for zlib compression/decompression APIs.
- **Important symbols/config:** `GNUTLS_ZLIB_ENABLE_DLOPEN`, `Z_LIBRARY_SONAME_UNUSED`, optional pthread once-init.
- **Dependencies:** `dlfcn`, `zlibfuncs.h`.
- **Integration role:** Makes zlib optional at runtime while preserving stable call pattern.
- **Risks/study notes:** Uses `-EINVAL` for both open and symbol failures (coarse diagnostics); assert behavior on wrapper invocation if unresolved.

### `sources/security/gnutls/lib/dlwrap/zlib.h`
- **Purpose:** zlib wrapper interface and dispatch macro.
- **Important symbols/config:** `GNUTLS_ZLIB_FUNC(name)` macro indirection.
- **Dependencies:** `<zlib.h>`, `zlibfuncs.h`.
- **Integration role:** Common include for compression callsites.
- **Risks/study notes:** Correct runtime behavior depends on initialization path when dlopen mode is active.

### `sources/security/gnutls/lib/dlwrap/zlibfuncs.h`
- **Purpose:** Generated zlib symbol manifest.
- **Important symbols:** `compress`, `compressBound`, `uncompress`.
- **Dependencies:** Upstream zlib API.
- **Integration role:** Defines exact zlib subset used by GnuTLS.
- **Risks/study notes:** Only basic buffer APIs are wrapped; streaming zlib APIs are not represented.

### `sources/security/gnutls/lib/dlwrap/zstd.c`
- **Purpose:** Runtime loader/wrapper for Zstandard APIs.
- **Important symbols/config:** `GNUTLS_ZSTD_ENABLE_DLOPEN`, `ZSTD_LIBRARY_SONAME_UNUSED`, optional pthread once-init; lifecycle functions mirror other wrappers.
- **Dependencies:** `dlfcn`, `zstdfuncs.h`.
- **Integration role:** Optional runtime binding for zstd compression support.
- **Risks/study notes:** Same thread-safety and assert caveats; load failure handling resets handle and symbols.

### `sources/security/gnutls/lib/dlwrap/zstd.h`
- **Purpose:** Header abstraction for zstd symbol dispatch.
- **Important symbols/config:** `GNUTLS_ZSTD_FUNC(name)`.
- **Dependencies:** `<zstd.h>`, `zstdfuncs.h`.
- **Integration role:** Encapsulates zstd access behind uniform macro indirection.
- **Risks/study notes:** Explicit lifecycle APIs are not thread-safe per comments.

### `sources/security/gnutls/lib/dlwrap/zstdfuncs.h`
- **Purpose:** Generated zstd symbol list for wrapper generation.
- **Important symbols:** `ZSTD_compress`, `ZSTD_decompress`, `ZSTD_compressBound`, `ZSTD_isError`.
- **Dependencies:** Upstream zstd header/API.
- **Integration role:** Captures the compact zstd API surface required by GnuTLS.
- **Risks/study notes:** Callers must still inspect `ZSTD_isError` results; wrapper only resolves symbols, not semantic error handling.

