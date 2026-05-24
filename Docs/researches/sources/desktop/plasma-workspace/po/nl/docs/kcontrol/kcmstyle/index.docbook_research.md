# Research: sources/desktop/plasma-workspace/po/nl/docs/kcontrol/kcmstyle/index.docbook

Source group: `group-012924-73b2148b2f5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/nl/docs/kcontrol/kcmstyle/index.docbook`

### Purpose
Dutch DocBook user documentation for KDE Plasma’s **Application Style** KCM (`kcmstyle`). It explains what widget style settings do, where to find related settings, and the behavior of key UI options.

### Important symbols / configuration
- DocBook scaffold:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - language/entity setup via `% Dutch "INCLUDE"` and `lang="&language;"`
- Article metadata:
  - `id="kcmstyle"`, title “Stijl van toepassing”
  - `date` = `2021-04-09`, `releaseinfo` = `Plasma 5.20`
  - keyword set for KDE/System Settings/style/widgets
- KDE entity usage: `&plasma;`, `&kde;`, author entities.
- Cross-link:
  - Color settings via `help:/kcontrol/colors/index.html`
- Documented UI controls and options:
  - Style picker grid (`Stijl van toepassing`)
  - `Stijl configureren...`
  - `Pictogrammen en werkbalken configureren`
  - Toolbar/icon visibility options:
    - Icons on buttons
    - Icons in menus
    - Main/secondary toolbar label mode (`Geen`, `Alleen tekst`, `Naast pictogrammen`, `Onder pictogrammen`)
  - GTK integration button:
    - `Toepassingstijl GNOME/GTK...`
    - install GTK theme / fetch new GTK styles

### Dependencies
- KDE DocBook toolchain and DTD (`kdedbx45.dtd`)
- KDE docs entity definitions for substituted tokens (`&plasma;`, `&kde;`, author/email entities)
- Help system URI resolution for `help:/...` links
- Runtime UI labels staying aligned with actual KCM strings/features

### Integration role
Part of the localized (`po/nl`) Plasma Workspace docs set; likely surfaced in KDE Help/Info Center and packaged docs for System Settings module help. It maps UI controls to user-facing explanations for Dutch users.

### Risks
- **Version drift**: content tied to Plasma `5.20`; UI/options may have changed in newer Plasma.
- **String drift**: translated labels may no longer match exact UI text, reducing discoverability.
- **Link fragility**: `help:/kcontrol/colors/index.html` depends on help index/path stability.
- **Entity/build fragility**: missing/changed entity definitions can break doc generation.

### Study notes
- Compare with current upstream English `kcmstyle` DocBook to spot outdated sections.
- Validate each mentioned control against current KCM UI (especially GTK integration and toolbar-label options).
- If updating, keep semantic markup (`guilabel`, `guibutton`, `tip`, `note`) intact to preserve help rendering quality.

