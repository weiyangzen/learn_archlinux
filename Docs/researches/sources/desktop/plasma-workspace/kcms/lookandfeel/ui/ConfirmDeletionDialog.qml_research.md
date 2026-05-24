# Research: sources/desktop/plasma-workspace/kcms/lookandfeel/ui/ConfirmDeletionDialog.qml

Source group: `group-012584-0495e9d3d357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/ConfirmDeletionDialog.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/ConfirmDeletionDialog.qml)
- **Purpose:** Modal confirmation for permanently deleting a theme package.
- **Key symbols/config:** `required property string pluginId`; `Kirigami.PromptDialog`; custom footer actions (`Delete Permanently`, `Cancel`); `onAccepted: kcm.removeRow(pluginId, true)`; `Component.onCompleted: open()`.
- **Dependencies:** `QtQuick`, `org.kde.kirigami`; implicit reliance on `root` parent and backend `kcm` object.
- **Integration role:** Spawned from theme grid delegates before uninstall; encapsulates irreversible action UX.
- **Risks:** Hard dependency on outer `root` id in parent context; no explicit error path if delete fails backend-side.
- **Study notes:** `onClosed: destroy()` makes instance ephemeral and avoids lingering dialog objects after incubation.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/DayNightLookAndFeel.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/DayNightLookAndFeel.qml)
- **Purpose:** UI for automatic day/night global theme switching configuration.
- **Key symbols/config:** KCM buttons include `Default|Help|Apply`; `LookAndFeelInformation` for selected/light/dark package previews; launch button for `kcm_nighttime`; idle deferral settings (`automaticLookAndFeelOnIdle`, `automaticLookAndFeelIdleInterval`).
- **Dependencies:** `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, `org.kde.config`, `Kirigami`, `KCM`, `Private` look-and-feel types.
- **Integration role:** Alternative main page when `kcm.settings.automaticLookAndFeel` is enabled; pushes `LookAndFeelSelector.qml` for light/dark selection.
- **Risks:** `valueFromText: parseInt(text)` is permissive; malformed localized input may parse unexpectedly.
- **Study notes:** `KCM.SettingStateBinding` tracks dirty/apply state and conditionally enables idle-interval binding.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/LookAndFeelBox.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/LookAndFeelBox.qml)
- **Purpose:** Reusable clickable preview tile for choosing light/dark theme variants.
- **Key symbols/config:** `QtControls.AbstractButton`; `property alias preview`; `Kirigami.ShadowedRectangle` with state-based color transitions; preview `Image` with DPR-aware `sourceSize`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, `Kirigami`.
- **Integration role:** Used by day/night page to present two variant selectors with consistent visual affordance.
- **Risks:** No explicit fallback placeholder for missing preview source.
- **Study notes:** Visual focus and hover states are encoded by alpha-blended highlight color for keyboard/mouse accessibility cues.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/LookAndFeelSelector.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/LookAndFeelSelector.qml)
- **Purpose:** Variant-specific theme picker page (light or dark).
- **Key symbols/config:** `required property int variant`; title switches by `Private.LookAndFeel.Variant`; proxy filter allows `Unknown` and matching variant; row locator via `Private.ItemModelRow`; delete/preview actions in delegate.
- **Dependencies:** `KCM.GridViewKCM`, `KItemModels.KSortFilterProxyModel`, `Private` enums/types, `PreviewWindow`, `ConfirmDeletionDialog`.
- **Integration role:** Opened from `DayNightLookAndFeel.qml`; writes selection to `kcm.settings.defaultLightLookAndFeel` or `defaultDarkLookAndFeel`, then pops stack.
- **Risks:** Deletion dialog is dynamically incubated; failures in component creation are not handled.
- **Study notes:** Filtering logic intentionally keeps `Variant.Unknown` themes visible in both selectors.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/LookAndFeelSnapshot.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/LookAndFeelSnapshot.qml)
- **Purpose:** Creates a new global theme snapshot from current appearance settings.
- **Key symbols/config:** Preview image selector/screenshot flow; `Private.LookAndFeelNameValidator` on name input; confirm action `kcm.saveCurrentTheme(name, preview)` then `kcm.pop()`.
- **Dependencies:** `QtQuick`, layouts/controls/dialogs, `KCM`, `Kirigami`, `Private.ScreenshotMaker`, `Private.FileDialogNameFilters`.
- **Integration role:** Reached from main toolbar action “Save Current Theme…”.
- **Risks:** Save flow assumes backend handles invalid/empty preview source; UI only blocks duplicate/invalid names.
- **Study notes:** Placeholder message appears on `Image.Null` or `Image.Error`, giving explicit missing-preview UX.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/MoreOptions.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/MoreOptions.qml)
- **Purpose:** Advanced checkbox matrix to choose granular layout/appearance components to apply.
- **Key symbols/config:** Two synchronized `Kirigami.FormLayout`s (`layoutForm`, `appearanceForm`); per-flag checkboxes mutate `kcm.selectedContents` via XOR.
- **Dependencies:** `QtQuick`, layouts/controls/window, `Kirigami`, `Private.LookandFeelManager` flags, external `root`/`kcm`.
- **Integration role:** Secondary page in confirmation dialog stack from static theme apply flow.
- **Risks:** `if (modelData.flag | Private.LookandFeelManager.DesktopLayout)` uses bitwise OR, so condition is effectively always truthy; warning visibility logic likely broader than intended.
- **Study notes:** Visibility gates depend on `kcm.themeContents` and lock state (`kcm.plasmaLocked`) to hide non-applicable or forbidden options.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/PreviewWindow.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/PreviewWindow.qml)
- **Purpose:** Fullscreen image preview overlay for theme screenshots.
- **Key symbols/config:** Top-level `Window`; dimmed background; close via click, close button, or `Esc`; `show(path)` sets `previewImage.source` and calls `showFullScreen()`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, `QtQuick.Window`.
- **Integration role:** Shared preview utility used by static and selector grids.
- **Risks:** Manual URI construction (`"file:/" + path`) may be fragile for unusual path formats/encoding.
- **Study notes:** Image scales with `PreserveAspectFit` and bounds to viewport via `Math.min(...)`.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/SimpleOptions.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/SimpleOptions.qml)
- **Purpose:** Basic apply-options view showing coarse toggles (appearance vs layout) and warnings.
- **Key symbols/config:** Conditional checkboxes and fallback bullet labels; warning inline message when layout reset selected; empty-theme fallback label.
- **Dependencies:** `QtQuick`, layouts/controls/window, `Kirigami`, `Private.LookandFeelManager`, external `root` and `kcm`.
- **Integration role:** Default page in apply-confirmation dialog before expanding to advanced options.
- **Risks:** Uses XOR toggling for bitfields; repeated toggles are fine, but external bitfield changes during interaction could produce surprises.
- **Study notes:** UX explicitly handles cases where only one option class is available by replacing checkbox with static label text.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/StaticLookAndFeel.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/StaticLookAndFeel.qml)
- **Purpose:** Primary static theme selection grid and apply-confirmation workflow.
- **Key symbols/config:** `KCM.GridView`; computed flags `hasAppearance/hasLayout/showLayoutInfo`; `showConfirmation()` opens `Kirigami.Dialog`; delegate actions for preview/delete; apply button enabled via binding to selected-content mask.
- **Dependencies:** `QtQuick`, layouts/window/controls, `Kirigami`, `KCM`, `Private`, `PreviewWindow`, `SimpleOptions`, `MoreOptions`, `ConfirmDeletionDialog`.
- **Integration role:** Main page when automatic day/night mode is off; writes `kcm.settings.lookAndFeelPackage` then confirms scoped apply choices.
- **Risks:** Dynamic component incubation has no explicit error handling; relies on `kcm.selectedItems = undefined` side effect for reset semantics.
- **Study notes:** `Connections` to `kcm.onShowConfirmation` allows backend-triggered confirmation, not only user click path.

### [sources/desktop/plasma-workspace/kcms/lookandfeel/ui/main.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/kcms/lookandfeel/ui/main.qml)
- **Purpose:** Top-level KCM container routing between static and automatic day/night UIs, with global actions.
- **Key symbols/config:** Actions: automatic mode switch, save current theme, KNewStuff “Get New…”; stack `reload()` chooses `DayNightLookAndFeel.qml` vs `StaticLookAndFeel.qml`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, `Kirigami`, `NewStuff`, `KCM`, `Private`, backend `kcm`/`kcm.settings`.
- **Integration role:** Entry point coordinating mode switching and marketplace/theme snapshot actions.
- **Risks:** Automatic-mode toggle immediately calls `kcm.save()` only when disabling mode; behavior depends on backend consistency for other setting transitions.
- **Study notes:** Uses `Connections` on `kcm.settings.automaticLookAndFeelChanged` to hot-swap stack content without restarting module.

