# Research: sources/arch-packaging/devtools/config/makepkg/x86_64_v3.conf.d/fortran.conf

## Purpose
Defines Makepkg Fortran-language build defaults for the `x86_64_v3` devtools profile. It centralizes optimization, hardening, and debug flag variables used when packaging software with Fortran sources.

## Important Symbols / Config
- `FFLAGS`: Primary Fortran compiler flags.
  - Architecture/perf: `-march=x86-64 -mtune=generic -O2 -pipe`
  - PLT and hardening: `-fno-plt -Wp,-D_FORTIFY_SOURCE=3 -fstack-clash-protection -fcf-protection`
  - Frame pointers: `-fno-omit-frame-pointer -mno-omit-leaf-frame-pointer`
- `FCFLAGS="$FFLAGS"`: Mirrors `FFLAGS` so both common Fortran flag variables stay aligned.
- `DEBUG_FFLAGS="-g"`: Debug augmentation set used for debug-capable build flows.
- Header hints:
  - `#!/hint/bash` and `shellcheck disable=2034` indicate this file is sourced for variable definitions (not executed standalone), so “assigned but unused” warnings are intentionally suppressed.

## Dependencies
- Consumed by Arch `makepkg` configuration layering under `/etc/makepkg.conf.d/...`.
- Semantics depend on GNU Fortran (`gfortran`) accepting the provided flags.
- Interacts with packaging tooling that reads `FFLAGS`, `FCFLAGS`, and `DEBUG_FFLAGS`.

## Integration Role
Acts as a language-specific include in the devtools configuration tree for `x86_64_v3` profile builds. It helps enforce consistent baseline hardening and debugging behavior across Fortran-based packages built in this environment.

## Risks
- `-march=x86-64` is conservative for a profile named `x86_64_v3`; potential underuse of v3 CPU features if no higher-level override exists.
- Forced frame pointers and hardening flags can reduce peak performance or expose latent build issues in brittle upstream projects.
- `_FORTIFY_SOURCE=3` requires compatible toolchain/libc behavior; mismatched environments may fail or warn.

## Study Notes
- This file is intentionally minimal and declarative, suggesting a modular “one language per conf.d file” strategy.
- `FCFLAGS` reuse of `FFLAGS` avoids drift and keeps compiler invocation consistent.
- No linker or LTO flags are set here; those are likely controlled in broader makepkg profile files.
