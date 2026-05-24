# Research: sources/security/gnutls/configure.ac

Source group: `group-026516-6108ca8e4310`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/configure.ac`

### Purpose
Top-level Autoconf script for GnuTLS build generation. It detects platform/compiler/features, gates optional crypto/TLS capabilities, selects dependency linkage strategy (`link` vs `dlopen`), and emits `config.h` defines + Automake conditionals for nearly all subdirs (`lib/`, `libdane/`, `src/`, `tests/`, `fuzz/`, docs).

### Important Symbols / Configuration
- Project/bootstrap: `AC_INIT([GnuTLS],[3.8.13])`, `AC_CONFIG_HEADERS([config.h])`, `LT_INIT([disable-static,win32-dll,shared])`.
- Feature toggles (`--enable/--with`): docs/tools/tests/C++/FIPS/strict-x509/p11-kit/TPM/TPM2/zlib/brotli/zstd/leancrypto/libdane/non-suiteb-curves/dsa/full-test-suite/tls13-interop.
- Platform branches:
  - Windows: `_UNICODE`, `DYN_NCRYPT`, `-ladvapi32 -lcrypt32` (+ optional `-lncrypt`/`-lbcrypt`).
  - macOS: link check with `-Wl,-no_weak_imports` (then removed later), Security/CoreFoundation frameworks.
  - Solaris: acceleration default-off warning.
- CPU/ASM path: `hw_accel` selection (`aarch64`, `x86`, `x86-64`) and conditionals `ASM_AARCH64`, `ASM_X86_*`; optional `ENABLE_PADLOCK`.
- Entropy selection precedence: `getrandom` -> `KERN_ARND` -> `getentropy`; sets `rnd_variant`.
- Trust store defaults: PKCS#11 URI / dir / file autodetection plus CRL/blocklist defines.
- Exported metadata defines: `HW_FEATURES`, `TLS_FEATURES`, `GNUTLS_LIBRARY_SONAME`, `DEFAULT_PRIORITY_STRING`, `PKCS12_ITER_COUNT`.

### Dependencies
- Build tools/macros: autoconf/automake/libtool/gettext/gtk-doc/gnulib (`gl_*`, `ggl_*`, `unistring_*`), pkg-config.
- Crypto/system libs (optional/required by mode): nettle/hogweed/gmp, libunistring, p11-kit, libidn2, seccomp, OpenSSL `libcrypto` (tests), unbound (DANE), tpm2-tss (`tss2-*`), trousers, zlib, brotli, zstd, leancrypto, `libdl`, `librt`, `libpthread`, `libatomic`.
- Test/runtime helpers: Python 3 + `six`, faketime/datefudge, valgrind, cmocka, libev.

### Integration Role
Central policy file that drives downstream `Makefile` generation via `AC_CONFIG_FILES`, sets preprocessor feature flags consumed by library/tests, and builds pkg-config private dependency lists (`GNUTLS_REQUIRES_PRIVATE`, `GNUTLS_LIBS_PRIVATE`). It is the main compatibility and hardening switchboard for the whole tree.

### Risks / Watch Points
- Potential cache-variable mismatch around CPUID check: result stored in `gnutls_cv_func___get_cpuid_count` but conditional reads `ac_cv_have___get_cpuid_count`; could silently skip `HAVE_GET_CPUID_COUNT`.
- `hw_features` appends TPM2 based on `have_tpm2`, but the snippet primarily tracks `with_tpm2`/`tss2lib`; possible reporting inconsistency.
- FIPS mode default key string (`--with-fips140-key` default) is static unless overridden; operationally risky if used beyond controlled builds.
- Many feature probes are compile/link-time only; cross-compiling paths (`AC_RUN_IFELSE` -> `cross-compiling`) can degrade auto-detection and change defaults.
- Optional-feature matrix is large; distro builds can easily diverge in behavior/security posture if flags are not pinned.

### Study Notes
- For full understanding, trace custom macros referenced here: `LIBGNUTLS_HOOKS`, `LIBGNUTLS_EXTRA_HOOKS`, `LIBGNUTLS_CHECK_SONAME` in `m4/` (especially `m4/hooks.m4`).
- Compare this file’s toggles with final configure summary blocks at bottom to map build-time decisions to runtime capability claims.
- When auditing a specific feature, follow three points: option parser (`AC_ARG_*`) -> `AC_DEFINE`/`AM_CONDITIONAL` -> affected subdir in `AC_CONFIG_FILES`.

