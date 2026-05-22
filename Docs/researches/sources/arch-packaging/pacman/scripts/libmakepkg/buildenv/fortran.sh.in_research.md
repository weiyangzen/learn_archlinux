# Research: sources/arch-packaging/pacman/scripts/libmakepkg/buildenv/fortran.sh.in

## Purpose
Extends debug path remapping support to Fortran toolchains by managing `FFLAGS`/`FCFLAGS` and `DEBUG_FFLAGS`.

## Important Symbols And Config
- `buildenv_vars+=('FFLAGS' 'FCFLAGS' 'DEBUG_FFLAGS')`: registers variables that can be cleared by buildenv toggles (notably `buildflags`).
- `buildenv_functions+=('buildenv_fortran')`: hook registration.
- `buildenv_fortran()`: when debug is enabled and buildflags not disabled:
- `append_once DEBUG_FFLAGS "-ffile-prefix-map=$srcdir=${DBGSRCDIR:-/usr/src/debug}/${pkgbase}"`
- `append_once FFLAGS "$DEBUG_FFLAGS"`
- `append_once FCFLAGS "$DEBUG_FFLAGS"`

## Dependencies
- Sources `util/option.sh` and `util/util.sh`.
- Uses `append_once`, `check_option`, plus globals: `srcdir`, `pkgbase`, `DBGSRCDIR`, `FFLAGS`, `FCFLAGS`.

## Integration Role
Brings feature parity with C/C++ debug remapping for Fortran builds, ensuring mixed-language packages receive consistent debug path treatment.

## Risks
- Assumes Fortran compilers accept GCC-style `-ffile-prefix-map`; non-GNU toolchains may reject it.
- Shared `DEBUG_FFLAGS` injection into both `FFLAGS` and `FCFLAGS` can be too broad for some projects.

## Study Notes
- Newly added in recent pacman era (copyright starts 2024), indicating ongoing expansion of buildenv language coverage.
