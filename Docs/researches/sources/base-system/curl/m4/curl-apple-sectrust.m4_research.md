# Research: sources/base-system/curl/m4/curl-apple-sectrust.m4

Source group: `group-001356-6ce071800f24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/m4/.gitignore`
- **Purpose:** Ignore libtool/autotools-generated `m4` helper files.
- **Important symbols/config:** `libtool.m4`, `ltoptions.m4`, `ltsugar.m4`, `ltversion.m4`, `lt~obsolete.m4`.
- **Dependencies:** Autotools/libtool regeneration workflow.
- **Integration role:** Keeps repo clean when running `autoreconf`/`aclocal`.
- **Risks:** If generated macro versions drift from expected toolchain, build behavior can vary across developers/CI.
- **Study notes:** Confirms this `m4/` directory is source + generated mix.

## `sources/base-system/curl/m4/curl-amissl.m4`
- **Purpose:** Optional enablement of AmiSSL v5 (Amiga native SSL/TLS).
- **Important symbols/config:** `CURL_WITH_AMISSL`, `OPT_AMISSL`, `AMISSL_ENABLED`, `OPENSSL_ENABLED`, `USE_AMISSL`, `USE_OPENSSL`, `check_for_ca_bundle`, `with_ca_fallback`.
- **Dependencies:** Amiga headers (`libraries/amisslmaster.h`, `proto/bsdsocket.h`), OpenSSL 3 API level check, libs `-lamisslstubs -lamisslauto`.
- **Integration role:** Registers AmiSSL as an SSL backend and appends to `ssl_backends`.
- **Risks:** Hard compile-time gate on specific macros/version; fragile for partial Amiga SDK installs.
- **Study notes:** AmiSSL path also toggles OpenSSL feature macros for shared code paths.

## `sources/base-system/curl/m4/curl-apple-sectrust.m4`
- **Purpose:** Enable Apple native cert validation (SecTrust) with OpenSSL/GnuTLS backends.
- **Important symbols/config:** `CURL_WITH_APPLE_SECTRUST`, `OPT_APPLE_SECTRUST`, `USE_APPLE_SECTRUST`, `APPLE_SECTRUST_ENABLED`, framework linker flags.
- **Dependencies:** Apple target detection via `TargetConditionals.h`; requires `OPENSSL_ENABLED` or `GNUTLS_ENABLED`.
- **Integration role:** Adds Security/CoreFoundation/CoreServices frameworks and build define for mixed TLS validation.
- **Risks:** Explicit `AC_MSG_ERROR` on non-Apple targets or unsupported TLS backend combos.
- **Study notes:** This is a feature overlay, not a standalone TLS provider.

## `sources/base-system/curl/m4/curl-compilers.m4`
- **Purpose:** Compiler identification + versioning + policy-driven flags (debug/optimize/warnings/symbol visibility).
- **Important symbols/config:** `CURL_CHECK_COMPILER*`, `compiler_id`, `compiler_num`, `flags_*`, `CURL_SET_COMPILER_*_OPTS`, `CURL_CHECK_COMPILER_SYMBOL_HIDING`.
- **Dependencies:** Preprocessor macro probes, compiler CLI behavior (`$CC -v`, `--help`), host triplet checks, helper macros (`CURL_CHECK_DEF`, `CURL_VAR_*`).
- **Integration role:** Central policy engine that normalizes warning/optimization behavior across GCC/Clang/Intel/etc.
- **Risks:** Very large version-threshold matrix can drift as new compilers release; Apple clang version remapping is heuristic.
- **Study notes:** Includes robust fallback (warn and keep user CFLAGS) when compiler is unknown.

## `sources/base-system/curl/m4/curl-confopts.m4`
- **Purpose:** Parse configure feature toggles and set `want_*` control variables; includes some higher-level configure actions (c-ares and symbol hiding wiring).
- **Important symbols/config:** `CURL_CHECK_OPTION_*`, `want_debug`, `want_optimize`, `want_warnings`, `want_ares`, `want_threaded_resolver`, `want_symbol_hiding`, `CURL_CONFIGURE_SYMBOL_HIDING`, `CURL_CHECK_LIB_ARES`.
- **Dependencies:** Autoconf option macros, pkg-config (`libcares`), previously computed vars (`host_os`, `want_ares`).
- **Integration role:** User intent layer feeding later detection macros and final build feature map.
- **Risks:** In provided snippet, extra trailing `])` appear after `CURL_CHECK_OPTION_ECH` and `CURL_CHECK_OPTION_SSLS_EXPORT`; if real, this is an m4 syntax break.
- **Study notes:** Option defaults are opinionated (e.g., resolver defaults differ by OS/ares setting).

