# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/kcm_recentFiles/index.docbook

Source group: `group-012165-44835c3ca300`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/kcm_recentFiles/index.docbook`

### Purpose
Dutch (`nl`) DocBook localization for the Plasma System Settings module **Recent Files** (`kcm_recentFiles`). It documents user-facing behavior for retaining and clearing recent-file/activity history.

### Important Symbols / Configuration
- `<article id="kcm_recentFiles" lang="&language;">`: identifies the KCM doc unit; language resolved via entities.
- DTD/entity setup:
  - KDE DocBook variant DTD: `kdedbx45.dtd`
  - `% Dutch "INCLUDE"` toggles language-specific entity inclusion.
- Metadata:
  - `<date>2023-11-30</date>`, `<releaseinfo>Plasma 6.0</releaseinfo>`
- Documented options (UI strings):
  - History retention window (`Geschiedenis te behouden`)
  - Clear-history menu (`Geschiedenis wissen`) with time-range actions:
    - last hour / last two hours / one day / all
  - Per-application tracking modes:
    - all applications
    - do not remember
    - only specific applications
  - Blacklist behavior toggle:
    - disable tracking for apps not listed.

### Dependencies
- KDE documentation toolchain (DocBook XML 4.5-based KDE variant).
- Shared entity definitions/macros (e.g., `&plasma;`, `&Freek.de.Kruijf;`, `&language;`), likely from KDE localization/common docs infrastructure.
- Plasma desktop KCM behavior must match these translated strings/concepts.

### Integration Role
- Serves as localized help content for KCM Recent Files in Plasma 6.
- Bridges core feature semantics (history retention + per-app policy + blacklist mode) to Dutch-speaking users.
- Part of translation/docs packaging; not runtime logic, but affects UX clarity and support quality.

### Risks
- **Translation drift** vs current UI labels or behavior (especially menu item wording and blacklist toggle semantics).
- **Terminology ambiguity** in Dutch could mislead privacy expectations (“vergeten”, “volgen”, blacklist phrasing).
- **Version mismatch**: tagged Plasma 6.0; future UI changes may invalidate steps/options.
- Entity/macro dependency failures can break doc build if shared localization entities change.

### Study Notes
- Validate this file against current KCM UI text and option set in Plasma 6.x.
- Cross-check with source English doc for semantic parity, especially per-app mode toggling behavior.
- If researching privacy/data-retention flows, pair this with KCM backend implementation and related config keys to map documented options to actual storage/cleanup behavior.

