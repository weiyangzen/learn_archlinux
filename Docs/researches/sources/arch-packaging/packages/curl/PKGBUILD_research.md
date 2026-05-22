# Research: sources/arch-packaging/packages/curl/PKGBUILD

## Purpose
Primary Arch build recipe for curl, producing three split packages: `curl`, `libcurl-compat`, and `libcurl-gnutls`.

## Important Symbols / Config
- Core metadata: `pkgver=8.20.0`, `pkgrel=7`, `arch=('x86_64')`, `license=('MIT')`.
- Source integrity: signed git tag (`curl-8_20_0`) plus SHA-512 checksum and Daniel Stenberg PGP key pin.
- Patch lanes: `_backports` (three commit hashes) and `_reverts` arrays applied in `prepare()`.
- `prepare()` rewrites `include/curl/curlver.h` to strip `-DEV` and set timestamp from tagged commit date.
- `build()` creates three build dirs with shared configure flags (`--enable-websockets`, `--with-nghttp3`, `--with-ngtcp2`, threaded resolver, CA bundle path).
- TLS variants:
- `curl`: OpenSSL + versioned symbols.
- `libcurl-compat`: OpenSSL + no versioned symbols; SONAME forced to `libcurl-compat.so.4` via `patchelf`.
- `libcurl-gnutls`: GnuTLS + no versioned symbols; SONAME forced to `libcurl-gnutls.so.4`.
- `check()` runs `test-nonflaky` with parallel TAP output and excludes test `433`.
- Packaging functions install/rename libraries, create compatibility symlink matrix for historical `libcurl.so.*` names, and set license links.

## Dependencies
- Build deps: `git`, `patchelf`, plus protocol/TLS/compression libraries.
- Runtime deps differ per split package and explicitly include required `.so` providers.
- Toolchain dependencies implied: autotools (`autoreconf`), GNU make, shell utilities.

## Integration Role
Central integration point between upstream curl git history and Arch binary packaging policy, including ABI-compatibility outputs for consumers needing non-versioned or GnuTLS-linked libcurl.

## Risks
- Backport/revert commit hashes can fail on upstream history divergence.
- Manual SONAME and broad compatibility symlink strategy can mask ABI mismatches if upstream ABI behavior changes.
- Test suite intentionally excludes one test; potential blind spot if glibc/debug-related regressions broaden.

## Study Notes
- The recipe is policy-heavy, not just build instructions; it encodes Arch ecosystem compatibility commitments.
- `.SRCINFO` should be regenerated whenever deps/options/split outputs change.
