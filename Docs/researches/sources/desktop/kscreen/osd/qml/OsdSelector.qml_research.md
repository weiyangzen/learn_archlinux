# Research: sources/desktop/kscreen/osd/qml/OsdSelector.qml

Source group: `group-010820-dd882f98b6f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/osd/qml/OsdSelector.qml`

**Purpose**
- Defines the KScreen OSD action selector UI: a row of display-action buttons, an info heading, and optional “Configure” shortcut into System Settings.
- Centralizes keyboard/mouse/focus navigation and emits a single `clicked(actionId)` signal to parent logic.

**Important symbols / configuration**
- `kcmName: "kcm_kscreen"` and `kcmAllowed`: gates visibility of the configure button via `KAuthorized.authorizeControlModule(...)`.
- Public API:
  - `property string infoText`
  - `property var actions` (model for action buttons)
  - `signal clicked(int actionId)`
  - `function moveRight()`
- Internal component `OsdButton`:
  - Tracks selection through `current` (`index === actionRepeater.currentIndex`).
  - On select, sets `checked`, updates `root.infoText`, and requests focus.
  - Hover/focus syncs `actionRepeater.currentIndex`.
- Selection/navigation logic:
  - `wrappingAdd(count, current, delta, repeat)` handles left/right movement with optional non-wrap on autorepeat.
  - `Keys.onPressed` handles Enter/Return activate, arrows navigate, Escape emits `OsdAction.NoAction`.
  - `currentIndex === actionRepeater.count` is used as the “configure button” slot.
- Visual shell:
  - `KSvg.FrameSvgItem` shadow/background (`dialogs/background`, `solid/dialogs/background`) with padding derived from SVG margins.

**Dependencies**
- Qt Quick stack: `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`.
- KDE frameworks:
  - `org.kde.config` (`KAuthorized`)
  - `org.kde.kcmutils` (`KCMLauncher`)
  - `org.kde.ksvg` (framed background)
  - `org.kde.kirigami` (units, heading)
  - `org.kde.plasma.components` (buttons)
  - `org.kde.kscreen.osd` (`OsdAction` enum usage)

**Integration role**
- Consumes `root.actions` model entries with `action`, `label`, `iconName`.
- Emits action IDs upward, including `OsdAction.NoAction` for cancel/configure flows.
- Bridges OSD quick actions with deeper settings (`openSystemSettings(kcm_kscreen)`).

**Risks / edge cases**
- Enter key path uses `actionRepeater.itemAt(currentIndex).actionId`; if model is empty or index invalid, null access risk.
- “Configure slot” index exists logically even when `configureButton.visible` is false; down-navigation behavior can target that slot unless guarded.
- `wrappingAdd` assumes `delta >= -count`; current callers use ±1, but function contract is implicit.

**Study notes**
- Verify caller guarantees non-empty `actions` before showing/activating selector.
- Confirm `OsdAction.NoAction` semantics in controller (cancel vs post-configure close).
- Check whether hidden `configureButton` can still receive focus/index selection in practice across Qt/Plasma versions.

