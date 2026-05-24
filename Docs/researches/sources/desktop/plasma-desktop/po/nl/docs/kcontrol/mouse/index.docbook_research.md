# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/mouse/index.docbook

Source group: `group-012172-54f9b653aeeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/mouse/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook help page for the KDE Plasma mouse/pointer settings module in `System Settings`.
- Explains end-user behavior of pointer-device options (mouse/trackball/touchpad-like devices), not implementation logic.

**Important symbols / configuration**
- DocBook setup:
  - `<!DOCTYPE article ... kdedbx45.dtd>` (KDE DocBook 4.5 variant)
  - Entities: `% Dutch "INCLUDE"` and `% addindex "IGNORE"`.
- Article metadata:
  - `<article id="mouse" lang="&language;">`
  - `<date>2021-04-06</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
- Key UI labels documented:
  - `Linkshandige muis` (swap left/right primary buttons)
  - `Linker en rechter knoppen indrukken voor middelste muisklik` (middle-click emulation)
  - `Snelheid van aanwijzer` (pointer speed)
  - `Aanwijzerversnelling` with `Standaard` vs `Geen`
  - `Schuiven: schuifrichting omdraaien` (reverse scroll direction)
- Cross-module note:
  - Link to workspace behavior via `help:/kcontrol/workspaceoptions/index.html` (single vs double click file opening).

**Dependencies**
- KDE documentation toolchain and entity catalog (e.g., `&systemsettings;`, `&plasma;`, author entities, `&MMB;`, `&language;`).
- KDE help URL scheme (`help:/...`) and module doc indexing.
- Upstream/source-language docs for translation alignment.

**Integration role**
- Part of localized Plasma documentation tree under `po/nl/docs/...`.
- Likely rendered in KDE Help Center / in-app help for the Mouse KCM, complementing runtime UI with explanatory text.

**Risks / maintenance concerns**
- Version drift: text references Plasma 5.21 metadata and a note mentioning Plasma 5.13; may be stale relative to newer Plasma behavior/UI.
- Localization drift: translated labels may diverge from actual UI strings, reducing discoverability.
- Internal help link fragility if module IDs/paths change.

**Study notes**
- Treat this as UX-facing reference content; no executable behavior here.
- For research continuity, compare with current English source and current Mouse/Workspace KCM labels to detect outdated options or renamed controls.
- Validate whether the `workspaceoptions` help target still resolves in current docs.

