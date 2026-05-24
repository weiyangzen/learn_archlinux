# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/mouse/index.docbook

Source group: `group-012121-9baa5cf32108`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/mouse/index.docbook`

### Purpose
Italian DocBook help page for KDE Plasma System Settings mouse module (`Mouse`), documenting pointer-device behavior and user-facing options for Plasma 5.21.

### Important symbols and configuration
- Root: `<article id="mouse" lang="&language;">` with KDE DocBook 4.5-based DTD (`dtd/kdedbx45.dtd`).
- Localization switch: internal entity block sets `% Italian "INCLUDE"` (language selection handled via entity mechanism).
- Metadata:
  - `<date>2021-04-06</date>`
  - `<releaseinfo>Plasma 5.21</releaseinfo>`
  - Translator credit (`Samuele Kaplun`).
- Key UI option labels documented:
  - `Generale`
  - `Modalità mancino`
  - `Premi i pulsanti sinistro e destro per il clic centrale`
  - `Velocità del puntatore` (anchor: `term id="peripherals-mouse-acceleration"`)
  - `Accelerazione del Puntatore` (`Standard` vs `Nessuno`)
  - `Scorrimento: inverti la direzione di scorrimento`
- Cross-module navigation note links to `help:/kcontrol/workspaceoptions/index.html` for single vs double click behavior.

### Dependencies
- KDE documentation toolchain expecting the KDE DocBook DTD and entity set (author/mail/system entities like `&Mike.McBride;`, `&systemsettings;`, `&MMB;`, `&plasma;`).
- Help-center URL scheme (`help:/...`) for intra-doc navigation.

### Integration role
- Serves as localized end-user documentation paired with the mouse KCM (System Settings module).
- Bridges UI controls and behavior expectations for multiple pointing devices (mouse/trackball/touchpad-like hardware).
- Includes compatibility/history note indicating a setting moved to another module, reducing user confusion across KCM boundaries.

### Risks and maintenance concerns
- Terminology drift risk if KCM labels change in UI but translation/document text is not updated.
- Version staleness risk: note references Plasma 5.13 while document release is 5.21; future Plasma versions may further relocate settings.
- Entity/DTD coupling risk: missing or changed entity definitions can break rendering/build of docs.

### Study notes
- This file is descriptive, not executable config; “symbols” are primarily DocBook IDs/entities and GUI label strings.
- `id="peripherals-mouse-acceleration"` is likely used for deep-linking/anchors in generated help.
- Good candidate for consistency checks against current KCM UI strings and other locale variants.

