# Group Research: group-000621-fe7156e726ce

## Scope summary
This group covers gettext localization assets for `sources/base-system/attr/po`: locale catalogs (`*.po`), translation build config (`Makevars`, `LINGUAS`), artifact ignore policy (`.gitignore`), and POT file source manifest generation (`update-potfiles`).

## Cross-file findings
- Locale freshness is uneven: `fr`, `ka`, `pl`, and `nl` have comparatively recent POT/revision metadata, while `de/cs/es/gl/sv` are much older.
- Fuzzy entry concentration suggests maintenance debt in several catalogs: highest in `sv` (8), then `cs/es/gl` (3 each), and `fr/nl` (1 each); `de/ka/pl` show none.
- Encoding is mostly UTF-8, except `sv.po` (`iso-8859-1`), which increases compatibility risk with UTF-8-first tooling.
- `Makevars` and `update-potfiles` define extraction boundaries and keywords; translation quality depends directly on these controls.

## Integration role in repository
Collectively, these files determine which strings are extracted, which locales are shipped, and how end users see localized output from attr CLI/library operations.

## Per-file docs written
- `Docs/researches/sources/base-system/attr/po/.gitignore_research.md`
- `Docs/researches/sources/base-system/attr/po/LINGUAS_research.md`
- `Docs/researches/sources/base-system/attr/po/Makevars_research.md`
- `Docs/researches/sources/base-system/attr/po/cs.po_research.md`
- `Docs/researches/sources/base-system/attr/po/de.po_research.md`
- `Docs/researches/sources/base-system/attr/po/es.po_research.md`
- `Docs/researches/sources/base-system/attr/po/fr.po_research.md`
- `Docs/researches/sources/base-system/attr/po/gl.po_research.md`
- `Docs/researches/sources/base-system/attr/po/ka.po_research.md`
- `Docs/researches/sources/base-system/attr/po/nl.po_research.md`
- `Docs/researches/sources/base-system/attr/po/pl.po_research.md`
- `Docs/researches/sources/base-system/attr/po/sv.po_research.md`
- `Docs/researches/sources/base-system/attr/po/update-potfiles_research.md`

## Study notes
Future deep-dive should verify whether `XGETTEXT_OPTIONS` (`_`, `N_`) and `update-potfiles` directory filters still capture all translatable strings in the evolving attr codebase.
