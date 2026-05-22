# Research: sources/base-system/bash/support/config.rpath

## Purpose
Computes platform-dependent linker/runtime path variables (rpath-related) and emits shell assignments for configure logic.

## Important symbols/config
- Input expectations: canonical `HOST`, plus env (`CC`, `GCC`, `LDFLAGS`, `LD`, `with_gnu_ld`).
- Output variables (prefixed to `acl_cv_` via `sed`):
  - `wl`, `libext`, `shlibext`, `libname_spec`, `library_names_spec`
  - `hardcode_libdir_flag_spec`, `hardcode_libdir_separator`
  - `hardcode_direct`, `hardcode_minus_L`
- Extensive OS/compiler conditionals for GNU/non-GNU ld and vendor linkers.

## Dependencies
- Shell tools (`sed`, `grep`, `strings`, compiler/linker commands).
- Host canonical triplet parsing.

## Integration role
Supplies configure-time linker policy for shared library lookup behavior, especially for portable loadable/shared objects.

## Risks
- Highly environment-sensitive; small toolchain differences alter emitted flags.
- Some branches rely on linker `--help`/`-v` output pattern stability.
- Legacy platform paths include assumptions that may be obsolete.

## Study notes
- Originates from gnulib/libtool lineage; safest maintenance path is upstream refresh.
- Critical for avoiding runtime load failures due to bad rpath encoding.
