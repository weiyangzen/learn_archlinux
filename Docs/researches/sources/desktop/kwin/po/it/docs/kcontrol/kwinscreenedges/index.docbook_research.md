# Research: sources/desktop/kwin/po/it/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011053-0e2f88847343`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/it/docs/kcontrol/kwinscreenedges/index.docbook`

### Purpose
Italian DocBook user documentation for KDE Plasma/KWin **Screen Edges** settings (`Bordi dello schermo`). It explains how users assign actions/effects to screen edges/corners and tune activation behavior.

### Important symbols / configuration surfaced
- Doc metadata:
  - `<article id="kwinscreenedges" ...>`
  - `<date>30/01/2023</date>`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
- Localization controls:
  - DocBook entity block with `% Italian "INCLUDE"` and `lang="&language;"`
  - Translator credits in `<othercredit role="translator">`
- User-facing options described:
  - Edge/corner action assignment via context menu (blue vs gray square state)
  - Dependency on enabled items from **Effetti del desktop** / **Gestione delle finestre**
  - Effects like **Presenta le finestre** for desktop switching behavior
  - Window snapping/tiling-related options:
    - `Massimizza: Finestre trascinate al bordo superiore`
    - `Adatta: Finestre trascinate al bordo destro o sinistro`
    - `Innesca adattamento di un quarto`
  - `Mantieni attivo quando le finestre sono a schermo intero`
  - `Cambia desktop sul bordo`
  - `Ritardo di attivazione`
  - `Ritardo riattivazione`

### Dependencies and cross-references
- DocBook DTD: `dtd/kdedbx45.dtd` (KDE DocBook variant).
- Internal help link:
  - `help:/kcontrol/kwineffects/index.html` (desktop effects module).
- Conceptual dependency on related settings modules:
  - Desktop Effects
  - Window Behavior (Movimento tab, snapping zones)

### Integration role in repository
- Lives under `po/it/...`: this is a **localized documentation source** (Italian), not executable code.
- Supports KDE System Settings help content for KWin screen edge behavior.
- Acts as a bridge between UI controls and user mental model (edge actions, delays, fullscreen behavior).

### Risks / maintenance concerns
- Translation drift risk versus upstream English/source docs, especially with evolving Plasma UI labels.
- Version pin (`Plasma 5.27`) may become stale as options/wording change in newer Plasma releases.
- Internal `help:/` target or module naming changes could silently break navigability in help viewers.
- UI-string exactness matters; mismatches can confuse users when labels differ from runtime UI.

### Study notes
- Treat this file as **behavioral product documentation** for screen-edge interaction policy.
- For future research, compare with:
  - upstream/base-language doc for parity,
  - current Plasma UI text for terminology consistency,
  - neighboring locale files to detect structural vs translation-only changes.

