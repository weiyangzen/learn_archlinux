# Group Research: group-000732-fca3089eb1b0

## Scope Summary
This group covers two binary gettext catalogs in Bash localization (`po/`): Russian and Slovak `.gmo` artifacts. Both were analyzed via binary metadata and local catalog extraction (`file`, `sha256`, `msgunfmt`) to document provenance, locale configuration, integration role, and maintenance risks.

## Group Observations
- Both files are compiled GNU message catalogs used at Bash runtime for i18n.
- `ru.gmo` is newer and larger (`bash 5.2-rc1`, 498 messages) than `sk.gmo` (`bash 4.2`, 429 messages).
- The Slovak catalog appears comparatively stale and may have lower coverage for newer Bash msgids.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bash/po/ru.gmo_research.md`
- `Docs/researches/sources/base-system/bash/po/sk.gmo_research.md`
