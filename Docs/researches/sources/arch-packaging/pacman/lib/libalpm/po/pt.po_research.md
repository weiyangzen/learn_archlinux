# Research: sources/arch-packaging/pacman/lib/libalpm/po/pt.po

## Purpose
Portuguese (`pt`, European Portuguese locale tag) gettext catalog for libalpm messages.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 1279 lines, 37430 bytes.
- Header highlights:
  - `Language: pt`
  - `Last-Translator: Andre Moreira <afrmscb@gmail.com>, 2025`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : ...`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Full-file metrics:
  - `entries=235`
  - `c-format flags=234`
  - `fuzzy=0`
  - `empty msgstr entries=29`
- Reference pattern mirrors full libalpm domain (error/util/hook/signing/sync/dload/add/etc.).

## Dependencies
- gettext catalog lifecycle (extraction, merge, compile).
- Runtime locale and gettext bindings in pacman/libalpm.

## Integration Role
- Portuguese translation target distinct from Brazilian Portuguese (`pt_BR.po`).
- Supports localized output across package lifecycle and failure paths.

## Risks
- 29 untranslated entries remain; several involve database inconsistency/filesystem diagnostics where clarity matters for recovery.
- Locale coexistence with `pt_BR` can cause translator divergence or terminology drift across Portuguese variants.

## Study Notes
- Catalog length is larger than many peers due to metadata/comments wrapping, not more msgid entries.
- Completion level is moderate; important operational strings still missing.
