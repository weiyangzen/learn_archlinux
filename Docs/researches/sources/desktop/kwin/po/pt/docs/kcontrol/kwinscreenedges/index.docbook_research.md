# Research: sources/desktop/kwin/po/pt/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011113-834912103087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pt/docs/kcontrol/kwinscreenedges/index.docbook`

### Purpose
Portuguese DocBook help page for KWin’s **Screen Edges** settings module (“Extremos do Ecrã”). It explains how users bind actions/effects to screen corners/edges and tune related behavior (activation delay, reactivation delay, window placement/snap behavior, multi-screen edge switching).

### Important symbols / configuration
- Document type and language setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles:
    - `<!ENTITY % addindex "IGNORE">`
    - `<!ENTITY % Portuguese "INCLUDE">` (language-selection switch)
- Root metadata:
  - `<article id="kwinscreenedges" lang="&language;">`
  - `<date>2015-07-14</date>`
  - `<releaseinfo>Plasma 5.3</releaseinfo>`
- Cross-module linkage:
  - `<ulink url="help:/kcontrol/kwineffects/index.html">` to Screen Effects docs.
- UI terms documented in PT:
  - “Gestão de Janelas”, “Outras Definições”, “Atraso da activação”, “Atraso de reactivação”, etc.

### Dependencies
- KDE DocBook toolchain and KDE-specific DTD/entity definitions (`kdedbx45.dtd`, shared entities like `&Mike.McBride;`, `&language;`, `&eg;`).
- KHelpCenter-style `help:/` URI resolution for intra-doc navigation.
- Semantic dependency on actual KWin/KCM features and labels exposed by Plasma.

### Integration role
- Serves as localized end-user documentation in the KWin `po/pt` tree.
- Connects the Screen Edges KCM to related configuration areas (notably **Screen Effects** and **Window Management**), helping users discover prerequisite effect enablement.
- Part of translation layer ensuring PT users see consistent guidance inside KDE help systems.

### Risks
- **Version drift**: Content is tagged Plasma 5.3 (2015); behavior/UI labels may diverge in newer Plasma/KWin versions.
- **Terminology mismatch**: If UI strings changed, help text may no longer map exactly to current controls.
- **Cross-link fragility**: `help:/kcontrol/kwineffects/index.html` assumes stable help paths.
- Minor textual issue: phrase “lado da janela” likely intended as screen side context; may confuse readers if untranslated wording is imprecise.

### Study notes
- This file is documentation-only (no runtime logic), but it encodes feature relationships that are useful for architecture mapping:
  - Screen-edge triggers depend on enabled effects.
  - Edge actions interact with window management and multi-monitor behavior.
- For research continuity, compare with:
  - source-language counterpart of `kwinscreenedges/index.docbook`
  - current Plasma docs/UI labels to identify stale or renamed options.

