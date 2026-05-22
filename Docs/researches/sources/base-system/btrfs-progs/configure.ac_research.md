# Research: sources/base-system/btrfs-progs/configure.ac

## Purpose
Autoconf build configuration for `btrfs-progs`. It defines package metadata, probes compiler/platform capabilities, selects optional features, validates required libraries/functions, and emits build-time configuration headers and makefile fragments.

## Important symbols/config
- Package/version setup:
  - `AC_INIT` with URL fallback define.
  - Parses `VERSION` into `BTRFS_VERSION_{MAJOR,MINOR,PATCHLEVEL}`.
  - Defines shared library version tuples for `libbtrfs` and `libbtrfsutil`.
- Compiler/platform checks:
  - Requires `-std=gnu11`.
  - Checks x86_64 SIMD/compiler flags (`-msse2`, `-msse4.1`, `-mavx2`, `-msha`).
  - `AC_SYS_LARGEFILE`, many header/type/function probes.
- Feature toggles (`--enable/--disable`):
  - `backtrace`, `documentation`, `programs`, `shared`, `static`, `convert`, `zoned`, `zstd`, `lzo`, `libudev`, `python`, `experimental`.
- Filesystem convert support:
  - `--with-convert` token parsing for `ext2,reiserfs`.
  - Requires corresponding pkg-config modules when enabled.
- Crypto provider selection (`--with-crypto`):
  - Supports `builtin`, `libgcrypt`, `libsodium`, `libkcapi`, `botan`, `openssl`.
  - Emits `CRYPTOPROVIDER_*` preprocessor defines and provider name define.
- Zoned device support logic:
  - Autodetects via `linux/blkzoned.h`, `struct blk_zone.capacity`, and `BLKGETZONESZ`.
  - Hard-fails when explicitly requested but prerequisites missing.
- Optional compatibility defines:
  - FIEMAP shared extent fallback define.
  - Ext4 epoch/time encoding fallback defines for older e2fsprogs.
- Output artifacts:
  - `include/config.h` plus configured files (`Makefile.inc`, docs Makefile, lib version headers, pkg-config files, python version file).
  - Final `AC_MSG_RESULT` summary prints effective build configuration.

## Dependencies
- Heavy autoconf/automake/pkg-config macro use (`AX_*`, `PKG_*`, `AM_PATH_PYTHON`).
- External libs/tools potentially required by selected options: `blkid`, `uuid`, `zlib`, `libzstd`, `lzo2`, `libudev`, crypto provider libs, `ext2fs`, `reiserfscore`, `sphinx-build`, Python dev package.

## Integration role
- Canonical build feature gate for entire repository’s C toolchain outputs.
- Drives compile-time conditionals consumed across C sources (`include/config.h` defines).
- Controls packaging/build profile tradeoffs (minimal vs full-feature builds).

## Risks
- Option combinations can fail late if transitive pkg-config metadata is absent.
- Auto-detection behavior (especially zoned/ext4 compatibility paths) may differ across distro kernel-header/package versions.
- Crypto provider minimum versions are strict; older distros may require non-default provider overrides.

## Study notes
- Includes helper macro `PKG_STATIC` to compute static-link flags via `pkg-config --static`.
- `EXPERIMENTAL=1` prints a strong production warning in configure summary.
- `UDEVDIR` assignment is conditional on udev version >= 190.
