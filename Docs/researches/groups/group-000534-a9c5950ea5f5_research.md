# Group Research: group-000534-a9c5950ea5f5

## Scope summary
This group covers `pacman` `libmakepkg` package-lint modules and their Meson build wiring. The shell modules register lint callbacks through `lint_package_functions` and rely on shared messaging helpers from `util/message.sh`. Together they enforce package hygiene around leaked build paths, forbidden root dotfiles, newline-containing paths, and stale backup metadata.

## Integration observations
- Build-time: `meson.build` installs all listed `*.sh.in` modules into `$(datadir)/makepkg/lint_package` via `SCRIPT_EDITOR` preprocessing.
- Runtime: each module uses source guards, resolves `MAKEPKG_LIBRARY`, imports message utilities, and appends one function to the lint callback array.
- Severity mix: `dotfiles` and `file_names` can return non-zero; `build_references` and `missing_backup` are warning-only.

## Risks across the group
- Inconsistent severity may allow problematic packages to pass unless downstream policy treats warnings strictly.
- Content/path scans can be expensive on very large package trees.
- `meson.build` source list is a manual registry; missing entries lead to uninstalled checks.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/build_references.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/dotfiles.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/file_names.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/meson.build_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/missing_backup.sh.in_research.md`
