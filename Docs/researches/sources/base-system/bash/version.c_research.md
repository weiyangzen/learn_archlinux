# Research: `sources/base-system/bash/version.c`

## Purpose
`version.c` publishes Bash distribution/build version metadata and exposes formatted version-display helpers.

## Important symbols and config
- Immutable version constants wired from build macros:
- `dist_version`, `patch_level`, `build_version`, `release_status`, `sccs_version`.
- User-visible metadata strings: `bash_copyright`, `bash_license`.
- Compatibility defaults: `default_compatibility_level`, mutable `shell_compatibility_level`.
- APIs:
- `shell_version_string()`: lazily formats a static `dist.patch(build)[-status]` string.
- `show_shell_version(int extended)`: prints version line and optional copyright/license/warranty text.

## Dependencies
- Build-time headers: `version.h`, `patchlevel.h`, `conftypes.h`, optional `buildconf.h` for cross-compiling.
- I18n: `bashintl.h` and `_()`/`N_()` wrappers.
- Runtime global: `shell_name` extern (declared but not used directly in this file’s output path).

## Integration role
- Provides canonical version text used by shell startup/reporting paths and by compatibility logic elsewhere (`variables.c` consumes related version constants for `BASH_VERSINFO`).

## Risks and sharp edges
- Uses a static fixed-size buffer (`tt[32]`) for formatted version; currently sufficient for expected macro values but still bounded.
- Formatting path depends on compile-time `HAVE_SNPRINTF`; fallback `sprintf` is less defensive.

## Study notes
- Treat this file as metadata plumbing, not policy logic; most behavior comes from compile-time macro values.
