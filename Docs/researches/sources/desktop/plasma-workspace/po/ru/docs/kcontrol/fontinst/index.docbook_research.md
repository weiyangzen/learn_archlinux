# Research: sources/desktop/plasma-workspace/po/ru/docs/kcontrol/fontinst/index.docbook

Source group: `group-012982-d332047f6bd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/fontinst/index.docbook`

### Purpose
Russian DocBook documentation page for Plasma System Settings font management module (`kcm_fontinst`). It describes end-user workflows: grouping, enabling/disabling, installing/removing fonts, filtering, duplicate detection, and preview behavior.

### Important symbols / configuration
- Doc identity and localization:
  - `<article id="fontinst" lang="&language;">`
  - DTD/entity setup includes `Russian` entity and KDE DocBook variant.
- Version metadata:
  - `<date>9 апреля 2021 г.</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Major section IDs that act as stable anchors:
  - `kcm_fontinst`, `font-groups`, `font-hiding`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`.
- UI strings and actions documented:
  - Install from file, delete button (`edit-delete.png`), activate/deactivate, print, refresh, open in font viewer.
- External/help linkage:
  - `help:/kfontviewer/index.html` for font viewer help.
- Filesystem/config concept explicitly referenced:
  - `FontConfig` behavior and example path `/usr/local/share/fonts`.

### Dependencies
- KDE DocBook toolchain (`kdedbx45.dtd`, entity expansion).
- Plasma docs infrastructure and translation pipeline (`po/ru/...` placement implies localized doc source).
- Runtime concepts from Plasma/font stack:
  - KCM font installer UI
  - `fontconfig`
  - `kfontview` / font viewer integration
  - New-stuff online font download flow (“Загрузить новые шрифты...”)

### Integration role
- User-facing documentation for Russian locale in Plasma Workspace docs.
- Bridges UI controls to expected behavior (permissions for system fonts, drag/drop between groups, duplicate cleanup).
- Provides contextual help consistency with KCM actions and related tools (Font Viewer).

### Risks / maintenance concerns
- Staleness risk: metadata ties content to Plasma 5.20; UI labels/flows may drift in newer Plasma.
- Localization drift: translated labels must exactly match current UI strings to avoid user confusion.
- Technical accuracy risk around `fontconfig` duplicate handling if backend behavior changes.
- Link/asset fragility:
  - `help:/kfontviewer/index.html` target may move.
  - `edit-delete.png` asset path must remain valid.

### Study notes
- Treat this file as documentation, not executable logic.
- Section IDs are key for cross-references and help navigation; preserve when editing.
- When auditing updates, compare against upstream English doc for semantic parity before translating UI-term changes.
- Prioritize verification of admin-permission wording and online-download behavior, since these are frequent UX change points.

