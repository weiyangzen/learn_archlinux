# Group Research: group-000524-51a59c27acfb

## Scope Summary
This group covers three gettext locale catalogs under `sources/arch-packaging/pacman/lib/libalpm/po/` for pacman `libalpm`: Ukrainian (`uk`), Simplified Chinese (`zh_CN`), and Traditional Chinese (`zh_TW`).

Common findings across the group:
- All three files are UTF-8 gettext catalogs and structurally aligned (235 `msgid` + 235 `msgstr`, no fuzzy flags).
- All pass `msgfmt --check-format`, indicating placeholder-format compatibility.
- All include modern libalpm hardening/error domains (Landlock/seccomp/sandbox), not only legacy package messages.
- Translation completeness differs meaningfully by locale:
  - `uk`: significant untranslated tail in newer diagnostics.
  - `zh_CN`: mostly complete with two untranslated disk/mount entries.
  - `zh_TW`: complete (`msgstr` coverage full).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/uk.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/zh_CN.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/zh_TW.po_research.md`

## Manifest Compliance
Manifest order processed:
1. `sources/arch-packaging/pacman/lib/libalpm/po/uk.po`
2. `sources/arch-packaging/pacman/lib/libalpm/po/zh_CN.po`
3. `sources/arch-packaging/pacman/lib/libalpm/po/zh_TW.po`

One research doc was produced per source file, plus this group trace file.
