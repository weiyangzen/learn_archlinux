# Group Research: `group-000745-6bc22162c089`

## Scope Summary
This group contains one manifest item: a binary Bash localization catalog for Simplified Chinese.

- Analyzed file: `sources/base-system/bash/po/zh_CN.gmo`
- Classification: binary GNU gettext catalog (`.gmo`)
- Primary role: runtime localization artifact generated from `zh_CN.po` for Bash NLS output.

## Cross-File Observations
- The target file sits in a complete gettext localization layout with `LINGUAS`, `POTFILES.in`, many locale `*.po`/`*.gmo` pairs, and Bash translation template assets.
- Evidence indicates `zh_CN.gmo` corresponds to Bash `5.3-rc2` translation data and includes hundreds of user-facing shell messages.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bash/po/zh_CN.gmo_research.md`
