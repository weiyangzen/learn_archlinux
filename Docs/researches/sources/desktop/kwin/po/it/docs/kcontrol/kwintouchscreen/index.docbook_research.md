# Research: sources/desktop/kwin/po/it/docs/kcontrol/kwintouchscreen/index.docbook

Source group: `group-011055-b456ede34348`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/it/docs/kcontrol/kwintouchscreen/index.docbook`

### Purpose
Italian DocBook help page for KWin’s **Touchscreen Gestures** KCM (`kwintouchscreen`). It explains edge-swipe gesture assignment behavior in System Settings and how available actions depend on enabled desktop effects.

### Important symbols / configuration
- Document type and localization setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggle: `<!ENTITY % Italian "INCLUDE">`
  - Root: `<article id="kwintouchscreen" lang="&language;">`
- Metadata:
  - `<title>Gesti dello schermo tattile</title>`
  - `<date>10/04/2021</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Translator credit (`Paolo Zamponi`)
- Cross-module link:
  - `<ulink url="help:/kcontrol/kwineffects/index.html">` to Desktop Effects docs.

### Dependencies
- KDE DocBook toolchain / DTD (`kdedbx45.dtd`).
- Shared doc entities (`&Mike.McBride;`, `&language;`) resolved by KDE documentation build system.
- Help-center URL scheme (`help:/...`) requiring installed matching docs.

### Integration role
- User-facing localized documentation for the touchscreen-gesture settings page in KDE System Settings.
- Connects gesture assignment UI semantics (blue vs gray squares, context menu actions) with effect availability from the **Desktop Effects** module.

### Risks / maintenance concerns
- **Version drift risk**: text tied to Plasma 5.20; UI behavior or labels may have changed in newer Plasma.
- **Link integrity risk**: `help:/kcontrol/kwineffects/index.html` must stay valid after doc path reorganizations.
- **Localization consistency**: translated module/category labels must match current Italian UI strings to avoid confusion.

### Study notes
- This file is documentation-only (no executable logic).
- Useful for mapping KCM UX expectations and inter-module dependency (touch gestures depend on enabled window-management effects).
- If auditing behavior changes, compare this doc with current KWin gesture KCM and `kwineffects` docs for parity.

