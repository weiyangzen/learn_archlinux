# Group Research: group-000168-6d868bc40399

## Scope Summary
This group covers four aurweb localization catalogs under `sources/arch-packaging/aurweb/po/` for `el`, `es`, `es_419`, and `et`. All four share the same message template baseline (`527` msgids, `5` plural entries) and span both legacy PHP and newer Python/Jinja aurweb surfaces.

## Cross-File Findings
- Coverage differs sharply by locale:
  - `el`: `272` translated / `254` untranslated.
  - `es`: `434` translated / `92` untranslated.
  - `es_419`: `499` translated / `27` untranslated.
  - `et`: `0` translated / `526` untranslated.
- Each file contains `66` `php-format` messages, so placeholder preservation is a key correctness requirement.
- Reference comments show mixed extraction roots (`template/`, `templates/`) and one typo path (`templaets/...`), indicating historical source-path churn in catalogs.
- Highest-severity quality signal is in `es_419`: several translated strings appear to substitute `%s` with `1%s`, which may break runtime formatting.

## Group Risks
- Incomplete locales (`el`, especially `et`) cause frequent English fallback and inconsistent UX.
- Placeholder corruption in high-coverage locales can produce malformed strings even when translation coverage is high.
- Without automated i18n linting (placeholder checks + completeness thresholds), regressions are likely as upstream strings evolve.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/aurweb/po/el.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/es.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/es_419.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/et.po_research.md`
