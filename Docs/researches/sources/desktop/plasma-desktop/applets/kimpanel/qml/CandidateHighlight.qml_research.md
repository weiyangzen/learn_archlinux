# Research: sources/desktop/plasma-desktop/applets/kimpanel/qml/CandidateHighlight.qml

Source group: `group-011752-1d113fae12bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/kimpanel/qml/ActionMenu.qml`
- **Purpose**: Builds and shows a dynamic popup menu for per-property actions triggered from the status icons.
- **Important symbols/config**
  - `property PlasmaExtras.Menu menu`: current menu instance (destroy/recreate on updates).
  - `property var actionList`: source data; `onActionListChanged` calls `refreshMenu()`.
  - `signal actionClicked(string actionId)`: emitted when a menu entry is chosen.
  - `refreshMenu()`: handles empty-state item `(Empty)` vs populated action items.
  - `placement`: computed from `Plasmoid.location` for panel-edge-aware popup direction.
- **Dependencies**
  - QtQuick; `org.kde.plasma.extras` (`Menu`, `MenuItem`), `org.kde.plasma.core`, `org.kde.plasma.plasmoid`.
- **Integration role**
  - Used by `main.qml` as `ActionMenu`; `main.qml` fills `actionList`, opens menu, and maps `actionClicked` to `helper.triggerProperty`.
- **Risks**
  - Full menu recreation on each `actionList` change can be slightly wasteful.
  - Assumes each `actionItem` has stable `actionId/text/icon/hint`.
- **Study notes**
  - Clear separation between container menu component and per-item component; good reference for lightweight dynamic Plasma menus.

### `sources/desktop/plasma-desktop/applets/kimpanel/qml/CandidateHighlight.qml`
- **Purpose**: Visual highlight frame for candidate items in the input panel.
- **Important symbols/config**
  - `selected` toggles frame prefix (`hover` vs `normal`).
  - `marginHints` alias exposes `background.margins` to parent delegates for sizing.
  - `Behavior on opacity` uses Kirigami long-duration easing.
- **Dependencies**
  - QtQuick, Kirigami units, KSvg `FrameSvgItem` (`widgets/viewitem` theme asset).
- **Integration role**
  - Instantiated in `InputPanel.qml` candidate delegate behind candidate text.
- **Risks**
  - Theme-dependent visuals (`widgets/viewitem` and prefixes) may vary across themes.
- **Study notes**
  - Small reusable component; margin alias is important so delegate geometry matches frame paddings.

### `sources/desktop/plasma-desktop/applets/kimpanel/qml/ConfigAppearance.qml`
- **Purpose**: KCM page for applet appearance settings (lookup orientation, font, icon scaling policy).
- **Important symbols/config**
  - Bound config properties: `cfg_vertical_lookup_table`, `cfg_use_default_font`, `cfg_font`, `cfg_scaleIconsToFit`.
  - Radio groups for orientation and icon scaling.
  - Font controls: custom-font checkbox + read-only preview + `FontDialog`.
  - Scale label text adapts to horizontal/vertical panel form factor.
- **Dependencies**
  - QtQuick Controls/Dialogs/Layouts, KCM `SimpleKCM`, Kirigami, PlasmaCore, Plasmoid config bindings.
- **Integration role**
  - Referenced by `config.qml` as the “Appearance” category source; values consumed in `main.qml` and `InputPanel.qml`.
- **Risks**
  - Toggle handlers use inverted assignments (`!checked`) in places; correct but easy to misread/maintain.
- **Study notes**
  - Good example of Plasma config binding pattern via `cfg_*` properties inside `SimpleKCM`.

### `sources/desktop/plasma-desktop/applets/kimpanel/qml/ContextMenu.qml`
- **Purpose**: Right-click context menu for each status icon: show hidden items, hide current item, helper control actions.
- **Important symbols/config**
  - Signals: `showAction(key)`, `hideAction(key)` for hidden-list management in `main.qml`.
  - Required `helper: Kimpanel.Kimpanel` for backend actions (`configure`, `reloadConfig`, `exit`).
  - `open(item, actionItem)` sets `visualParent`, rebuilds menu, opens popup.
  - `ContextMenuComponent` adds typed properties (`actionItem`, `separator`, `showMenu`) to menu instance.
  - Includes `Plasmoid.internalAction("configure")` item when available.
- **Dependencies**
  - QtQuick, PlasmaExtras/Core/Plasmoid, custom QML module `plasma.applet.org.kde.plasma.kimpanel`.
- **Integration role**
  - Instantiated by `main.qml`; receives hidden-actions list; emits show/hide signals to mutate `Plasmoid.configuration.hiddenList`.
- **Risks**
  - `refreshMenu()` creates `contextMenuItemComponent` objects in `showMenu` loop without explicit add call; relies on parenting behavior of `PlasmaExtras.MenuItem` in submenus.
  - Placeholder key guard (`kimpanel-placeholder`) only applied to hide action.
