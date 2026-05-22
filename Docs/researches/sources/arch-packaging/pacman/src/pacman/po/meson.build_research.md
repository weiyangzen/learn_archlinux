# Research: `sources/arch-packaging/pacman/src/pacman/po/meson.build`

## Purpose
Meson build definition for Pacman localization extraction/compilation via gettext.

## Important Symbols / Config
- File type: ASCII Meson script, 410 bytes, 15 lines.
- Core call: `i18n.gettext('pacman', args: [...])`.
- Key gettext args configured:
- `--directory=@0@` with `meson.current_source_dir()`.
- `--msgid-bugs-address=https://gitlab.archlinux.org/pacman/pacman/-/issues`.
- `--copyright-holder="Pacman Development Team <pacman-dev@archlinux.org>"`.
- `--language c` (extract from C sources).
- Keyword extraction rules:
- `_` with `--flag=_:1:c-format`.
- `_n` with `--flag=_n:1:c-format` and `--flag=_n:2:c-format`.

## Dependencies
- Meson `i18n` module.
- GNU gettext-compatible extraction flow.
- C source code using `_()` and `_n()` macros with `printf`-style formatting.

## Integration Role
Defines how translatable strings are discovered and how `.po` catalogs are generated/updated/validated in the Pacman build pipeline. It is the coupling point between C source macros and locale catalogs in `po/`.

## Risks
- Missing keyword definitions here would silently drop strings from catalogs.
- Incorrect `c-format` flags can weaken placeholder validation and allow runtime format mismatches.
- `--language c` assumes extraction from C-only sources; additional languages would require explicit extension.

## Study Notes
- Script is minimal and focused; all sibling locale files depend on this configuration for extraction fidelity.
- Central review target when introducing new translation macros or changing formatting conventions.
