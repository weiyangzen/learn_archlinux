# Research: `sources/arch-packaging/devtools/config/makepkg/conf.d/fortran.conf`

## Purpose
Provides Arch `makepkg` Fortran-language defaults in a dedicated drop-in config (`/etc/makepkg.conf.d/fortran.conf`), analogous to how `CFLAGS` are managed for C/C++ builds.

## Important Symbols / Config
- `FFLAGS`: baseline Fortran compile flags:
  - arch tuning: `-march=x86-64 -mtune=generic`
  - optimization/perf baseline: `-O2 -pipe -fno-plt`
  - hardening: `-Wp,-D_FORTIFY_SOURCE=3 -fstack-clash-protection -fcf-protection`
  - frame-pointer policy: `-fno-omit-frame-pointer -mno-omit-leaf-frame-pointer`
- `FCFLAGS="$FFLAGS"`: keeps secondary Fortran flags aligned with `FFLAGS`.
- `DEBUG_FFLAGS="-g"`: debug overlay flag set intended for debug builds.
- `# shellcheck disable=2034`: intentional allowance for variable assignments that may appear unused in standalone shell analysis.

## Dependencies
- Consumed by Arch `makepkg` tooling and packaging environment that sources `makepkg.conf.d` fragments.
- References `gfortran` flag semantics (`linkman:gfortran[1]`), so effective behavior depends on GNU Fortran toolchain support.

## Integration Role
- Acts as a language-specific policy module under `devtools/config/makepkg/conf.d`.
- Aligns Fortran packages with distro-wide baseline hardening and reproducibility conventions used in Arch packaging workflows.

## Risks / Caveats
- `-march=x86-64` baseline may underutilize newer CPUs by design; this is intentional for binary compatibility.
- Some upstream Fortran projects can be sensitive to aggressive/default flags; packagers may need per-package overrides.
- Hardening flags such as `_FORTIFY_SOURCE=3` and control-flow protections can expose latent UB during builds.

## Study Notes
- This file is short but policy-dense: it encodes security/performance defaults rather than project logic.
- The explicit `FCFLAGS="$FFLAGS"` coupling is an important maintenance signal: if baseline flags change, both channels remain synchronized unless deliberately split.
