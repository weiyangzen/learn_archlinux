# Group Research Trace: group-000606-f85b60b0f2b2

## Scope Summary
This group covers ACL gettext localization infrastructure in `sources/base-system/acl/po/`: ignore rules, locale selection, gettext Makevars policy, seven language catalogs, and the POTFILES regeneration script.

## Key Group Observations
- Locale freshness is uneven: `fr`, `ka`, and `pl` are relatively recent; `de`, `es`, `gl`, `sv` are older.
- Fuzzy translation debt exists in `es`, `fr`, `gl`, `sv`.
- `sv.po` is the only latin1 (`iso-8859-1`) file, introducing encoding compatibility risk.
- `update-potfiles` is a critical maintenance script because it defines gettext extraction inputs.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/acl/po/.gitignore_research.md`
- `Docs/researches/sources/base-system/acl/po/LINGUAS_research.md`
- `Docs/researches/sources/base-system/acl/po/Makevars_research.md`
- `Docs/researches/sources/base-system/acl/po/de.po_research.md`
- `Docs/researches/sources/base-system/acl/po/es.po_research.md`
- `Docs/researches/sources/base-system/acl/po/fr.po_research.md`
- `Docs/researches/sources/base-system/acl/po/gl.po_research.md`
- `Docs/researches/sources/base-system/acl/po/ka.po_research.md`
- `Docs/researches/sources/base-system/acl/po/pl.po_research.md`
- `Docs/researches/sources/base-system/acl/po/sv.po_research.md`
- `Docs/researches/sources/base-system/acl/po/update-potfiles_research.md`
