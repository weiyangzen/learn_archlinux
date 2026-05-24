# Research: sources/desktop/kwin/po/sl/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011159-99425612f22a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/sl/docs/kcontrol/kwinscreenedges/index.docbook`

**Purpose**
- Slovenian DocBook user documentation page for KWin’s **Screen Edges** settings module in KDE System Settings.
- Explains how users assign actions/effects to screen edges/corners and tune activation behavior.

**Important symbols / configuration**
- `<article id="kwinscreenedges" lang="&language;">`: binds this page to the `kwinscreenedges` doc id and language entity.
- DTD/entity setup:
  - KDE DocBook 4.5 variant doctype (`kdedbx45.dtd`).
  - `% Slovenian "INCLUDE"` toggles language include.
- Metadata:
  - `<date>30.01.2023</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`.
  - Translator credit present (`Mojca Rob`).
- Key UI terms documented (localized labels), including:
  - `Učinki na namizju` (Desktop Effects), `Vedenje oken` (Window Behavior), `Premikanje` (Movement tab),
  - Activation/re-activation delay options,
  - Fullscreen behavior toggle,
  - Edge desktop switching toggle.

**Dependencies**
- Depends on KDE documentation toolchain supporting this DocBook dialect and entities.
- Cross-doc link dependency via `help:/kcontrol/kwineffects/index.html`.
- Content depends on corresponding KDE/Plasma UI strings and feature availability (notably Plasma 5.27 context).

**Integration role**
- Part of localized (`po/sl`) KWin documentation set.
- Serves as user-facing guidance that connects Screen Edges settings with related modules (Desktop Effects, Window Behavior), improving discoverability across System Settings.

**Risks**
- **Version drift risk:** UI labels/features can change after Plasma 5.27, making instructions stale.
- **Localization consistency risk:** translated labels must match actual Slovenian UI strings to avoid user confusion.
- **Link fragility:** internal `help:/` target can break if doc paths/modules are renamed.

**Study notes**
- This is descriptive UX documentation, not executable config/code.
- Useful anchors for future diff/research:
  - edge/corner assignment behavior,
  - fullscreen suppression option,
  - activation timing semantics,
  - dependency on enabled desktop effects for menu entries.

