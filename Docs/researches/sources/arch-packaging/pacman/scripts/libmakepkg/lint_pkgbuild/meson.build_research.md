# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/meson.build

- Purpose: Build/install manifest for lint-pkgbuild module scripts.
- Important symbols/config: `libmakepkg_module = 'lint_pkgbuild'`, `sources` list, `custom_target(...)`, `SCRIPT_EDITOR`, install path `datadir/makepkg/lint_pkgbuild`.
- Dependencies: Meson build system variables/options; templated `.sh.in` files in same directory.
- Integration role: Converts each source template into installed runtime scripts via editor/substitution step.
- Risks: Missing source list entries silently omit module installation; ordering in list may affect deterministic packaging expectations.
- Study notes: Uses `@BASENAME@` output so generated files drop `.in` suffix during install.
