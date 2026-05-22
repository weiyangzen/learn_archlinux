# Research: sources/arch-packaging/pacman/lib/libalpm/po/nb.po

## Purpose
Norwegian Bokmal (`nb`) gettext catalog for `libalpm` operational and error messages.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 1254 lines, 35325 bytes.
- Header highlights:
  - `Language: nb`
  - `Last-Translator: Alexander F. Rodseth <xyproto@archlinux.org>, 2025`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Full-file metrics:
  - `entries=235`
  - `c-format flags=234`
  - `fuzzy=0`
  - `empty msgstr entries=15`
- Module reference distribution matches libalpm-wide message surface (error/util/hook/signing/add/dload/sync/etc.).

## Dependencies
- Depends on msgid stability from libalpm C sources and gettext extraction settings.
- Runtime dependency on compiled locale catalogs (`.mo`) and locale selection.

## Integration Role
- Supplies localized runtime text for one of the supported pacman/libalpm locales.
- Participates in the same translation pipeline as other `po/*.po` files.

## Risks
- 15 untranslated strings still produce English fallback; these include sandbox/Landlock and metadata validation diagnostics.
- As with all `c-format` entries, placeholder divergence risk exists if manual edits are incorrect.

## Study Notes
- Better completion level than several peer catalogs in this manifest batch.
- Notable untranslated set clusters around newer security sandbox messaging, useful for targeted translation updates.
