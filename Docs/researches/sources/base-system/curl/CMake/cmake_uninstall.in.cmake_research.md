# Research: sources/base-system/curl/CMake/cmake_uninstall.in.cmake

Source group: `group-001311-78c530fec503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/CMake/CurlSymbolHiding.cmake`
- **Purpose:** Controls libcurl symbol visibility so public API stays exported while private symbols are hidden when possible.
- **Important symbols/config:** `CURL_HIDDEN_SYMBOLS`, `CURL_HIDES_PRIVATE_SYMBOLS`, `CURL_EXTERN_SYMBOL`, `CURL_CFLAG_SYMBOLS_HIDE`.
- **Dependencies:** Compiler/platform gates (`CMAKE_C_COMPILER_ID`, compiler version, `WIN32`/`DOS`/`AMIGA`, debug mode).
- **Integration role:** Feeds visibility flags/defines into the main CMake build.
- **Risks/study notes:** Windows debug paths disable hiding; MSVC export-all fallback can leak extra symbols.

### `sources/base-system/curl/CMake/CurlTests.c`
- **Purpose:** Compile-probe source used by CMake `try_compile` checks.
- **Important symbols/config:** Many `HAVE_*`-guarded probe mains (ABI signatures, headers, atomics, socket/ioctl variants, etc.).
- **Dependencies:** Driven by compile definitions from CMake test macros.
- **Integration role:** Produces feature-detection outcomes that become `HAVE_*` config decisions.
- **Risks/study notes:** Probe results are environment-sensitive; missing headers/libs can cause false negatives.

### `sources/base-system/curl/CMake/FindBrotli.cmake`
- **Purpose:** Finds Brotli decoder/common libs and creates `CURL::brotli`.
- **Important symbols/config:** `BROTLI_INCLUDE_DIR`, `BROTLICOMMON_LIBRARY`, `BROTLIDEC_LIBRARY`, `BROTLI_USE_STATIC_LIBS`, `BROTLI_VERSION`.
- **Dependencies:** pkg-config first, then manual `find_path/find_library`.
- **Integration role:** Exposes include/link metadata to libcurl targets.
- **Risks/study notes:** Link order between decoder/common is important; static resolution depends on pkg-config/static naming quality.

### `sources/base-system/curl/CMake/FindCares.cmake`
- **Purpose:** Finds c-ares and defines `CURL::cares`.
- **Important symbols/config:** `CARES_*`, `CARES_FOUND`, `CARES_VERSION`, optional `CARES_STATICLIB`.
- **Dependencies:** pkg-config, optional CMake config package, then manual fallback + header version parse.
- **Integration role:** Enables asynchronous DNS resolver wiring.
- **Risks/study notes:** Different discovery paths can yield different target/link behavior; Windows adds `iphlpapi`.

### `sources/base-system/curl/CMake/FindGSS.cmake`
- **Purpose:** Detects GSS/Kerberos stack and provides `CURL::gss`.
- **Important symbols/config:** `GSS_ROOT_DIR`, `GSS_VERSION`, `INTERFACE_CURL_GSS_FLAVOUR`.
- **Dependencies:** pkg-config, `krb5-config`, manual header/lib lookup, Windows registry hints.
- **Integration role:** Supplies auth-related include/libs and flavor info for SPNEGO/GSS features.
- **Risks/study notes:** Most complex finder; parsing external tool output and flavor inference are fragile points.

### `sources/base-system/curl/CMake/FindGnuTLS.cmake`
- **Purpose:** Finds GnuTLS and creates `CURL::gnutls`.
- **Important symbols/config:** `GNUTLS_INCLUDE_DIR`, `GNUTLS_LIBRARY`, `GNUTLS_VERSION`.
- **Dependencies:** pkg-config or manual lookup + header macro version parse.
- **Integration role:** TLS backend wiring for libcurl.
- **Risks/study notes:** No dedicated CMake-config path; depends on header macro availability.

### `sources/base-system/curl/CMake/FindLDAP.cmake`
- **Purpose:** Finds LDAP/LBER and creates `CURL::ldap`.
- **Important symbols/config:** `LDAP_INCLUDE_DIR`, `LDAP_LIBRARY`, `LDAP_LBER_LIBRARY`, `LDAP_VERSION`.
- **Dependencies:** pkg-config or manual discovery.
- **Integration role:** Enables LDAP protocol support in libcurl builds.
- **Risks/study notes:** Apple-specific framework-path handling is critical to avoid SDK LDAP stub recursion.

