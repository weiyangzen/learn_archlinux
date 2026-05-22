# Research: sources/arch-packaging/packages/bash/PKGBUILD

## Purpose
Authoritative Arch build recipe for GNU bash package build, test, install, and packaging metadata.

## Important symbols/config
- Version model:
  - `_basever=5.3`
  - `_patchlevel=9`
  - `pkgver=${_basever}.${_patchlevel}`
- Package identity/config: `pkgname=bash`, `pkgrel=1`, `arch=(x86_64)`, `provides=('sh')`, `install=bash.install`
- Dependencies: `readline`, `libreadline.so`, `glibc`, `ncurses`; optdep `bash-completion`
- Source assembly:
  - Base tarball + signature
  - Local dot/system bashrc/logout files
  - Dynamic loop appends patches/signatures `001.._patchlevel`
- Security/integrity:
  - `validpgpkeys` for upstream signer
  - explicit `b2sums` list
- Build behavior:
  - Applies all patchlevel patches in `prepare()` via `patch -Np0`
  - `build()` configures with readline+curses and without bash malloc
  - Injects compile-time defaults via `CFLAGS` (`DEFAULT_PATH_VALUE`, `SYS_BASHRC`, etc.)
  - `check()` runs upstream test suite
  - `package()` installs binaries, symlinks `sh` and `rbash`, and system/user default config files

## Dependencies
- External: GNU source and patch mirrors, `patch`, toolchain, make/autotools flow.
- Internal: `bash.install`, `dot.*`, `system.*`, plus synchronization with `.SRCINFO`.

## Integration role
Core packaging orchestrator; every other file in this set either feeds it (sources/config) or mirrors its metadata for tooling.

## Risks
- Manual checksum list must match dynamic patch source list exactly.
- `_patchlevel` updates require coordinated source/b2sum maintenance.
- `CFLAGS` mutation can be sensitive to shell-word-splitting behavior.
- Test suite availability/performance may vary by builder environment.

## Study notes
- Uses decimal-forced arithmetic (`10#`) to avoid octal interpretation hazards.
- Contains comment indicating potential extra downstream patches (Gentoo reference) but none currently applied.
