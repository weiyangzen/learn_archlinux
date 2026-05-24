# Research: sources/desktop/plasma-workspace/po/es/docs/kcontrol/fontinst/index.docbook

Source group: `group-012782-6968d3de9a95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/es/docs/kcontrol/fontinst/index.docbook`

**Purpose**
- Spanish DocBook user manual for KDE Plasma Font Management KCM (`fontinst`).
- Explains end-user workflows: install/uninstall fonts, grouping, enable/disable, filtering, duplicate cleanup, preview, and “Get New Fonts”.

**Important symbols / configuration**
- Root metadata: `<article id="fontinst" lang="&language;">`, `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
- DTD/entity setup:
  - KDE DocBook variant `kdedbx45.dtd`.
  - `% Spanish "INCLUDE"` toggles language include path.
- Key section IDs used for anchors/help navigation:
  - `kcm_fontinst`, `font-groups`, `font-hiding`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`.
- UI strings encoded as `guibutton`/`guilabel` (e.g., `Instalar desde archivo...`, `Buscar duplicados...`, `Obtener novedades`).

**Dependencies**
- KDE documentation toolchain for DocBook 4.5-based variant.
- KDE help integration via `help:/kfontviewer/index.html` and reference to `&kfontview;`.
- Functional behavior described depends on Fontconfig (explicitly referenced for duplicate/matching behavior).
- Embedded image asset reference: `edit-delete.png`.

**Integration role**
- Localized documentation artifact under Plasma Workspace Spanish docs path (`po/es/...`), paired with the Font Installer KCM.
- Serves as UX/help contract for how the module should behave in System Settings.

**Risks / maintenance concerns**
- Version staleness: tied to Plasma 5.20; UI/actions may drift in newer Plasma releases.
- Translation drift risk if upstream English doc changed and this file was not synced.
- Small text quality issues can mislead users (example typo-like phrase: “Tipos del letra del sistema”).
- Help links/assets may break if paths or component names change.

**Study notes**
- Treat this as behavior documentation, not implementation logic.
- For source research, map each section ID to corresponding KCM UI controls/actions.
- Verify whether documented admin-privilege requirements and duplicate-handling flow still match current code/UI.


