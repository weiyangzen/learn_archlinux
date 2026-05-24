# Research: sources/desktop/plasma-desktop/po/tr/docs/kfontview/index.docbook

Source group: `group-012352-e677f451f577`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/kfontview/index.docbook`

### Purpose
Turkish DocBook user documentation for `kfontview` (Font Viewer) in Plasma 5.12. It explains supported font formats, preview modes, install flow, and relation to System Settings font management.

### Important symbols / configuration
- DocBook setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` (KDE DocBook variant)
  - Entities toggled: `% addindex "IGNORE"`, `% Turkish "INCLUDE"`
- Root metadata:
  - `<article id="kfontview" lang="&language;">`
  - `<date>2018-03-31</date>`, `<releaseinfo>Plasma 5.12</releaseinfo>`
- KDE entity usage throughout (`&kfontview;`, `&systemsettings;`, `&TrueType;`, etc.) indicates reliance on shared KDE doc entity catalogs.
- Embedded screenshot reference: `kfontview.png`.

### Dependencies
- KDE documentation toolchain (DocBook XML + KDE DTD/entities).
- Localized entity definitions for Turkish and shared KDE substitution entities.
- Linked modules/apps:
  - System Settings font module (`help:/kcontrol/fontinst/index.html`)
  - `ark` for archive handling in the workflow description.
- Image asset dependency: `kfontview.png`.

### Integration role
- Locale-specific end-user docs under `po/tr/docs`.
- Acts as translated documentation surface for Font Viewer behavior and UI labels (`Standart Önizleme`, `Tüm Karakterler`, `Unicode Bloku`, `Kur`, etc.).
- Supports discoverability of Font Viewer both standalone and via Font Management module.

### Risks / quality concerns
- Content age: explicitly tied to Plasma 5.12 (2018), likely drift vs current UI/behavior.
- Stale-path risk: `help:/kcontrol/fontinst/index.html` and historical references may no longer match current module routing.
- Translation quality/consistency issues visible:
  - Minor grammar/typos (e.g., “kurman için”, “kaldırabilr”).
  - Extension formatting inconsistency (`otf` shown without leading dot).
- Commented `FIXME still valid?` block signals known uncertainty about obsolete instructions.

### Study notes
- This file is documentation-only (no runtime logic), but still operationally important for localized UX accuracy.
- For broader research, compare with the source-language `kfontview` doc to detect translation drift and removed/added preview modes.
- Validate screenshot freshness and whether listed preview/tooltips (`UCS-4`, `UTF-16`, `UTF-8`, XML decimal entity) still match current UI.

