# Group Research: group-000521-18dcf7fda402

## Scope Summary
This group covers seven gettext localization artifacts for `pacman`'s `libalpm` under `sources/arch-packaging/pacman/lib/libalpm/po`: six language catalogs (`hu`, `id`, `it`, `ja`, `kk`, `ko`) plus the base template `libalpm.pot`.

## Cross-File Findings
- All files are text gettext catalogs/templates and were readable locally.
- Shared integration pattern: locale files map msgids from `libalpm.pot` to translated msgstr values and are compiled into `.mo` for runtime localization.
- Shared dependency surface: message emitters are concentrated in `lib/libalpm/error.c`, with additional heavy usage from `util.c`, `hook.c`, `signing.c`, `add.c`, `dload.c`, and `sync.c`.
- Format-string risk is systemic (`c-format` on nearly all entries), so placeholder compatibility checks are critical across all locales.
- Translation completeness differs materially:
  - High: `hu`, `it`
  - Medium-high: `ko`
  - Partial: `ja`
  - Lower: `id`, `kk`

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/hu.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/id.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/it.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/ja.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/kk.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/ko.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/libalpm.pot_research.md`
