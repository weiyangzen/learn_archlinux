# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/changelog.sh.in

- Purpose: Verifies referenced `changelog` files exist as regular files.
- Important symbols/config: `lint_changelog`; temporarily rebinds loop variable `pkgname` to align `extract_function_variable` behavior.
- Dependencies: `lint_pkgbuild/util.sh` (`check_files_exist`), plus `util/pkgbuild.sh` and `util/message.sh`.
- Integration role: Validates metadata file references for both global and per-package changelog declarations.
- Risks: Relative file paths are resolved in current build context; moving invocation directory can affect findings.
- Study notes: The local `pkgname_backup` pattern mirrors packaging runtime behavior to avoid incorrect split-package extraction.
