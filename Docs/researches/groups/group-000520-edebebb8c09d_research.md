# Group Research: group-000520-edebebb8c09d

## Scope summary
This group covers seven GNU gettext `.po` locale catalogs under `sources/arch-packaging/pacman/lib/libalpm/po/` for `libalpm` (pacman backend localization).

Shared characteristics observed across all files:
- Same upstream template date: `POT-Creation-Date: 2025-11-01 17:34+1000`.
- No pluralized msgid entries currently present (`msgid_plural=0` in all seven files).
- No obsolete (`#~`) entries.
- Source references span 19 `libalpm` C modules, including newer sandbox (`sandbox_fs.c`, `sandbox_syscalls.c`) and download-user paths in `util.c`.

Coverage snapshot (`msgfmt --statistics`):
- `eu`: 157 translated, 4 fuzzy, 73 untranslated.
- `eu_ES`: 155 translated, 4 fuzzy, 75 untranslated.
- `fi`: 156 translated, 4 fuzzy, 74 untranslated.
- `fr`: 204 translated, 0 fuzzy, 30 untranslated.
- `gl`: 204 translated, 0 fuzzy, 30 untranslated.
- `hi`: 201 translated, 0 fuzzy, 33 untranslated.
- `hr`: 164 translated, 2 fuzzy, 68 untranslated.

Cross-file maintenance notes:
- `eu` and `eu_ES` are near-duplicates with minor drift (including two additional untranslated core messages in `eu_ES`).
- Highest quality in this group: `fr`, `gl`, `hi` (no fuzzy entries).
- Common missing frontier across most locales: Landlock/seccomp sandbox strings and tail `util.c` download-user temporary directory ownership/creation diagnostics.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/eu.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/eu_ES.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/fi.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/fr.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/gl.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/hi.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/hr.po_research.md`
