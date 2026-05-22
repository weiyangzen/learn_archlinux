# Group Research Trace: group-000177-d69ca7aa9c56

## Scope summary
Processed four `aurweb` gettext locale catalogs under `sources/arch-packaging/aurweb/po/`:
- `vi.po`
- `zh.po`
- `zh_CN.po`
- `zh_TW.po`

All are readable text catalogs (GNU gettext format). No binary/unreadable files in this group.

## Group findings
- Locale files share one POT lineage (`POT-Creation-Date: 2020-01-31`) and one broad source-reference surface (73 unique referenced targets).
- Coverage split:
  - `vi.po`: untranslated catalog (0/526 translated).
  - `zh.po`: untranslated catalog (0/526 translated).
  - `zh_CN.po`: mostly translated (499/526 translated; 27 gaps).
  - `zh_TW.po`: fully translated (526/526 translated).
- All files include 66 `php-format` entries and 5 plural forms, requiring format-string-safe translation maintenance.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/aurweb/po/vi.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/zh.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/zh_CN.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/zh_TW.po_research.md`

