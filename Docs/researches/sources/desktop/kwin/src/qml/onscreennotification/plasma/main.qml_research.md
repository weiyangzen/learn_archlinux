# Research: sources/desktop/kwin/src/qml/onscreennotification/plasma/main.qml

Source group: `group-011436-7d39d83fd89d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/qml/onscreennotification/plasma/main.qml`

### Purpose
Defines a Plasma-styled on-screen display (OSD) dialog in QML for KWin, showing a transient notification with optional icon and message text.

### Important symbols / configuration
- `PlasmaCore.Dialog` root:
  - `location: PlasmaCore.Types.Floating` (floating placement behavior)
  - `visible: osd.visible` (driven by external `osd` object)
  - `flags: Qt.FramelessWindowHint` (borderless)
  - `type: PlasmaCore.Dialog.OnScreenDisplay` (OSD semantic type)
  - `outputOnly: true` (display-only surface behavior)
- `mainItem: RowLayout` with `Kirigami.Units.smallSpacing`.
- `Kirigami.Icon`:
  - medium icon size via `Kirigami.Units.iconSizes.medium`
  - `source: osd.iconName`
  - hidden when `osd.iconName === ""`
- `PlasmaComponents3.Label`:
  - `text: osd.message`

### Dependencies
- Qt modules: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Window`
- KDE UI modules: `org.kde.plasma.core`, `org.kde.kirigami`, `org.kde.plasma.components`
- Runtime context dependency: an injected `osd` object exposing at least `visible`, `iconName`, `message`.

### Integration role
Acts as the presentation layer for KWin OSD notifications in Plasma theme/style. It binds directly to externally managed OSD state and renders it without local business logic.

### Risks / constraints
- Hard dependency on `osd` context properties; missing/mismatched context will break rendering/bindings.
- Very minimal layout logic: long messages, localization expansion, or accessibility styling are not handled here explicitly.
- No explicit animation/timing behavior in this file; lifecycle likely controlled elsewhere.

### Study notes
- This file is intentionally thin: it is a declarative view, not the state owner.
- To understand behavior fully, trace where `osd` is created/injected and how visibility/message timing is managed in surrounding KWin code.