### `sources/base-system/curl/CMake/FindLibbacktrace.cmake`
- **Purpose:** Finds libbacktrace and exposes `CURL::libbacktrace`.
- **Important symbols/config:** `LIBBACKTRACE_INCLUDE_DIR`, `LIBBACKTRACE_LIBRARY`, `LIBBACKTRACE_FOUND`.
- **Dependencies:** Manual `find_path/find_library` + standard CMake find helpers.
- **Integration role:** Optional backtrace/debug-related dependency target.
- **Risks/study notes:** Straightforward finder; optional pkg-config-derived props may remain empty.

### `sources/base-system/curl/CMake/FindLibgsasl.cmake`
- **Purpose:** Finds libgsasl and defines `CURL::libgsasl`.
- **Important symbols/config:** `LIBGSASL_*`, `LIBGSASL_VERSION`.
- **Dependencies:** pkg-config or manual fallback with header version parse.
- **Integration role:** SASL authentication capability for applicable protocols.
- **Risks/study notes:** pkg-config branch appears to under-set displayed version variable in status output.

### `sources/base-system/curl/CMake/FindLibidn2.cmake`
- **Purpose:** Finds libidn2 and creates `CURL::libidn2`.
- **Important symbols/config:** `LIBIDN2_*`, `LIBIDN2_VERSION`.
- **Dependencies:** pkg-config then manual lookup + `idn2.h` parse.
- **Integration role:** IDNA processing dependency.
- **Risks/study notes:** Header macro parsing is simple but format-dependent.

### `sources/base-system/curl/CMake/FindLibpsl.cmake`
- **Purpose:** Finds libpsl and defines `CURL::libpsl`.
- **Important symbols/config:** `LIBPSL_*`, `LIBPSL_VERSION`.
- **Dependencies:** pkg-config with include-dir sanity guard, then manual fallback.
- **Integration role:** Public Suffix List support for cookie/domain logic.
- **Risks/study notes:** Intentional guard prevents incomplete pkg-config hits from being treated as usable.

### `sources/base-system/curl/CMake/FindLibssh.cmake`
- **Purpose:** Finds libssh and creates `CURL::libssh`.
- **Important symbols/config:** `LIBSSH_*`, `LIBSSH_USE_STATIC_LIBS`, static define `LIBSSH_STATIC`.
- **Dependencies:** pkg-config or manual fallback + version parse.
- **Integration role:** SSH-based protocol support.
- **Risks/study notes:** Static/dynamic naming and Windows extra link deps can vary by toolchain.

### `sources/base-system/curl/CMake/FindLibssh2.cmake`
- **Purpose:** Finds libssh2 and defines `CURL::libssh2`.
- **Important symbols/config:** `LIBSSH2_*`, `LIBSSH2_USE_STATIC_LIBS`, `LIBSSH2_VERSION`.
- **Dependencies:** pkg-config, CMake config package, then manual fallback.
- **Integration role:** Alternative SSH backend target for libcurl.
- **Risks/study notes:** Shared/static target selection varies across package versions.

### `sources/base-system/curl/CMake/FindLibuv.cmake`
- **Purpose:** Finds libuv and exposes `CURL::libuv`.
- **Important symbols/config:** `LIBUV_*`, `LIBUV_VERSION`.
- **Dependencies:** pkg-config or manual lookup with `uv/version.h` parse.
- **Integration role:** Optional event-loop/async integration path.
- **Risks/study notes:** Version parse relies on split major/minor/patch macros.

### `sources/base-system/curl/CMake/FindMbedTLS.cmake`
- **Purpose:** Finds mbedTLS components and defines `CURL::mbedtls`.
- **Important symbols/config:** `MBEDTLS_LIBRARY`, `MBEDX509_LIBRARY`, `MBEDCRYPTO_LIBRARY`, `MBEDTLS_USE_STATIC_LIBS`, `MBEDTLS_VERSION`.
- **Dependencies:** Deprecated-var aliasing, pkg-config, CMake config, or manual fallback.
- **Integration role:** TLS backend integration.
- **Risks/study notes:** Multi-library ordering and 4.x crypto target naming changes are key compatibility points.

