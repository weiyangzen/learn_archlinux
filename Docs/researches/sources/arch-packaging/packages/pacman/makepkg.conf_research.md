# Research: sources/arch-packaging/packages/pacman/makepkg.conf

## Purpose
Default system-wide makepkg configuration shipped by pacman package for source retrieval, compile flags, packaging options, integrity checks, and compression/output behavior.

## Important Symbols / Config
- Source agents (`DLAGENTS`) primarily use `curl` with resume/retry semantics; VCS protocols map to package prerequisites via `VCSCLIENTS`.
- Architecture/toolchain baseline: `CARCH=x86_64`, `CHOST=x86_64-pc-linux-gnu`.
- Hardened compile/link defaults in `CFLAGS`, `CXXFLAGS`, `LDFLAGS`; optional LTO via `LTOFLAGS`.
- Build environment defaults: `BUILDENV=(!distcc color !ccache check !sign)`.
- Package options enabled: `strip docs emptydirs zipman purge debug lto` with `libtool/staticlibs` disabled.
- Integrity policy: `INTEGRITY_CHECK=(sha256)`.
- Library autodetection scope: `LIB_DIRS=('lib:usr/lib' 'lib32:usr/lib32')`.
- Output formats: `PKGEXT='.pkg.tar.zst'`, `SRCEXT='.src.tar.gz'`.

## Dependencies
- Requires numerous core tools (`curl`, `rsync`, compressors, binutils strip) present in build environment.
- Interacts with optional tools if user enables distcc/ccache/signing paths.

## Integration Role
Acts as baseline policy file consumed by makepkg for virtually all Arch package builds; this influences reproducibility, hardening posture, and package artifact characteristics.

## Risks
- Aggressive hardening/LTO/debug defaults can break marginal upstream projects.
- Users may assume comments are active values; many settings are examples and commented out.
- Changing `OPTIONS`/flag defaults has ecosystem-wide impact on binary compatibility and reproducibility.

## Study Notes
- File is intentionally heavily documented; serves both policy and user-facing reference.
- Additional language configs (`fortran.conf`, `rust.conf`) complement this base.
