# Research: sources/arch-packaging/packages/openssl/PKGBUILD

## Purpose
Primary Arch packaging script for building, testing, and installing `openssl` version `3.6.2-2`.

## Important Symbols / Config
- Package identity: `pkgname=openssl`, `pkgver=3.6.2`, `pkgrel=2`, `arch=('x86_64')`.
- Dependencies:
  - Runtime: `brotli glibc zlib zstd`.
  - Build: `perl`.
  - Optional: `ca-certificates perl`.
- Source integrity/trust:
  - Downloads release tarball and detached signature from GitHub releases.
  - Validates checksum and OpenSSL release signing keys (`validpgpkeys`).
- `prepare()`:
  - Applies `ca-dir.patch` to switch CA defaults to `/etc/ssl`.
- `build()`:
  - Configures shared libs with KTLS + brotli/zlib/zstd support.
  - Architecture-sensitive platform string (`linux-$CARCH`, special case for `riscv64`).
- `check()`:
  - Temporarily reverts patch before tests due to `/etc/ssl` write-permission issue.
  - Architecture-specific test exclusion for `riscv64`/`aarch64` (`test_afalg`).
  - Reapplies patch and regenerates `apps/CA.pl`.
- `package()`:
  - Installs software, SSL dirs, man docs.
  - Locks private key dir permissions (`chmod 700 /etc/ssl/private`).
  - Installs upstream license into package path.

## Dependencies
Consumes `ca-dir.patch`; drives `.SRCINFO` generation; integrates with `makepkg`, toolchain, Perl, and upstream OpenSSL build/test system.

## Integration Role
Defines reproducible packaging behavior and distro-specific policy adaptation for OpenSSL runtime defaults.

## Risks
- Patch/revert/repatch sequence in `check()` is stateful and can fail if patch context drifts.
- Arch list currently `x86_64`, but code contains `riscv64/aarch64` logic that may not be exercised in this package target.
- Crypto package changes are high impact; weak test coverage or skipped tests can introduce regressions.

## Study Notes
- Script carefully balances distro defaults (`/etc/ssl`) with upstream test expectations.
- Security posture includes both checksum and GPG signature verification.
