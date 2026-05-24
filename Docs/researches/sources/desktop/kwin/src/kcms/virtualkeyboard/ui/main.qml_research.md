# Research: sources/desktop/kwin/src/kcms/virtualkeyboard/ui/main.qml

Source group: `group-011280-4ed02831fa53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/ui/main.qml`

### Purpose
QML UI for KWin’s Virtual Keyboard KCM page, built as a grid-style settings view. It provides:
1. A visibility mode selector (`Never` / `Touch+Tablet` / `Touch+Tablet+Mouse`).
2. A selectable grid of installed input methods, with single-click select and double-click save.

### Important Symbols / Configuration
- `KCM.GridViewKCM` (`id: root`): Container for a KCM page with actions + grid view.
- `actions`: Adds a top-row control with:
  - `QQC2.ComboBox` (`id: visibilityComboBox`)
  - `model` entries mapping user labels to `KWinVirtualKeyboard.VirtualKeyboardMode` enum values.
- `currentIndex: kcm.mode` and `onActivated: kcm.mode = currentIndex`:
  - Assumes `kcm.mode` aligns with combo index ordering.
- `KCM.SettingHighlighter`:
  - `highlight: kcm.mode !== ...TouchOnly` marks non-default mode as changed/special.
- `view.model: kcm.model`
- `view.currentIndex: kcm.model.inputMethodIndex(kcm.settings.inputMethod)`
  - Keeps grid selection synced with persisted `InputMethod`.
- `KCM.SettingStateBinding` for `InputMethod` on `kcm.settings`.
- `KCM.GridDelegate`:
  - `text`, `toolTip`, icon thumbnail (`model.decoration`)
  - `onClicked`: set `kcm.settings.inputMethod = model.desktopFileName`
  - `onDoubleClicked`: trigger `kcm.save()`

### Dependencies
- Qt/QML: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`.
- KDE UI/framework modules: `org.kde.kirigami`, `org.kde.kcmutils`.
- KWin-specific plugin namespace: `org.kde.kwin.virtualkeyboard`.
- Backend contract implied through `kcm` context object (`mode`, `model`, `settings`, `save()`).

### Integration Role
This is the frontend layer of the virtual keyboard settings module:
- Presents backend-provided mode and input-method catalog.
- Writes user selections back to `kcm.settings`.
- Relies on KCM infrastructure for change tracking/highlighting and persistence flow.

### Risks / Edge Cases
- `onActivated` writes `currentIndex`, not combo `currentValue`; this is safe only if enum values remain index-aligned.
- `currentIndex: kcm.mode` has same alignment assumption.
- If `inputMethodIndex(...)` returns invalid index (e.g., removed method), selection behavior depends on `GridView` defaults.
- `thumbnailAvailable: model.decoration` depends on truthiness of decoration data type; weak typing could misreport availability.

### Study Notes
- Verify backend enum numeric values for `VirtualKeyboardMode` against combo ordering.
- Trace `kcm.model` roles (`display`, `toolTip`, `decoration`, `desktopFileName`) to confirm model contract.
- Check how `KCM.SettingStateBinding` interacts with manual `kcm.save()` on double-click (immediate save vs deferred apply model).