## `sources/base-system/curl/m4/curl-functions.m4`
- **Purpose:** Platform capability detection library (headers, libc funcs, socket APIs, variants, runtime behavior).
- **Important symbols/config:** `CURL_INCLUDES_*` macros, many `CURL_CHECK_FUNC_*`, `CURL_RUN_IFELSE`, `CURL_COVERAGE`, `CURL_ATOMIC`, `CURL_SIZEOF`.
- **Dependencies:** Compile/link/run checks, host OS cases, runtime loader path (`CURL_LIBRARY_PATH`), headers across POSIX/Windows/Amiga.
- **Integration role:** Produces `HAVE_*` and related defines consumed by curl portability layers.
- **Risks:** Cross-compile paths skip runtime tests, so behavior may rely on assumptions; huge matrix increases maintenance burden.
- **Study notes:** Repeated detection pattern is deliberate: link -> prototype -> compile -> runtime -> policy allow.

## `sources/base-system/curl/m4/curl-gnutls.m4`
- **Purpose:** Detect and enable GnuTLS backend (+ nettle and SRP capability checks).
- **Important symbols/config:** `CURL_WITH_GNUTLS`, `GNUTLS_ENABLED`, `USE_GNUTLS`, `QUIC_ENABLED`, `HAVE_GNUTLS_SRP`.
- **Dependencies:** pkg-config or `libgnutls-config`; lib checks (`gnutls_x509_crt_get_dn2`, `nettle_md5_init`), optional nettle pkg-config.
- **Integration role:** Adds backend to `ssl_backends`, updates linker/include flags and `.pc` private requirements.
- **Risks:** Hard failure when GnuTLS is found but nettle cannot be resolved; transitive linking assumptions may vary by distro packaging.
- **Study notes:** SRP probe comment notes modern GnuTLS API no longer proves runtime SRP support.

## `sources/base-system/curl/m4/curl-mbedtls.m4`
- **Purpose:** Detect and enable mbedTLS backend.
- **Important symbols/config:** `CURL_WITH_MBEDTLS`, `MBEDTLS_ENABLED`, `USE_MBEDTLS`, `HAVE_MBEDTLS_DES_CRYPT_ECB`.
- **Dependencies:** Library probes (`mbedtls_havege_init` / `mbedtls_ssl_init`), linked companions `-lmbedx509 -lmbedcrypto`.
- **Integration role:** Sets TLS backend flags, CA-bundle checks, linker path export.
- **Risks:** No pkg-config path currently used (explicit `if false` for pc requires); metadata may be incomplete for downstream static linking.
- **Study notes:** DES probe retained for legacy NTLM-related behavior.

## `sources/base-system/curl/m4/curl-openssl.m4`
- **Purpose:** Detect OpenSSL (or fork) backend and enforce minimum capabilities.
- **Important symbols/config:** `CURL_WITH_OPENSSL`, `OPENSSL_ENABLED`, `USE_OPENSSL`, `HAVE_OPENSSL_SRP`, `HAVE_DES_ECB_ENCRYPT`, `OPENSSL_IS_BORINGSSL/AWSLC`, `OPENSSL_QUIC_API2`.
- **Dependencies:** pkg-config/manual prefix paths, `-lcrypto/-lssl` checks, fallback link attempts with `-ldl`/`-lpthread`, header probes.
- **Integration role:** Primary TLS backend path with fork identification and QUIC API feature detection.
- **Risks:** Complex fallback logic can produce subtle environment-sensitive results; strict OpenSSL >= 3.0 requirement when true OpenSSL detected.
- **Study notes:** Distinguishes OpenSSL forks for behavior and `.pc` dependency handling.

## `sources/base-system/curl/m4/curl-override.m4`
- **Purpose:** Override core autoconf C-language macros for consistent generated test code and smaller configure script.
- **Important symbols/config:** `CURL_OVERRIDE_AUTOCONF`, custom `AC_LANG_PROGRAM(C)`, `AC_LANG_CALL(C)`, `AC_LANG_FUNC_LINK_TRY(C)`.
- **Dependencies:** Autoconf macro expansion order (`AC_BEFORE`).
- **Integration role:** Affects virtually all compile/link test snippets in configure.
- **Risks:** Overriding upstream autoconf internals can diverge from newer autoconf semantics.
- **Study notes:** Key change is `int main(void)` to avoid prototype warnings.