### `sources/base-system/curl/CMake/FindNGHTTP2.cmake`
- **Purpose:** Finds nghttp2 and creates `CURL::nghttp2`.
- **Important symbols/config:** `NGHTTP2_*`, `NGHTTP2_USE_STATIC_LIBS`, optional `NGHTTP2_STATICLIB`.
- **Dependencies:** pkg-config, optional CMake config package, manual fallback.
- **Integration role:** HTTP/2 feature enablement.
- **Risks/study notes:** Shared/static target availability differs by distribution package.

### `sources/base-system/curl/CMake/FindNGHTTP3.cmake`
- **Purpose:** Finds nghttp3 and exposes `CURL::nghttp3`.
- **Important symbols/config:** `NGHTTP3_*`, static define `NGHTTP3_STATICLIB` when needed.
- **Dependencies:** pkg-config, CMake config package, or manual fallback.
- **Integration role:** HTTP/3 dependency layer for QUIC stacks.
- **Risks/study notes:** Dynamic/static library naming coverage is narrower than some other finders.

### `sources/base-system/curl/CMake/FindNGTCP2.cmake`
- **Purpose:** Finds ngtcp2 transport and optional crypto companion backend.
- **Important symbols/config:** `NGTCP2_*`, component-driven `NGTCP2_CRYPTO_BACKEND` (`BoringSSL`, `GnuTLS`, `LibreSSL`, `ossl`, `quictls`, `wolfSSL`).
- **Dependencies:** pkg-config, CMake config package, manual fallback, component validation.
- **Integration role:** Core QUIC transport dependency for HTTP/3 builds.
- **Risks/study notes:** Component/backend mismatches and cache-reset retry logic can impact reproducibility.

### `sources/base-system/curl/CMake/FindNettle.cmake`
- **Purpose:** Finds nettle and defines `CURL::nettle`.
- **Important symbols/config:** `NETTLE_*`, `NETTLE_VERSION`.
- **Dependencies:** pkg-config or manual `find_path/find_library`.
- **Integration role:** Cryptographic backend support paths.
- **Risks/study notes:** Version parse tracks major/minor only in current logic.

### `sources/base-system/curl/CMake/FindQuiche.cmake`
- **Purpose:** Finds quiche and creates `CURL::quiche`.
- **Important symbols/config:** `QUICHE_INCLUDE_DIR`, `QUICHE_LIBRARY`, optional `QUICHE_VERSION`.
- **Dependencies:** pkg-config preferred, manual fallback otherwise.
- **Integration role:** QUIC/HTTP3 backend option.
- **Risks/study notes:** Manual branch does not derive version, reducing diagnostics consistency.

### `sources/base-system/curl/CMake/FindRustls.cmake`
- **Purpose:** Finds Rustls C API and defines `CURL::rustls`.
- **Important symbols/config:** `RUSTLS_*`, optional `RUSTLS_VERSION`, platform-specific extra libs/frameworks.
- **Dependencies:** pkg-config or manual lookup; appends `Security`/`Foundation`/`pthread`/`dl`/`m` as needed.
- **Integration role:** Rustls TLS backend integration.
- **Risks/study notes:** Manual path intentionally omits pkg-config transitive metadata; platform extra links are essential.

### `sources/base-system/curl/CMake/FindWolfSSL.cmake`
- **Purpose:** Finds wolfSSL and creates `CURL::wolfssl`.
- **Important symbols/config:** `WOLFSSL_*`, deprecated-var migration, `WOLFSSL_VERSION`.
- **Dependencies:** pkg-config, CMake config package, or manual parse.
- **Integration role:** wolfSSL TLS backend support.
- **Risks/study notes:** Platform-specific add-on libs/frameworks are required for reliable linking.

### `sources/base-system/curl/CMake/FindZstd.cmake`
- **Purpose:** Finds zstd and defines `CURL::zstd`.
- **Important symbols/config:** `ZSTD_*`, `ZSTD_USE_STATIC_LIBS`, `ZSTD_VERSION`.
- **Dependencies:** Deprecated-var migration, pkg-config, CMake config package, or manual fallback.
- **Integration role:** Compression dependency integration.
- **Risks/study notes:** Handles multiple upstream target naming conventions; version-dependent behavior can still vary.

### `sources/base-system/curl/CMake/Macros.cmake`
- **Purpose:** Shared CMake macro/function toolbox for probes, dependency toggles, and analysis helpers.
- **Important symbols/config:** `curl_internal_test`, `curl_dependency_option`, `curl_required_libpaths`, `curl_prefill_type_size`, recursive option/link collectors, clang-tidy helper.
- **Dependencies:** Interacts with `CurlTests.c`, `try_compile`, and target graph metadata.
- **Integration role:** Central orchestration layer for feature detection and option normalization.
- **Risks/study notes:** Macro scope mutability and generator-expression parsing can produce subtle side effects.

