# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/backup.sh.in

- Purpose: Validates `backup` entries across global scope and split package overrides.
- Important symbols/config: `lint_backup`; merges `backup[@]` with `extract_function_variable "package_$name" backup 1 list`.
- Dependencies: `util/pkgbuild.sh` for function-variable extraction and package enumeration; `util/message.sh` for lint errors.
- Integration role: Catches path-format issues before package metadata generation.
- Risks: Only checks leading slash; does not validate path traversal or duplicate entries at this stage.
- Study notes: Rule is strict: entries must be relative paths, so `/etc/...` style values are rejected.
