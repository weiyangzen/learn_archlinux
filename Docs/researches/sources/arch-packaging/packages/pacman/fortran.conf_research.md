# Research: sources/arch-packaging/packages/pacman/fortran.conf

## Purpose
Language-specific makepkg drop-in that defines default Fortran compilation and debug flags for Arch package builds.

## Important Symbols / Config
- `FFLAGS` includes hardening/perf defaults: `-O2`, `-D_FORTIFY_SOURCE=3`, stack/clash and control-flow protections, frame-pointer retention.
- `FCFLAGS="$FFLAGS"` mirrors the same defaults.
- `DEBUG_FFLAGS="-g"` extends debug builds.

## Dependencies
- Consumed by makepkg when placed in `/etc/makepkg.conf.d/`.
- Assumes GNU Fortran-compatible options.

## Integration Role
Extends global build policy into Fortran toolchains so package hardening/debug behavior stays consistent across languages.

## Risks
- Toolchain incompatibility if non-gfortran compiler interprets flags differently.
- Hardening flags can expose build failures in legacy Fortran code.

## Study Notes
- Includes `shellcheck` suppression because this is sourced config defining variables rather than executing logic.
