# Research: sources/desktop/plasma-workspace/po/pt/docs/kcontrol/fontinst/index.docbook

Source group: `group-012947-e2951d1e6bdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt/docs/kcontrol/fontinst/index.docbook`

### Purpose
Portuguese (`pt`) DocBook user documentation for KDE Plasma’s Font Installer KCM (`fontinst`). It explains end-user operations: listing fonts, grouping, enabling/disabling, filtering, installing/removing, previewing, finding duplicates, and fetching new fonts.

### Important symbols / configuration
- DocBook metadata:
  - `article id="fontinst"` and localized title `Gestão de Tipos de Letra`.
  - Language entity toggle via DTD section (`<!ENTITY % Portuguese "INCLUDE">`) and `lang="&language;"`.
  - Release stamp: `Plasma 5.3`, date `2015-04-08`.
- Section IDs define anchor structure used by KDE help navigation:
  - `kcm_fontinst`, `font-groups`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`, etc.
- UI labels and actions documented for translation consistency:
  - `Adicionar...`, `Apagar...`, `Activar`, `Desactivar`, `Imprimir`, `Recarregar`.
- External/help links:
  - `help:/kfontviewer/index.html` (internal KDE help URI).
  - Mentions `kde-look.org` as remote source for new fonts.

### Dependencies
- KDE DocBook toolchain (`kdedbx45.dtd`) and KDE entity system (`&RMB;`, author entities).
- Plasma Font Management module UI behavior (KCM) and related components:
  - Font backend behavior references FontConfig.
  - Viewer integration via `kfontviewer` help target.
- Translation/localization pipeline under `po/pt`.

### Integration role
This file is part of localized end-user docs shipped with plasma-workspace. It maps UI/feature behavior to Portuguese help content and likely appears in KDE Help Center/System Settings documentation for Font Management.

### Risks / maintenance concerns
- Staleness risk: metadata says Plasma 5.3 (2015); UI strings/features may have drifted.
- Terminology drift risk: references to `kde-look.org` may be outdated vs current KDE Store branding/URLs.
- Cross-link fragility: `help:/kfontviewer/index.html` depends on target doc presence/ID stability.
- Behavioral mismatch risk if backend/font workflows changed (duplicate detection, permissions flow, filter categories).

### Study notes
- Useful as a feature inventory for `fontinst` capabilities and expected UX flows.
- Section IDs provide a checklist for verifying parity between current UI and docs.
- Good source for localization QA: confirm translated labels still match current Portuguese UI strings.

