# Research: sources/arch-packaging/packages/glibc/PKGBUILD

## Purpose
Primary Arch packaging script for building and splitting `glibc`, `lib32-glibc`, and `glibc-locales` from an upstream git commit with local patches.

## Important symbols/config
- Package identity:
  - `pkgbase=glibc`, `pkgver=2.43+r22+g8362e8ce10b2`, `_commit=8362e8ce...`, `pkgrel=2`.
- Split package functions:
  - `package_glibc`, `package_lib32-glibc`, `package_glibc-locales`.
- Build hardening and platform knobs:
  - `--enable-fortify-source`, `--enable-stack-protector=strong`, `--enable-bind-now`, `--enable-cet`, `--enable-sframe`.
  - `--disable-nscd`, `--disable-profile`, `--disable-werror`, kernel floor `--enable-kernel=4.4`.
- Patch application in `prepare()`:
  - mount/cloexec compatibility fixes for Linux 7.0+.
  - resolver CVE series (`CVE-2026-5435`, `CVE-2026-6238`) plus new tests.
- Test strategy:
  - `_skip_test()` helper removes known false-positive tests under Arch build restrictions.
- Locale handling:
  - pre-generates locales in `build()` (outside fakeroot constraints), ships `C.utf8` in `glibc`, deduplicates locale package with `hardlink`.

## Dependencies
- Build: `gd`, `git`, `python`, and `lib32-gcc-libs` on x86_64.
- Runtime: `linux-api-headers>=4.10`, `tzdata`, `filesystem`; optional `gd`/`perl` tools.
- External tooling: `patch`, `make`, `hardlink`, gcc multilib for `lib32`.

## Integration role
- Core toolchain anchor package in documented bootstrap order (headers -> glibc -> binutils/gcc cycles).
- Installs locale tooling, dynamic linker paths, and SystemTap probe headers consumed by other packages.

## Risks
- Highly sensitive patch/config ordering; changes can break toolchain bootstrap or ABI assumptions.
- Conditional CFLAGS rewrites (FORTIFY, frame-pointer, `-fno-plt`) are fragile and architecture-specific.
- Disabled/skipped tests reduce immediate breakage but increase latent regression risk.

## Study notes
- `pkgver()` derives version from git tags (`git describe ... | sed ...`).
- `lib32-glibc` keeps only `*-32.h` headers and symlinks loader `/usr/lib/ld-linux.so.2`.