## `sources/base-system/curl/m4/curl-reentrant.m4`
- **Purpose:** Determine whether `_REENTRANT` / `_THREAD_SAFE` must be defined and force it for subsequent tests/config.
- **Important symbols/config:** `CURL_CONFIGURE_REENTRANT`, `CURL_CONFIGURE_THREAD_SAFE`, `NEED_REENTRANT`, `NEED_THREAD_SAFE`.
- **Dependencies:** Host OS heuristics (Solaris/AIX), compile/link/prototype visibility checks for `_r` APIs.
- **Integration role:** Ensures thread-related prototypes/macros are consistently visible during configuration and build.
- **Risks:** Legacy OS-version heuristics may age; early-stage checks intentionally avoid `HAVE_*` headers and can be brittle.
- **Study notes:** Writes directly to `confdefs.h` so effect is immediate in later configure probes.

## `sources/base-system/curl/m4/curl-rustls.m4`
- **Purpose:** Detect and enable Rustls backend via pkg-config or explicit prefix.
- **Important symbols/config:** `CURL_WITH_RUSTLS`, `RUSTLS_ENABLED`, `USE_RUSTLS`, `RUSTLS_LDFLAGS`, `rustls_supported_hpke` probe.
- **Dependencies:** `rustls.pc` discovery in `lib/pkgconfig`/`lib64/pkgconfig`, platform extra libs (`Security/Foundation` on Apple, `pthread/dl/m` elsewhere).
- **Integration role:** Adds Rustls backend, linker/includes, and optional `.pc` private requires.
- **Risks:** Trailing bare `RUSTLS_ENABLED` token at file end looks suspicious; if literal, may cause m4/autoconf issues.
- **Study notes:** Performs both initial enablement and later compatibility check (`rustls_supported_hpke`) before final success.

## `sources/base-system/curl/m4/curl-schannel.m4`
- **Purpose:** Enable Windows Schannel backend.
- **Important symbols/config:** `CURL_WITH_SCHANNEL`, `SCHANNEL_ENABLED`, `USE_SCHANNEL`, implied `USE_WINDOWS_SSPI`.
- **Dependencies:** `curl_cv_native_windows`, UWP exclusion (`curl_cv_winuwp`).
- **Integration role:** Windows-native TLS backend path and SSPI activation.
- **Risks:** Hard error on UWP targets.
- **Study notes:** Backend is purely target-gated; no external library probing.

## `sources/base-system/curl/m4/curl-sysconfig.m4`
- **Purpose:** Conditionally link macOS SystemConfiguration-related frameworks.
- **Important symbols/config:** `CURL_DARWIN_SYSTEMCONFIGURATION`, `SYSCONFIG_LDFLAGS`.
- **Dependencies:** `TargetConditionals.h` compile test for macOS (excludes iOS).
- **Integration role:** Supplies platform network/system integration linker flags.
- **Risks:** Apple platform taxonomy changes could require updated target checks.
- **Study notes:** Independent of TLS backend selection; system-level linkage helper.

## `sources/base-system/curl/m4/curl-wolfssl.m4`
- **Purpose:** Detect and enable wolfSSL backend.
- **Important symbols/config:** `CURL_WITH_WOLFSSL`, `WOLFSSL_ENABLED`, `USE_WOLFSSL`, `HAVE_WC_DES_ECBENCRYPT`, `HAVE_WOLFSSL_BIO_NEW`, `QUIC_ENABLED`.
- **Dependencies:** pkg-config or manual path, wolfSSL headers/libs, platform extras (`-lm` or Apple frameworks).
- **Integration role:** Adds wolfSSL backend and probes for optional API breadth needed by curl features.
- **Risks:** Feature availability depends on how wolfSSL was built (`--enable-opensslextra` note); backend may detect but miss expected APIs.
- **Study notes:** Adds `-DWOLFSSL_OPTIONS_IGNORE_SYS` to force option behavior consistency.

## `sources/base-system/curl/m4/xc-am-iface.m4`
- **Purpose:** Automake compatibility shim to initialize Automake with/without `subdir-objects` based on version capabilities.
- **Important symbols/config:** `_XC_AUTOMAKE_BODY`, `XC_AUTOMAKE`, check for private `_AM_PROG_CC_C_O`.
- **Dependencies:** Autoconf/Automake macro availability and invocation order.
- **Integration role:** Stabilizes `AM_INIT_AUTOMAKE` behavior across older/newer automake versions.
- **Risks:** Relies on Automake private macro existence as version signal (can break if internals change).
- **Study notes:** Undefines/redefines to avoid duplicate init paths and force one consistent expansion path.

