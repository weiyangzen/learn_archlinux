# Group Research: `group-000170-8c3ed6f4c190`

## Scope Summary
This group covers three aurweb gettext locale catalogs under `sources/arch-packaging/aurweb/po/`:
- Hebrew (`he.po`)
- Hindi India (`hi_IN.po`)
- Croatian (`hr.po`)

All three files share the same message universe shape (469 `msgid` entries, 5 plural entries, 66 `php-format` strings, 73 unique referenced source files), mapping translations to mixed legacy PHP and newer Python/router code paths.

## Comparative Findings
- `he.po`: near-complete translation coverage (no detected untranslated message entries).
- `hi_IN.po`: partially complete; notable untranslated role/permission strings.
- `hr.po`: heavily incomplete with large English fallback surface.

## Integration Notes
These catalogs are operationally coupled to aurweb gettext runtime and must preserve placeholder and plural semantics. Risk concentration is highest in partially translated locales where privileged workflow text may appear mixed-language.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/po/he.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/hi_IN.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/hr.po_research.md`