### `sources/base-system/curl/CMake/OtherTests.cmake`
- **Purpose:** Additional compile-time capability checks not covered by standard modules.
- **Important symbols/config:** Probes for `sockaddr_storage`, `timeval`, `getaddrinfo` thread safety, `CLOCK_MONOTONIC_RAW`.
- **Dependencies:** `CheckCSourceCompiles`, `CheckTypeSize`, temporary `CMAKE_TRY_COMPILE_TARGET_TYPE`.
- **Integration role:** Supplements final `HAVE_*` matrix used by libcurl code/config headers.
- **Risks/study notes:** Heuristic + compile-probe mix for thread-safety can diverge on unusual libc/OS combos.

### `sources/base-system/curl/CMake/PickyWarnings.cmake`
- **Purpose:** Defines strict compiler warning policy, optionally escalating to errors.
- **Important symbols/config:** `CURL_WERROR`, `PICKY_COMPILER`, `_picky`, `_picky_nocheck`, per-compiler/per-version flag sets.
- **Dependencies:** Compiler ID/version checks; updates `CMAKE_REQUIRED_FLAGS` so probes see similar warning context.
- **Integration role:** Enforces consistency and code hygiene during normal builds and tests.
- **Risks/study notes:** Large maintenance matrix; compiler warning semantics drift over time.

### `sources/base-system/curl/CMake/Utilities.cmake`
- **Purpose:** Utility/debug helpers for CMake variable/target introspection.
- **Important symbols/config:** `curl_count_true`, `curl_dumpvars`, `curl_dumptargetprops`.
- **Dependencies:** Uses CMake property APIs; behavior varies with CMake version (notably property listing).
- **Integration role:** Troubleshooting aid for build and CI debugging.
- **Risks/study notes:** Output can be very verbose and noisy in CI logs.

### `sources/base-system/curl/CMake/cmake_uninstall.in.cmake`
- **Purpose:** Template for uninstall script that removes installed files from `install_manifest.txt`.
- **Important symbols/config:** `@CMAKE_CURRENT_BINARY_DIR@`, `@CMAKE_COMMAND@`, `@CMAKE_INSTALL_PREFIX@`, `DESTDIR`.
- **Dependencies:** Generated/configured by CMake; depends on install manifest correctness.
- **Integration role:** Manual uninstall mechanism for CMake installs.
- **Risks/study notes:** Stale manifests or prefix mismatches can remove unexpected/insufficient paths.

### `sources/base-system/curl/CMake/curl-config.in.cmake`
- **Purpose:** Installed `find_package(CURL)` config for downstream consumers.
- **Important symbols/config:** Build-time substituted feature/dependency toggles, compatibility vars (`CURL_LIBRARIES`, `CURL_INCLUDE_DIRS`), protocol/feature exports.
- **Dependencies:** Includes exported targets and conditionally invokes many `Find*.cmake` modules.
- **Integration role:** Main downstream integration contract for CMake consumers of libcurl.
- **Risks/study notes:** Static link-order handling via duplicated interface targets is intentional and easy to break if refactored.

### `sources/base-system/curl/CMake/unix-cache.cmake`
- **Purpose:** Pre-fills Unix `HAVE_*` cache values to reduce probes and stabilize known environments.
- **Important symbols/config:** OS-family-specific and libc/version-specific capability matrices.
- **Dependencies:** Applied during configure as preset assumptions for Unix platforms.
- **Integration role:** Speeds and stabilizes configure in CI/common Unix targets.
- **Risks/study notes:** Assumptions can become stale on atypical/new Unix combinations.

### `sources/base-system/curl/CMake/win32-cache.cmake`
- **Purpose:** Pre-fills Windows feature/type cache values.
- **Important symbols/config:** MinGW/MSVC split logic, `HAVE_*` sets, `curl_prefill_type_size` calls, atomics/toolchain gates.
- **Dependencies:** Compiler/runtime/version conditionals across Windows toolchains.
- **Integration role:** Avoids brittle probe behavior and normalizes Windows config results.
- **Risks/study notes:** `off_t`, time types, and 32/64-bit assumptions are sensitive and can affect ABI/large-file behavior.

