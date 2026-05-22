# Group Research Trace: group-000176-970ed0a6c92f

## Group Summary
This group covers three `aurweb` localization catalogs under `po/` for Swedish, Turkish, and Ukrainian. They implement the same message keyspace (AUR UI, account and package moderation flows, request lifecycle messaging, and notification text) with locale-specific pluralization behavior.

## Cross-file Findings
- All three catalogs target the same extraction baseline (`POT-Creation-Date: 2020-01-31 09:29+0100`) and point bug reporting to Arch Linux `aurweb` GitLab issues.
- Structural parity is high across files:
  - `526` translatable entries each (excluding header)
  - `5` pluralized entries each
  - `66` `php-format` entries each
- Completeness differs:
  - `sv_SE.po`: fully translated (0 untranslated entries)
  - `tr.po`: 27 untranslated entries
  - `uk.po`: 27 untranslated entries
- References span mixed legacy/new stack components (`html/*.php`, `template/*.php`, `templates/partials/*.html`, `aurweb/routers/*.py`, `scripts/notify.py`), indicating catalogs bridge migration-era surfaces.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/po/sv_SE.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/tr.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/uk.po_research.md`
