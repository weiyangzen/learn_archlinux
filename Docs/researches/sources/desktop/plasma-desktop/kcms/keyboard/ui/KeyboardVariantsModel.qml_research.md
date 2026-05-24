# Research: sources/desktop/plasma-desktop/kcms/keyboard/ui/KeyboardVariantsModel.qml

Source group: `group-011881-3ba3867eb89c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/KeyBindings.qml`
- **Purpose:** KCM subpage for configuring legacy XKB option groups and shortcut-related options in a searchable tree.
- **Important symbols/config:** `xkbOptionsProxy` (`KSortFilterProxyModel`) with recursive filtering/sorting on `display`; `searchField` builds a regex from whitespace-separated terms; `treeView` uses `DelegateChooser` by model role `type` (`parentNode`, `radio`, `check`); `resetOldXkbOptions` gate enables/disables the whole editor.
- **Dependencies:** `kcm.xkbOptionsModel`, `kcm.keyboardSettings`, `KCM.SettingStateBinding`, `KCM.SettingHighlighter`, Qt `TreeView` + `Qt.labs.qmlmodels.DelegateChooser`.
- **Integration role:** Target page pushed from `main.qml`/`Switching.qml`; `navigateToGroup` signal path is wired via `Connections.onNavigateTo` to auto-expand/focus matching group.
- **Risks:** Toggle handlers invert via `model.checked = !model.checked` on both delegate click and control toggle paths; this pattern can be fragile if signal ordering changes. Regex generation is robustly escaped but may still be expensive on very large trees (`expandRecursively` on each count change).
- **Study notes:** Verify expected behavior for keyboard-only interaction and assistive tech when item delegates and inner controls both handle clicks/toggles.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/KeyboardInternal.qml`
- **Purpose:** Shared constants/helper computed properties used by desktop and phone UIs.
- **Important symbols/config:** Repeat mode string constants (`repeat`, `nothing`, `accent`), layout looping constants (`noLooping = -1`, `minimumLoopingCount = 2`), computed `minimumAvailableLoops = min(kcm.maxGroupCount, list.count - 1)`.
- **Dependencies:** Requires ambient `kcm` and `list` IDs from parent context.
- **Integration role:** Centralizes magic values for repeat and layout-loop logic to avoid duplicating literals.
- **Risks:** Context-coupled (`list.count`) makes this non-portable; if reused in a page without `list`, binding failures are possible.
- **Study notes:** Confirm whether `keyboardRepeatAccent` is currently used by backend/settings path.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/KeyboardLayoutsModel.qml`
- **Purpose:** Proxy model for left-pane “base layouts” list in layout picker dialog.
- **Important symbols/config:** Filters out entries with non-empty `variantName`; when searching, includes a base layout if either its own `searchScore != 0` or any sibling variant with same `shortName` has `searchScore > 100`; sorts by descending `searchScore`.
- **Dependencies:** `layoutSearchProxy` source model and roles via `KItemModels.KRoleNames`.
- **Integration role:** Drives `layoutsView` in `LayoutDialog.qml`.
- **Risks:** O(n²)-style scan in `filterRowCallback` (`for` across full source per row) can hurt responsiveness on large model sizes.
- **Study notes:** Threshold asymmetry (`!= 0` vs `> 100`) is intentional but non-obvious; worth validating against product search expectations.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/KeyboardVariantsModel.qml`
- **Purpose:** Proxy model for right-pane variants list, scoped to selected base layout.
- **Important symbols/config:** Requires `layoutsView.currentItem`; matches rows by `shortName`; with active search, only keeps `searchScore > 100`; sorted descending by score.
- **Dependencies:** `layoutSearchProxy`, `layoutsView`, `searchField`, role lookups through `KItemModels.KRoleNames`.
- **Integration role:** Drives `variantView` in `LayoutDialog.qml`; invalidated on layout selection change.
- **Risks:** Hard dependency on `layoutsView.currentItem` and magic threshold `100`; behavior can feel “missing results” if score tuning changes.
- **Study notes:** Validate that exact-match but low-score variants are intentionally hidden during search.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/LayoutDelegate.qml`
- **Purpose:** Reusable delegate for configured user layout rows in main list (desktop), with reorder, rename, shortcut edit, and action toolbar.
- **Important symbols/config:** `Kirigami.ListItemDragHandle` emits `move`; custom 3-char display name editor; `KQuickControls.KeySequenceItem` for per-layout shortcut; looped layouts visually marked via alternate background.
- **Dependencies:** Parent `ListView` contracts (`maxKeySequenceItemWidth`), `KCMKeyboard.Flags.getIcon`, model fields (`layout`, `variant`, `displayName`, `shortcut`).
- **Integration role:** Used by `main.qml` layout list as the primary per-layout interaction surface.
- **Risks:** `onTextEdited` + `onEditingFinished` dual writes can produce extra updates; width alignment logic depends on live child introspection in parent list.
- **Study notes:** Check behavior for IME/text input edge cases with `maximumLength: 3` and escape-to-finish handling.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/LayoutDialog.qml`
- **Purpose:** Modal dialog to add (desktop) or set (mobile) a layout/variant, optional shortcut and display name, with preview.
- **Important symbols/config:** `isMobile` flips title and accept behavior (`addLayout` vs `setSingleLayout`); `layoutSearchProxy` + `KeyboardLayoutsModel` + `KeyboardVariantsModel`; OK enabled only when `variantView.currentIndex >= 0`; preview button calls `kcm.requestPreview`.
- **Dependencies:** `KCMKeyboard.LayoutModel`, `KCMKeyboard.LayoutSearchModel`, `kcm.userLayoutModel`, `kcm.keyboardModel`.
- **Integration role:** Instantiated asynchronously from both `main.qml` and `main_phone.qml`.
- **Risks:** Search only updates `layoutSearchProxy.searchString` on `SearchField.onAccepted` (Enter), not live typing; may feel unresponsive vs expected incremental filtering.
- **Study notes:** Confirm intended UX for mobile where only one layout is set and display-name/shortcut row is hidden.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/Switching.qml`
- **Purpose:** Dedicated “Configure Switching” page for switch policy, OSD toggle, modern shortcuts, and legacy XKB shortcut group jump/reset actions.
- **Important symbols/config:** `switchingPolicyCombobox` maps UI labels to backend values (`Global`, `Desktop`, `WinClass`, `Window`); two `KeySequenceItem`s for alternative/last-used shortcuts; legacy rows push `KeyBindings.qml` and navigate to groups `grp`/`lv3`.
- **Dependencies:** `kcm.keyboardSettings`, `kcm.workspaceOptions`, `kcm.shortcutHelper`, `kcm.xkbOptionsModel`, internal group name constants.
- **Integration role:** Secondary page launched from main footer action; bridges simple shortcut UX with advanced legacy keybinding configuration.
- **Risks:** Legacy shortcut buttons do not use `SettingStateBinding` (noted TODO), so visual modified-state behavior may be inconsistent.
- **Study notes:** Verify sync robustness of `Connections.onDataChanged/onModelReset` for shortcut label refresh.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/main.qml`
- **Purpose:** Desktop primary keyboard KCM page combining model, NumLock, repeat tuning, configured layouts management, looping/spare-layout control, and shortcut entry point to switching page.
- **Important symbols/config:** `keyBindingsPageAction`, `switchingPageAction`, `addLayoutAction`; keyboard model + numlock comboboxes with bidirectional sync; repeat delay/rate spinboxes with unit conversion; `ListView` on `kcm.userLayoutModel` using `LayoutDelegate`; looping logic via `layoutLoopingCheckBox` + `layoutLoopCountSpinBox`; dialog incubation component.
- **Dependencies:** `kcm.keyboardSettings`, `kcm.miscSettings`, `kcm.userLayoutModel`, `kcm.shortcutHelper`, `KCMKeyboard.KeyboardModel`, `KeyboardInternal`.
- **Integration role:** Hub page that links to `Switching.qml`, `KeyBindings.qml`, and `LayoutDialog.qml`.
- **Risks:** Complex computed bindings for looping enable/checked/value can be brittle and hard to reason about around boundary conditions (`maxGroupCount`, count changes). `maxKeySequenceItemWidth` derives from `contentItem.children`, which may be timing-sensitive.
- **Study notes:** Boundary-test layout loop behavior when number of layouts changes rapidly (add/remove/move) and when `configureLayouts` is toggled off/on.

### `sources/desktop/plasma-desktop/kcms/keyboard/ui/main_phone.qml`
- **Purpose:** Mobile-oriented keyboard KCM using FormCard components for compact, touch-friendly settings.
- **Important symbols/config:** Keyboard model combo, custom layout switch, read-only list of selected layouts, “Change Layout...” dialog launcher, repeat customization switch and delay/rate spinbox delegates.
- **Dependencies:** `FormCard` delegates, `kcm.keyboardSettings`, `kcm.miscSettings`, `kcm.userLayoutModel`, shared `LayoutDialog` (`isMobile: true`), `KeyboardInternal`.
- **Integration role:** Phone-specific entry UI parallel to desktop `main.qml`, reusing backend settings and dialog logic.
- **Risks:** `onKeyboardModelChanged` handler references `keyboardModelComboBox.selectCurrent()` but the ID in this file is `modelCombo`; this looks like a likely runtime bug (stale copy from desktop page).
- **Study notes:** Verify whether `FormComboBoxDelegate` needs explicit `onActivated`/binding to write back `keyboardModel`, since this file currently only shows selection sync logic.

