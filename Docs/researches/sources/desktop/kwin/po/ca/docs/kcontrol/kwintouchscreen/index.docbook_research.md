# Research: sources/desktop/kwin/po/ca/docs/kcontrol/kwintouchscreen/index.docbook

Source group: `group-010970-55fd638d4460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ca/docs/kcontrol/kwintouchscreen/index.docbook`

### Purpose
Catalan DocBook help page for KWin’s **Touchscreen Gestures** KCM. It explains edge-swipe gesture mapping and how users assign desktop effects per screen edge.

### Important symbols / configuration
- `<article id="kwintouchscreen" ...>`: identifies this help article.
- Metadata:
  - `<title>`: “Gestos de pantalla tàctil”
  - `<date>`: `10 d'abril de 2021`
  - `<releaseinfo>`: `Plasma 5.20`
- DTD and localization entities:
  - `kdedbx45.dtd` (KDE DocBook variant)
  - `% Catalan "INCLUDE"` language switch in internal subset.
- Cross-reference:
  - `<ulink url="help:/kcontrol/kwineffects/index.html">` points to KWin desktop effects docs.

### Dependencies
- KDE DocBook toolchain (DTD/entity resolution).
- KDE help URI handling (`help:/...`) for inter-page navigation.
- Upstream KWin/KCM behavior and available effects list (described as dependent on Desktop Effects configuration).

### Integration role
- User-facing documentation tied to System Settings module for touchscreen gestures.
- Bridges two KCMs conceptually:
  - gesture edge assignment UI
  - Desktop Effects enablement under Workspace/Window Management.

### Risks / maintenance concerns
- **Staleness risk**: references Plasma `5.20`; UI labels/categories may drift in newer Plasma versions.
- **Link fragility**: `help:/kcontrol/kwineffects/index.html` must remain valid after doc reorganization.
- **Terminology drift**: localized Catalan labels must stay aligned with current translated UI strings.

### Study notes
- Behavior model documented: blue square = effect assigned, gray = none.
- Context-menu options are documented as conditional on enabled desktop effects; this is an important functional dependency for troubleshooting “missing options” reports.