- **Study notes**
  - Combines static command entries with dynamic submenu entries for hidden items.

### `sources/desktop/plasma-desktop/applets/kimpanel/qml/InputPanel.qml`
- **Purpose**: Floating input-method candidate/preedit popup synchronized with IME backend state.
- **Important symbols/config**
  - Root `PlasmaCore.Dialog` with popup/tool-tip style flags (Wayland vs non-Wayland split).
  - Visibility driven by helper flags: `auxVisible || preeditVisible || lookupTableVisible`.
  - `verticalLayout` resolves backend layout or config fallback.
  - `updateLookupTable()` syncs `ListModel` from `helper.labels/texts`; handles paging button visibility.
  - `updatePosition()` constrains popup inside screen bounds, with DPR-aware conversion via `Kimpanel.Screen`.
  - Timer-based debounce (`interval: 1`) reduces flicker from multi-message DBus updates.
- **Dependencies**
  - QtQuick/Layouts, PlasmaCore dialog APIs, PlasmaComponents3 labels, Kirigami, Plasmoid config, custom `Kimpanel` types, `CandidateHighlight`.
- **Integration role**
  - Declared in `main.qml` (`InputPanel { helper: helper }`), rendering IME UI independent of panel icon strip.
- **Risks**
  - Manual geometry logic is complex; edge cases around very small screens/high DPI/zero-height spot rect.
  - Frequent model churn (`set/append/remove`) may be sensitive under rapid IME updates.
- **Study notes**
  - Key file for behavior correctness; study `updatePosition()` and `onPreeditTextChanged` split-by-caret flow first.

### `sources/desktop/plasma-desktop/applets/kimpanel/qml/StatusIcon.qml`
- **Purpose**: Clickable icon/text badge for each IM property in the panel.
- **Important symbols/config**
  - Required props: `icon`, `label`, `tip`, `hint`.
  - `triggered(button)` signal abstracts left/right click handling upstream.
  - `iconSize` computed with Kirigami rounded sizing.
  - `extractLabelString()` picks 2 ASCII chars or 1 non-ASCII char for text fallback icon.
  - Opacity lowered when `hint === "disable"`.
- **Dependencies**
  - QtQuick, PlasmaCore tooltip area, PlasmaComponents3 label, Kirigami icon utilities.
- **Integration role**
  - Used as delegate content in `main.qml` GridView; forwards clicks to property trigger/menu open logic.
- **Risks**
  - Label truncation heuristic is simplistic for mixed-script grapheme clusters.
- **Study notes**
  - Dual rendering path (icon vs text fallback) is central for IM entries lacking icon names.

### `sources/desktop/plasma-desktop/applets/kimpanel/qml/config.qml`
- **Purpose**: Registers configuration categories for applet settings dialog.
- **Important symbols/config**
  - Single `ConfigCategory`: name “Appearance”, icon `preferences-desktop-color`, source `ConfigAppearance.qml`.
- **Dependencies**
  - QtQuick, `org.kde.plasma.configuration`.
- **Integration role**
  - Entry point for Plasma config UI; routes to the appearance KCM component.
- **Risks**
  - Minimal; only risk is broken source path/name mismatch.
- **Study notes**
  - Simple mapping layer; no runtime logic.

### `sources/desktop/plasma-desktop/applets/kimpanel/qml/main.qml`
- **Purpose**: Primary plasmoid UI/controller: renders IM status items, handles action/context menus, synchronizes helper data with visible model.
- **Important symbols/config**
  - `PlasmoidItem` with orientation-aware sizing/layout mirroring.
  - `GridView` model `list` (dynamic roles) and adaptive cell sizing (`autoSize`, `rowsOrColumns`, `iconSize`).
  - Delegate keyboard accessibility (`Keys.onPressed`, `Accessible.*`) and click routing.
  - `hideAction()` / `showAction()` mutate `Plasmoid.configuration.hiddenList` via reassignment to trigger notifications.
  - `showMenu()` maps backend menu data to `ActionMenu` format.
  - `Timer` (`50ms`) rebuilds visible list from `helper.properties`, computes hidden action list for `ContextMenu`, inserts placeholder item when needed.
  - `Connections` to helper: `onPropertiesChanged` and `onMenuTriggered`.
- **Dependencies**
  - QtQuick/Layouts, Plasma plasmoid/core, Kirigami, custom `Kimpanel` backend, local components (`InputPanel`, `ActionMenu`, `ContextMenu`, `StatusIcon`).
- **Integration role**
  - Central orchestrator binding backend IM state (`Kimpanel.Kimpanel`) to both panel representation and popup/input interfaces.
- **Risks**
  - Rebuild logic depends on timely timer restarts; missed/overlapping updates can transiently desync UI.
  - Hidden-list operations assume config array semantics and uniqueness by `key`.
  - Placeholder behavior relies on backend returning non-empty `properties` for `nodata` distinction.
- **Study notes**
  - Highest-priority file for feature changes: model lifecycle, menu wiring, and config-driven layout all converge here.

