# Research: sources/arch-packaging/aurweb/po/fi_FI.po

## Purpose
Regional Finnish (Finland) locale stub (`fi_FI`) for `aurweb`. The file mirrors the message template space but currently serves as an untranslated placeholder catalog.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: fi_FI`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (not production-maintained metadata)
- Catalog structure: 527 entries including header, 526 translatable units.
- Completion snapshot: 0 translated, 526 untranslated (0.0% complete).
- Format-sensitive strings: 66 `php-format` entries; 5 pluralized entries present structurally.

## Dependencies
- Depends on same gettext extraction domain as primary locales (`html/*`, `lib/*`, `templates/*`, `aurweb/*`).
- Effective runtime behavior depends on locale fallback chain in `aurweb` i18n configuration; by itself it contributes no translated output.

## Integration Role
This file primarily preserves locale namespace compatibility (`fi_FI`) and message-key alignment with the POT/template. It can be used as a starting point for future regional localization or to satisfy tooling expectations for available locale codes.

## Risks
- If selected directly without fallback, users receive fully untranslated (source-language) UI.
- Placeholder translator metadata suggests no active ownership.
- `php-format` and plural forms still demand strict correctness when translations are later added.
- Same extractor comment typo appears once (`templaets/...`), indicating shared upstream source-map noise.

## Study Notes
- File is ASCII-text classified because all `msgstr` values are empty and content is template-like.
- No fuzzy/obsolete entries; clean skeleton generated from the same message inventory as other locales.
- Good candidate for diff-based bootstrapping from `fi.po` if regional split is intentionally maintained.
