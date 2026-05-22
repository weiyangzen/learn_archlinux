# Group Research: group-000533-ffbad9731e32 (Worker slot 69)

## Scope Summary
This group covers `pacman` `libmakepkg` configuration linting scripts and their Meson install wiring under `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/`. The files collectively implement config schema and value checks for `makepkg.conf` fields (arrays, path/extension prefixes, numeric settings, and packager metadata).

## Cross-File Integration Notes
- Every lint shell module follows the same pattern: include guard, `MAKEPKG_LIBRARY` default, `util/message.sh` import, and registration into `lint_config_functions`.
- `meson.build` is the install bridge that converts all listed `.sh.in` templates into runtime scripts in `share/makepkg/lint_config`.
- Validation severity differs by rule: most checks emit `error` and should fail lint; `packager.sh.in` emits only `warning`.
- Notable reliability concern: `buildenv.sh.in` accumulates `ret` but does not return it explicitly.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/buildenv.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/ext.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/meson.build_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/nproc.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/packager.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/paths.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/source_date_epoch.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/variable.sh.in_research.md`
