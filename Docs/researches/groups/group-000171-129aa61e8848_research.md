# Group Research: group-000171-129aa61e8848

## Scope Summary
This group covers four aurweb gettext locale catalogs under `sources/arch-packaging/aurweb/po/`:
- Hungarian (`hu`) with high but incomplete translation coverage.
- Indonesian (`id`) with low partial coverage.
- Indonesian (Indonesia) (`id_ID`) scaffold catalog with zero translations.
- Icelandic (`is`) scaffold catalog with zero translations.

All files share the same upstream message domain (`aurweb`) and POT creation baseline (`2020-01-31`), with references spanning legacy PHP and newer Python/Jinja codepaths.

## Cross-File Findings
- Message volume is consistent across all four files (526 messages, including plural forms).
- No fuzzy (`#, fuzzy`) or obsolete (`#~`) entries were detected.
- `php-format` entries are common across all files, making placeholder integrity a key localization safety concern.
- Locale readiness varies sharply:
  - `hu`: 477 translated / 49 untranslated.
  - `id`: 36 translated / 490 untranslated.
  - `id_ID`: 0 translated / 526 untranslated.
  - `is`: 0 translated / 526 untranslated.
- `id_ID` and `is` show default `Last-Translator` header placeholders, indicating incomplete catalog stewardship.

## Output Documents Written
- `Docs/researches/sources/arch-packaging/aurweb/po/hu.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/id.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/id_ID.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/is.po_research.md`
- `Docs/researches/groups/group-000171-129aa61e8848_research.md`
