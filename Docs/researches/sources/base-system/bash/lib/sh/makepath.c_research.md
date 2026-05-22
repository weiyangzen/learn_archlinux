# Research: sources/base-system/bash/lib/sh/makepath.c

## Purpose
Joins directory-prefix path fragments with target subpaths under shell-specific rules.

## Important symbols/config
- API: `sh_makepath(const char *path, const char *dir, int flags)`.
- Flags:
  - `MP_DOTILDE`: tilde-expand `path`.
  - `MP_DOCWD`: substitute cwd when path empty.
  - `MP_RMDOT`: strip leading `./` from `dir`.
  - `MP_IGNDOT`: treat `.` / `./` prefix as empty.
- Uses helper `get_working_directory`, fallback `PWD`, then `.`.

## Dependencies
- Bash variable/cwd helpers, `bash_tilde_expand`, allocation helpers.

## Integration role
Used in path resolution flows (`CDPATH` handling, path reconstruction helpers).

## Risks
- Flag interactions can alter resulting slash behavior subtly.
- Returns allocated memory except when dot-path ignored sentinel path is used internally.

## Study notes
Explicitly aligned with constants in `externs.h`; mismatch would break call-site assumptions.
