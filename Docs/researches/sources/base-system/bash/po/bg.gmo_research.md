# Research: `sources/base-system/bash/po/bg.gmo`

## Purpose
Compiled GNU gettext message catalog (`.gmo`) for Bash Bulgarian (`bg`) localization. It provides runtime-translated user-facing strings when locale is Bulgarian.

## File metadata / provenance
- Path: `sources/base-system/bash/po/bg.gmo`
- Size: `258404` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog stats (from `file`): `613 messages`
- Header signature (hex): starts with `de 12 04 95` (GNU MO magic, little-endian form)
- Embedded catalog header (from `msgunfmt`): `Project-Id-Version: bash-5.3-rc2`, `Language: bg`, `PO-Revision-Date: 2025-06-03 13:31+0200`

## Important symbols / config
- Format-level structure: MO header + string tables (original/translated offsets), as expected for GNU gettext catalogs.
- Not source-editable directly; generated from `bg.po`.
- Runtime installation target is `.../LC_MESSAGES/<domain>.mo` (compiled catalog copied/linked during install flow).

## Dependencies
- Build tools: `msgfmt`/`gmsgfmt` (defined in `po/Makefile.in.in` as `MSGFMT`/`GMSGFMT`).
- Source dependency: `sources/base-system/bash/po/bg.po`.
- Build orchestration: gettext PO make rules in `sources/base-system/bash/po/Makefile.in.in`.

## Integration role in repository
- `po/Makefile.in.in` rule `.po.gmo` compiles `<lang>.po` to `<lang>.gmo`.
- `install-data-yes` installs each `.gmo` as `<domain>.mo` into locale directories (`$(localedir)/<lang>/LC_MESSAGES`).
- `LINGUAS` includes `bg`, so this locale is part of the supported translation set.

## Risks / maintenance notes
- Binary artifact cannot be code-reviewed like plain text; drift can occur if `.po` and `.gmo` are not regenerated together.
- Build reproducibility depends on gettext toolchain behavior/version.
- `msgunfmt` emitted warnings for escaped control sequences (`\a`, `\r`) in message strings; may be intentional but worth periodic localization QA.

## Study notes
- Treat this file as generated output; primary review/edit surface is `bg.po`.
- For diffs and auditing, decode with `msgunfmt` and compare textual content rather than binary bytes.
