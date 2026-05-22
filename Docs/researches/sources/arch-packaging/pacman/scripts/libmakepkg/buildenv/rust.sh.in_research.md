# Research: sources/arch-packaging/pacman/scripts/libmakepkg/buildenv/rust.sh.in

## Purpose
Adds debug path remapping to Rust builds through `RUSTFLAGS` when debug mode is enabled.

## Important Symbols And Config
- `buildenv_vars+=('RUSTFLAGS' 'DEBUG_RUSTFLAGS')`: registers mutable/clearable vars.
- `buildenv_functions+=('buildenv_rust')`: callback registration.
- Gate: `check_option "debug" "y" && ! check_option "buildflags" "n"`.
- `append_once DEBUG_RUSTFLAGS "--remap-path-prefix=$srcdir=${DBGSRCDIR:-/usr/src/debug}/${pkgbase}"`.
- `append_once RUSTFLAGS "$DEBUG_RUSTFLAGS"`.

## Dependencies
- Sources `util/option.sh` and `util/util.sh`.
- Uses globals: `srcdir`, `pkgbase`, `DBGSRCDIR`, `RUSTFLAGS`, `DEBUG_RUSTFLAGS`.

## Integration Role
Aligns Rust debug symbol/source mapping behavior with C/C++/Fortran modules, contributing to cross-language reproducibility and consistent debug package source paths.

## Risks
- Rust toolchain compatibility with remap flags is required; older toolchains may not behave uniformly.
- Like other modules, duplicate suppression is string-based and may not catch equivalent variant spellings.

## Study Notes
- Uses Rust-native remap syntax (`--remap-path-prefix`) rather than GCC-style flags, indicating language-specific handling inside common buildenv architecture.
