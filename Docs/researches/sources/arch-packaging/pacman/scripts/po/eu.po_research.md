# Research: sources/arch-packaging/pacman/scripts/po/eu.po

## Purpose
Basque (`eu`) GNU gettext catalog for pacman script tooling. It localizes user-facing messages emitted by `makepkg`, `pacman-key`, `repo-add`, `pacman-db-upgrade`, and many `libmakepkg` modules.

## Important symbols/config
- File type: GNU gettext PO (ASCII text), size 63,468 bytes, 1,952 lines.
- Header highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: eu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
- Formatting contract:
  - `202` entries flagged `sh-printf-format` (placeholder integrity is critical).
  - `msgfmt -c --check-format` passes.
- Coverage snapshot (`msgfmt --statistics`):
  - `318 translated`, `59 untranslated` (377 total messages).
- Plurals:
  - 2 pluralized message groups (e.g., key disable/sign actions).

## Dependencies
- GNU gettext toolchain (`msgfmt`, `msgattrib`) for validation/compilation.
- Upstream string extraction from pacman script sources (`*.sh.in`).
- Runtime locale selection in shell environment to activate this catalog.

## Integration role
- Acts as the Basque localization layer for script diagnostics/help output.
- Strongest coupling is to:
  - `scripts/makepkg.sh.in` (119 references)
  - `scripts/pacman-key.sh.in` (77)
  - `scripts/repo-add.sh.in` (63)
  - `scripts/libmakepkg/*` aggregate references (220)
- The catalog references 69 distinct script/module files, so it is broad rather than component-local.

## Risks
- Remaining untranslated strings are concentrated in operational/security paths (notably `pacman-key`, `repo-add`, and some lint/source helper messages), leading to mixed-language UX.
- `PO-Revision-Date`/translator metadata are old relative to `POT-Creation-Date`, indicating potential lag from template evolution.
- Any future placeholder mismatch would break runtime formatting, though current checks are clean.

## Study notes
- `eu` and `eu_ES` are near-identical; in this snapshot `eu` is slightly more complete.
- Priority translation targets should be remaining admin/help-path messages and source verification flows.
