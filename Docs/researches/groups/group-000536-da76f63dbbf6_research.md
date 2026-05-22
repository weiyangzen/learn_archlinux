# Group Research: group-000536-da76f63dbbf6 (Worker slot 17)

## Scope Summary
Group covers the `libmakepkg/reproducible` build+runtime pair for `SOURCE_DATE_EPOCH` handling:
- A Meson installer definition that turns templates into installed module scripts.
- A shell module that initializes/exports `SOURCE_DATE_EPOCH` and toggles reproducible-mode signaling when preconfigured.

## Cross-File Integration
- `meson.build` declares `source_date_epoch.sh.in` as an input and installs generated output under `datadir/makepkg/reproducible`.
- `source_date_epoch.sh.in` is the runtime behavior unit consumed by makepkg once installed.
- Build-time placeholder replacement (`@libmakepkgdir@`) links packaging config to runtime module path defaults.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/reproducible/meson.build_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/reproducible/source_date_epoch.sh.in_research.md`

## Noted Group Risks
- Reproducibility quality depends on external callers setting `SOURCE_DATE_EPOCH`; fallback behavior is functional but time-variant.
- Template/install chain correctness depends on `SCRIPT_EDITOR` and Meson config consistency.
