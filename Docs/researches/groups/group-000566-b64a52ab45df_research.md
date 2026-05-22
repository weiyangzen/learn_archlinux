# Group Research: `group-000566-b64a52ab45df`

## Group Summary
This group covers three locale PO catalogs under pacman (`uk`, `zh_CN`, `zh_TW`). All files are readable UTF-8 gettext resources used for pacman CLI internationalization.

Key outcome:
- `zh_CN.po` and `zh_TW.po` are fully translated against the current template set (`359 translated`, `0 untranslated`).
- `uk.po` has translation debt (`344 translated`, `15 untranslated`), concentrated in newer sandbox/sysroot/conflict-related entries.

## Cross-File Integration Notes
- All three catalogs map to the same message-ID space from pacman core modules and helper binaries.
- Locale correctness directly affects transactional safety prompts and operator clarity.
- Shared maintenance risk: metadata fields (`PO-Revision-Date`) appear old relative to recent `POT-Creation-Date` and should not be treated as authoritative freshness indicators.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/uk.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/zh_CN.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/zh_TW.po_research.md`
