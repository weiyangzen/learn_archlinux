# Research: sources/arch-packaging/devtools/src/lib/util/srcinfo.sh

## Purpose
Generates `.SRCINFO` content/files from PKGBUILD, with parallelized section generation for split packages to improve performance.

## Important Symbols / Config
- `DEVTOOLS_INCLUDE_UTIL_SRCINFO_SH`: include guard.
- `print_srcinfo(pkgpath=.)`: sources PKGBUILD; for single `pkgname` uses `write_srcinfo_content`; for split packages forks per-package `srcinfo_write_package` jobs then combines with `srcinfo_write_global` and separators.
- `write_srcinfo_file(pkgpath=.)`: user-facing wrapper writing `${pkgpath}/.SRCINFO` with `stat_busy/stat_done` and error handling.
- Uses `WORKDIR`/`setup_workdir` for temporary output directory allocation.

## Dependencies
- Internal: `lib/common.sh`.
- External makepkg libs: `/usr/share/makepkg/util/util.sh`, `/usr/share/makepkg/srcinfo.sh`.
- External binaries: `mktemp`, `cat`, `awk` (line counting downstream).

## Integration Role
Provides a deterministic `.SRCINFO` generation primitive used directly and indirectly (notably by `makepkg.sh` override) to keep package metadata output consistent with devtools expectations.

## Risks
- Sourcing PKGBUILD executes code; unsafe if input is untrusted.
- Parallel fan-out depends on background job stability; one failing package aborts combined output.
- Temporary directory cleanup is not explicit in this helper.

## Study Notes
- Explicitly disables `errexit` in child jobs because makepkg internals expect non-fatal probe behavior (`grep_function` path).
- Single-package fast path avoids parallel overhead.
