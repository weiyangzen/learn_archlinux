# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/mouse/index.docbook

Source group: `group-012370-bd8d9647b6a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/mouse/index.docbook`

### Purpose
Ukrainian DocBook documentation page for KDE Plasma System Settings “Mouse” module (`article id="mouse"`). It explains user-facing options for mouse/pointing-device behavior (mouse, trackball, touchpad, similar devices).

### Important symbols / configuration
- DocBook setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles: `% addindex "IGNORE"`, `% Ukrainian "INCLUDE"` (language switch point).
- Article metadata:
  - `<title>Мишка</title>`
  - `<date>6 квітня 2021 року</date>`
  - `<releaseinfo>Плазма 5.21</releaseinfo>`
  - Translator credit block (Ukrainian localization ownership).
- Key structured anchors/content:
  - `article id="mouse"`
  - `term id="peripherals-mouse-acceleration"` for pointer speed section.
- Documented options (UI labels):
  - Left-handed mode.
  - Emulate middle-click via left+right buttons.
  - Pointer speed.
  - Pointer acceleration mode (`Стандартне` vs `Немає`).
  - Invert scroll direction.
  - Note linking related setting in `help:/kcontrol/workspaceoptions/index.html`.

### Dependencies
- KDE DocBook DTD (`kdedbx45.dtd`) and KDE doc entity system (`&kde;`, author/mail entities, `&language;`).
- KDE help URI resolution (`help:/...`) for cross-module doc navigation.
- Plasma UI strings: this text must stay aligned with actual System Settings labels/behavior.

### Integration role
- Part of `po/uk/docs/...`: localized help content consumed by KDE Help/Documentation system.
- Connects the mouse KCM docs with workspace behavior docs via help-link note.
- Serves as translation-layer documentation, not executable logic.

### Risks
- **Version drift:** references Plasma 5.21 and a Plasma 5.13 note; could mismatch newer Plasma behavior/UI.
- **Terminology drift:** translated labels may diverge from current in-product Ukrainian strings.
- **Cross-link fragility:** `help:/kcontrol/workspaceoptions/index.html` may change path/module name over time.

### Study notes
- If auditing/updating, compare this file against:
  1. Current upstream English source doc for semantic changes.
  2. Current Plasma Mouse KCM UI labels/options.
  3. Validity of the `help:/` target module path.
- Preserve IDs/entities when editing to avoid breaking help indexing and cross-references.

