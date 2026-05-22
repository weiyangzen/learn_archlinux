# Group Research Trace: group-000682-dcb4c3eea289

## Scope Summary
This group covers Bash gettext localization infrastructure and Afrikaans locale artifacts under `sources/base-system/bash/po/`.

## Group-Level Observations
- Build/update control is split cleanly between generic gettext template logic (`Makefile.in.in`) and package policy knobs (`Makevars`).
- Extraction coverage is governed by `POTFILES.in` plus special generated-source hooks in `Rules-builtins`.
- English quote-style synthetic catalogs are managed through `Rules-quot` and companion sed/header templates.
- Afrikaans artifacts indicate substantial age and partial coverage (`af.po` heavily fuzzy/untranslated; `af.gmo` minimal compiled payload).

## Per-File Docs Written
- `Docs/researches/sources/base-system/bash/po/LINGUAS_research.md`
- `Docs/researches/sources/base-system/bash/po/Makefile.in.in_research.md`
- `Docs/researches/sources/base-system/bash/po/Makevars_research.md`
- `Docs/researches/sources/base-system/bash/po/POTFILES.in_research.md`
- `Docs/researches/sources/base-system/bash/po/README_research.md`
- `Docs/researches/sources/base-system/bash/po/Rules-builtins_research.md`
- `Docs/researches/sources/base-system/bash/po/Rules-quot_research.md`
- `Docs/researches/sources/base-system/bash/po/af.gmo_research.md`
- `Docs/researches/sources/base-system/bash/po/af.po_research.md`
