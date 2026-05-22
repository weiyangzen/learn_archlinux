# Research: `sources/base-system/bash/support/mkversion.sh`

## Purpose
`mkversion.sh` generates C preprocessor version metadata for Bash (typically for `version.h`) so release/build info is reproducible from command-line inputs and local state.

## Important Symbols / Config
- CLI flags: `-d` (distribution version, required), `-p` (patch level), `-s` (release status), `-b` (increment build), `-o` (output file), `-S` (source dir for `patchlevel.h`).
- Version state variables: `dist_version`, `patch_level`, `rel_status`, `build_ver`.
- File inputs: `.build` (current build counter), `${source_dir}/patchlevel.h` (fallback patch level).
- Output macros include `DISTVERSION`, `BUILDVERSION`, `RELSTATUS`, `DEFAULT_COMPAT_LEVEL`, `SCCSVERSION`.

## Dependencies
- POSIX shell utilities: `basename`, `expr`, `grep`, `awk`, `sed`, `cat`, redirection/`exec`.
- Local files: `.build`, `patchlevel.h`.

## Integration Role
This is a release/build helper in Bash’s build system. It decouples version-string generation from make logic and centralizes formatting/validation.

## Risks
- Build number persistence is mutable shared state (`.build`), so concurrent builds can race.
- Distribution-version parsing is intentionally narrow; unusual version patterns are rejected.
- Some arguments (`-p`) are effectively optional now, which can hide misconfigured release metadata.

## Study Notes
- Script normalizes single-number versions into `X.00` and computes `DEFAULT_COMPAT_LEVEL` from major+minor.
- `-b` both changes output and writes back `.build`, making it stateful beyond stdout content.
