# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/util.sh.in

- Purpose: Shared utility helpers for lint modules.
- Important symbols/config: `check_files_exist(kind, files...)` verifies each non-empty path is a regular file.
- Dependencies: `util/message.sh` for standardized error output.
- Integration role: Reused by file-reference linters (`install`, `changelog`) to centralize file existence semantics.
- Risks: Uses `-f` only; symlink or special-file acceptance policy is intentionally strict and may surprise maintainers.
- Study notes: Empty file entries are skipped by design (`[[ $file && ! -f $file ]]`).
