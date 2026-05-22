# Research: sources/arch-packaging/pacman/scripts/makepkg.sh.in

## Purpose
Primary package build orchestrator for Arch-style PKGBUILDs. It validates environment/config, resolves dependencies, runs PKGBUILD functions, creates package/source archives, optionally signs and installs outputs.

## Important symbols/config
- Core constants/substitution points:
  - `makepkg_version=@PACKAGE_VERSION@`
  - `confdir=@sysconfdir@`
  - `BUILDSCRIPT=@BUILDSCRIPT@`
  - `MAKEPKG_LIBRARY=${MAKEPKG_LIBRARY:-'@libmakepkgdir@'}`
- Imports every library script under `"$MAKEPKG_LIBRARY"/*.sh`.
- Option/state flags include build flow gates: `BUILDPKG`, `NOBUILD`, `SOURCEONLY`, `REPKG`, `NOARCHIVE`, `DEP_BIN`, `RMDEPS`, `SIGNPKG`, `INFAKEROOT`, `SPLITPKG`, etc.
- Key function clusters:
  - Process/safety: `trap_exit`, `clean_up`, `error_function`.
  - Dependency handling: `run_pacman`, `check_deps`, `handle_deps`, `resolve_deps`, `remove_deps`.
  - PKGBUILD execution: `run_function_safe`, `run_prepare`, `run_build`, `run_check`, `run_package`.
  - Metadata/archive creation: `write_pkginfo`, `write_buildinfo`, `create_package`, `create_srcpackage`, `create_debug_package`.
  - Packaging mode control: `run_single_packaging`, `run_split_packaging`, `check_build_status`, `install_package`.
- Security/guardrails:
  - Refuses root execution except internal fakeroot mode (`-F` plus `FAKEROOTKEY`).
  - Verifies writable directories and PKGBUILD location/line-ending constraints.

## Dependencies
- External tools listed in header (awk, bsdtar, fakeroot, gpg, compression tools, etc.).
- Deeply depends on `libmakepkg` utility APIs (path ops, config linting, source download, integrity checks, signing helpers, etc.).
- Uses `pacman`/`pacman-conf` for dependency and install operations.

## Integration role
- Central glue between PKGBUILD schema and pacman package format.
- Runs normal build stages (`prepare/build/check/package`) and also special flows:
  - `--geninteg` checksum generation
  - `--printsrcinfo` metadata output
  - source-package-only creation (`-S`/`--allsource`)
  - reproducible build timestamp normalization via `SOURCE_DATE_EPOCH`.
- Produces `.PKGINFO`, `.BUILDINFO`, `.MTREE`, package archives, and optional signatures.

## Risks
- Heavy reliance on sourced shell libraries means path/substitution errors can fail early and opaquely.
- Dynamic use of shell expansion/eval (e.g., arch attribute merge, variable backups) increases maintenance complexity.
- Dependency auto-install/remove (`--syncdeps`, `--rmdeps`) can alter system state; partial failures are explicitly handled but still operationally sensitive.
- Build behavior pivots on many flags and PKGBUILD function presence; edge combinations are easy to regress.

## Study notes
- Control flow is strongly phase-based: parse/options -> config/path lint -> PKGBUILD load/lint -> deps -> source/extract/prepare -> build/check -> fakeroot packaging -> signing/install.
- The fakeroot re-entry (`enter_fakeroot`) is a key architectural boundary: outer process prepares, inner process performs package filesystem staging.
