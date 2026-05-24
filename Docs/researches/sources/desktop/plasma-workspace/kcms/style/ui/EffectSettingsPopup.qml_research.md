# Research: sources/desktop/plasma-workspace/kcms/style/ui/EffectSettingsPopup.qml

Source group: `group-012599-2a9f551091cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/plasma-workspace/kcms/style/ui/EffectSettingsPopup.qml

- **Purpose:** Dialog for editing icon visibility and toolbar label style settings in the Style KCM.
- **Important symbols/config:**
- `Kirigami.Dialog` with autosized `implicitWidth/implicitHeight` from `formLayout` plus padding.
- `onOpened` forces focus to `iconsOnButtonsCheckBox` for keyboard usability.
- `iconsOnButtonsCheckBox` and second checkbox bind to `kcm.styleSettings.iconsOnButtons` / `iconsInMenus`.
- Two `QtControls.ComboBox` widgets map text labels to enum values from `Private.KCM` (`NoText`, `TextOnly`, `TextBesideIcon`, `TextUnderIcon`), writing to `kcm.mainToolBarStyle` and `kcm.otherToolBarStyle`.
- `KCM.SettingStateBinding` tracks dirty state for `iconsOnButtons`, `iconsInMenus`, `toolButtonStyle`, `toolButtonStyleOtherToolbars`.
- **Dependencies:**
- QtQuick/Layouts/Controls, Kirigami UI primitives, `org.kde.kcmutils` state binding, `org.kde.private.kcms.style` enum constants.
- Relies on externally provided `kcm` context object and `styleSettings` config object.
- **Integration role:** Loaded from `main.qml` via a `Loader` as a popup action; changes feed directly into KCM config lifecycle.
- **Risks/edge cases:**
- `currentIndex` uses `findIndex`; if current value is missing from model, index can become `-1` (ComboBox fallback behavior depends on Qt Controls internals).
- Direct `onClicked` assignments mean UI and config sync is imperative; unexpected external changes may require explicit refresh semantics.
- Comment indicates historical FormLayout collapse issue on reopen, mitigated by `wideMode: true`.
- **Study notes:** Good reference for KCM dirty-state tracking in QML and enum-backed ComboBox patterns.

## sources/desktop/plasma-workspace/kcms/style/ui/GtkStylePage.qml

- **Purpose:** Dedicated page for GTK theme selection, preview, removal, and installation (file import + KNewStuff).
- **Important symbols/config:**
- Page header `Kirigami.InlineMessage` shows errors via `Connections` to `kcm.gtkPage.onShowErrorMessage`.
- Theme selector `gtkThemeCombo` uses `kcm.gtkPage.gtkThemesModel`; updates `selectedTheme`, marks dirty on activation.
- `gtkRemoveButton` enabled state tied to model’s `selectedThemeRemovable()`.
- Preview button calls `kcm.gtkPage.showGtkPreview()` and is guarded by `gtkPreviewAvailable()`.
- Footer toolbar actions:
- “Install from File…” activates lazy `Loader` of `QtDialogs.FileDialog`.
- `NewStuff.Action` uses `gtk_themes.knsrc`; reloads KCM on `Entry.StatusChangedEvent`.
- File dialog installs archive via `installGtkThemeFromFile(selectedFile)`, deactivates loader on accept/reject.
- **Dependencies:**
- QtQuick controls/layout/dialog stack, Kirigami page components, `org.kde.newstuff`.
- `QtCore.StandardPaths` for initial folder.
- Strong reliance on `kcm.gtkPage` API surface and model helper methods.
- **Integration role:** Secondary page pushed from main style KCM; bridges GTK theme management into same settings module.
- **Risks/edge cases:**
- `onCurrentTextChanged` drives model writes; duplicate or translated display names could be ambiguous if model keying is name-based.
- Reload-on-NewStuff status change (`kcm.load()`) is broad and may reset transient UI state.
- Lazy-loaded dialog reduces startup cost but can hide runtime errors until first use.
- **Study notes:** Shows KDE pattern of combining local archive install and KNewStuff feed in one management page.

## sources/desktop/plasma-workspace/kcms/style/ui/main.qml

- **Purpose:** Primary Style KCM grid page for selecting widget style, opening style-specific config, and launching related sub-UIs.
- **Important symbols/config:**
- Root `KCM.GridViewKCM` binds `view.model` to `kcm.model` and selected index to `selectedStyleIndex`.
- `KCM.SettingStateBinding` tracks `widgetStyle` changes.
- `openGtkStyleSettings()` pushes `GtkStylePage.qml`.
- `Component.onCompleted` customizes grid cell size for larger thumbnails/translations.
- Header `InlineMessage` listens to `kcm.onShowErrorMessage`.
- Actions:
- “Configure Icons and Toolbars…” toggles lazy-loaded `EffectSettingsPopup`.
- “Configure GNOME/GTK Application Style…” visible only when `kcm.gtkConfigKdedModuleLoaded`.
- Delegate `KCM.GridDelegate`:
- Displays style metadata; thumbnail rendered by `Private.PreviewItem`.
- Listens to `kcm.onStyleReconfigured` and reloads matching preview.
- Per-item configure action calls `kcm.configure(...)`.
- Click sets `selectedStyle`; double-click triggers `kcm.save()`.
- Popup `Loader` tracks open state via `popupOpen`; unloads on popup `closed`.
- **Dependencies:**
- Kirigami + KCM UI framework, private style preview component module, external `kcm` backend signals/methods.
- Integrates sibling QML files (`GtkStylePage.qml`, `EffectSettingsPopup`).
- **Integration role:** Entry point orchestrating style selection workflow, preview refresh, error messaging, and navigation to specialized configuration.
- **Risks/edge cases:**
- Popup lifecycle depends on loader/item timing; code explicitly avoids premature unload, but signal ordering remains a subtle area.
- Optional chaining in `popupOpen` (`item?.opened`) requires runtime supporting this QML syntax.
- `onDoubleClicked: kcm.save()` may commit quickly without extra confirmation.
- **Study notes:** Useful example of lazy component loading, delegate-driven configuration actions, and KCM signal-to-UI feedback wiring.

