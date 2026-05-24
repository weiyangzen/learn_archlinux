# Research: sources/desktop/plasma-workspace/applets/systemtray/qml/PlasmoidPopupsContainer.qml

Source group: `group-012483-15c2ec28d890`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `AbstractItem.qml`
- **Purpose:** Base delegate for tray entries (plasmoids, status notifiers, background apps), centralizing tooltip, input handling, focus/accessibility, and pressed/attention animations.
- **Important symbols/config:** Required properties (`index`, `model`, `status`, `effectiveStatus`, `itemId`, tooltip fields), layout state flags (`inHiddenLayout`, `inVisibleLayout`), signals (`activated`, `clicked`, `pressed`, `wheel`, `contextMenu`), `iconContainer` focus scope, `PulseAnimation` for attention statuses.
- **Dependencies:** QtQuick/Layouts, Kirigami units/animation timings, PlasmaCore `ToolTipArea` + status enums, global `root` (`hiddenLayout`, `vertical`, `itemSize`), `Plasmoid.popupPosition`.
- **Integration role:** Parent class used by `PlasmoidItem`, `StatusNotifierItem`, `BackgroundAppItem`; normalizes mouse/keyboard behavior across visible panel and hidden-popup layouts.
- **Risks:** Strong reliance on outer context (`root`, `Plasmoid`), and hidden-layout index updates on hover/press can cause coupling to GridView behavior.
- **Study notes:** This is the contract surface for item subclasses; understand it first before reading concrete item types.

## `BackgroundAppItem.qml`
- **Purpose:** Concrete `AbstractItem` for “BackgroundApp” entries with icon, activate behavior, and quit context menu.
- **Important symbols/config:** `baseModelIndex()` unmaps through proxy models via `mapToSource`; `onActivated` -> `openBackgroundApp`; menu action -> `stopBackgroundApp`.
- **Dependencies:** `AbstractItem`, Kirigami icon, Plasma `Menu/MenuItem`, `GridView.view.model.index(...)` chain, `Plasmoid.popupPosition`.
- **Integration role:** Adds background-process specific actions while reusing generic tray interaction shell.
- **Risks:** Model-chain traversal assumes `parent.GridView.view` exists and proxy models expose `mapToSource`; brittle if delegate parent structure changes.
- **Study notes:** Compare with `StatusNotifierItem.qml` to see different backend command paths for similar UI gestures.

## `CompactApplet.qml`
- **Purpose:** Wraps a plasmoid’s compact representation with tooltip behavior and size constraints for tray embedding.
- **Important symbols/config:** Tooltip passthrough from `plasmoidItem`, context-sensitive tooltip `location`, `Layout.minimumWidth/Height` based on `Plasmoid.formFactor`, dynamic reparenting on `compactRepresentation` changes.
- **Dependencies:** PlasmaCore `ToolTipArea`, Kirigami units, `Plasmoid` signals (`contextualActionsAboutToShow`).
- **Integration role:** Lightweight host used when rendering embedded compact applet UI inside tray items.
- **Risks:** Runtime reparent/anchor logic may hide lifecycle issues if compact representations are replaced frequently.
- **Study notes:** Helpful for understanding tooltip ownership boundaries between wrapper and actual applet item.

## `ConfigGeneral.qml`
- **Purpose:** Main System Tray configuration UI (icon sizing/spacing/order, per-item visibility, shortcut editing, warnings).
- **Important symbols/config:** Config-backed props (`cfg_*` lists/bools/ints), change tracking maps (`changedVisibility`, `changedShortcuts`), `saveConfig()`, `updateVisibility()`, shared visibility combobox model (`auto/shown/hidden/disabled`), sortable/filterable list with `TrayItemDelegate`.
- **Dependencies:** KCMUtils scroll KCM, Kirigami/QQC2 controls, `KSortFilterProxyModel`, `Plasmoid.configSystemTrayModel`, `KQC.KeySequenceItem`, i18n helpers.
- **Integration role:** Writes staged changes into persistent config arrays and plasmoid shortcuts; reflects live model entries grouped by category.
- **Risks:** Manual array mutation + explicit `...Changed()` calls are easy to desync; visibility encoding (`-sni` suffix) is subtle and error-prone.
- **Study notes:** Key file for policy semantics (what “shown/hidden/disabled/auto” means for plasmoids vs SNIs).

## `CurrentItemHighLight.qml`
- **Purpose:** Draws and animates the active/expanded highlight frame behind tray items.
- **Important symbols/config:** `highlightedItem`, `containerMargins` lookup via parent traversal (`isAppletContainer`), `updateHighlightedItem()` and `changeHighlightedItem(...)`, edge-specific `prefix` fallback to `active-tab`.
- **Dependencies:** KSvg `FrameSvgItem`, `systemTrayState`, tray parent geometry (`oneRowOrColumn`), Kirigami animation durations.
- **Integration role:** Visual feedback layer synchronized to expansion state, active applet movement, and size/scale changes.
- **Risks:** Depends on non-local parent API (`getMargins`, `isAppletContainer`), so theme/container refactors can break geometry math.
- **Study notes:** Good example of defensive delayed updates via `Qt.callLater` to avoid transient layout states.

## `ExpandedRepresentation.qml`
- **Purpose:** Popup content for expanded tray mode: heading/actions, hidden-items grid, active applet container, optional footer.
- **Important symbols/config:** `hiddenLayout` and `plasmoidContainer` aliases, back button logic, high-priority action repeater, contextual actions menu construction/squashed separators, pin toggle (`Plasmoid.configuration.pin`), switch between `HiddenItemsView` and `PlasmoidPopupsContainer`.
- **Dependencies:** Kirigami + PlasmaComponents/Extras controls, `systemTrayState`, `root`, `dialog`, action APIs on active applets.
- **Integration role:** Central controller view for the tray popup UX and navigation/focus flow.
- **Risks:** Dynamic action/menu models and keyboard navigation links are complex; state mismatches can cause focus traps or stale buttons.
- **Study notes:** Understand this after `SystemTrayState.qml` and before `PlasmoidPopupsContainer.qml`.

## `ExpanderArrow.qml`
- **Purpose:** Expand/collapse button for hidden tray items with dual-arrow animation and accessibility support.
- **Important symbols/config:** `wasExpanded` press/tap guard, keyboard toggle handling, dynamic tooltip `subText`, location-based icon direction, cross-fade/rotation between collapsed and expanded arrows.
- **Dependencies:** PlasmaCore `ToolTipArea`, Kirigami icon/animation timing, `systemTrayState`, `expandedRepresentation.hiddenLayout`.
- **Integration role:** Entry point into popup expansion from panel strip.
- **Risks:** Uses tap press-state memory to avoid accidental toggles; subtle behavior could regress with input-handler changes.
- **Study notes:** Verify pointer vs keyboard parity when modifying expansion logic.

## `HiddenItemsView.qml`
- **Purpose:** Scrollable grid view for passive/hidden tray entries inside expanded popup.
- **Important symbols/config:** Fixed `columns: 2`, computed `cellWidth` and text-derived `delegateHeight`, accessibility description, `currentIndex` focus initialization/reset, `layout` alias for external navigation.
- **Dependencies:** PlasmaComponents3 `ScrollView`, `GridView`, `ItemLoader`, `root.hiddenModel`, PlasmaExtras highlight.
- **Integration role:** Hosts hidden delegates and provides keyboard focus target used by heading controls and expander flows.
- **Risks:** Hardcoded columns/minimumColumns mismatch (minimum not enforced here) suggests potential layout debt.
- **Study notes:** Keep delegate sizing constants synced with `AbstractItem`/`ItemLoader` comments as intended.

## `ItemLoader.qml`
- **Purpose:** Type router loader for tray delegate implementations.
- **Important symbols/config:** Required `index/effectiveStatus/model`, `__url` resolver for `PlasmoidItem`/`StatusNotifierItem`/`BackgroundAppItem`, `setSource` with `Qt.binding(...)` workaround for QTBUG-125070.
- **Dependencies:** QtQuick `Loader`, model fields (`itemType`, `hasApplet`, `status`).
- **Integration role:** Single indirection point allowing main/hidden views to share delegate wiring.
- **Risks:** Unknown `itemType` only logs warning and loads empty source; silent UI holes possible.
- **Study notes:** Critical compatibility shim; avoid reverting to plain context-prop loading without checking Qt bug status.

## `PlasmoidItem.qml`
- **Purpose:** `AbstractItem` specialization for plasmoid-backed tray applets, forwarding input to applet representations and managing expanded-item preload/bindings.
- **Important symbols/config:** `applet` binding, heuristics `findMouseArea()`, click/press/wheel forwarding, context menu via `Plasmoid.showPlasmoidMenu`, preload of `fullRepresentationItem` into `preloadedStorage`, bindings for `hideOnWindowDeactivate` and focus suppression in hidden layout.
- **Dependencies:** Applet representation objects (`compactRepresentationItem`, `fullRepresentationItem`), global `expandedRepresentation`/`preloadedStorage`, `systemTrayState`.
- **Integration role:** Bridge between generic tray shell and heterogeneous applet internals.
- **Risks:** MouseArea heuristics are best-effort; non-standard applet input trees may not forward correctly.
- **Study notes:** Most behavior-rich delegate; key for debugging “specific widget misbehaves in tray” issues.

## `PlasmoidPopupsContainer.qml`
- **Purpose:** StackView container for active applet full representations inside popup, including heading/footer merging and transition direction.
- **Important symbols/config:** `activeApplet`, heading/footer detection for `PlasmaComponents3.Page` or `PlasmaExtras.Representation`, anchor reset before insertion, push/replace transition selection from visual indices and layout direction.
- **Dependencies:** QQC2 `StackView`, `systemTrayState` old/new visual index, `root.expanded`, `Plasmoid.onAppletRemoved`.
- **Integration role:** Manages lifecycle/focus of currently selected applet’s full UI.
- **Risks:** Reparenting existing representation items is sensitive; incorrect anchor reset or stale focus can break embedded applet layout.
- **Study notes:** Pair with `SystemTrayState.qml` to understand navigation animation semantics.

## `PulseAnimation.qml`
- **Purpose:** Reusable infinite pulse animation for attention-needed icons.
- **Important symbols/config:** `targetItem`, duration from `Kirigami.Units.veryLongDuration * 5`, scale up/down + pause phases.
- **Dependencies:** QtQuick animation primitives, Kirigami timing constants.
- **Integration role:** Used by `AbstractItem` when status is attention/requires-attention.
- **Risks:** Infinite animation on many items could impact low-end performance (mitigated by status gating).
- **Study notes:** Simple utility; good place to tweak attention affordance globally.

## `StatusNotifierItem.qml`
- **Purpose:** `AbstractItem` specialization for StatusNotifier (SNI) entries.
- **Important symbols/config:** Tooltip/icon selection precedence (`AttentionIcon*` then normal icon), activation split (`ItemIsMenu` -> context menu), left/right/middle click mappings, wheel scroll forwarding by axis.
- **Dependencies:** Plasmoid SNI API (`activate`, `secondaryActivate`, `openContextMenu`, `scroll`), PlasmaCore status enums.
- **Integration role:** Main adapter from user gestures to DBus-backed SNI behavior.
- **Risks:** Third-party SNI implementations vary; comments already note client fragility (e.g., zero scroll delta issues).
- **Study notes:** Behavior differences vs plasmoid items are intentional; do not unify blindly.

## `SystemTrayState.qml`
- **Purpose:** Shared state machine for tray expansion and active applet selection.
- **Important symbols/config:** `expanded`, `activeApplet`, gating flag `acceptExpandedChange`, animation indices `oldVisualIndex/newVisualIndex`, `setActiveApplet(...)`, bidirectional sync between `root.expanded` and internal state.
- **Dependencies:** `Plasmoid` activation signal, PlasmaCore status values, outer `root`.
- **Integration role:** Coordination hub consumed across popup, highlight, expander, and applet containers.
- **Risks:** Two-way expanded sync can loop if guard logic changes; special handling of `preferredRepresentation` is easy to regress.
- **Study notes:** Read this before touching any expanded/collapse behavior elsewhere.

## `config.qml`
- **Purpose:** Registers KCM config categories for the applet.
- **Important symbols/config:** Single `ConfigCategory` named “General” with icon `plasma` and source `ConfigGeneral.qml`.
- **Dependencies:** `org.kde.plasma.configuration` `ConfigModel`.
- **Integration role:** Entry point for settings UI.
- **Risks:** Minimal; mostly declarative wiring.
- **Study notes:** Add new settings pages here if config UI expands.

## `main.qml`
- **Purpose:** Root containment implementation for tray panel UI, models, popup, layout, drag/drop, and global wiring.
- **Important symbols/config:** Orientation/reverse layout flags, active/hidden proxy models filtering by `effectiveStatus`, instantiators for expanded-signal monitoring, `GridView` sizing logic (`scaleIconsToFit`, `iconSpacing`, rows/columns), expander placement, `AppletPopup` with `ExpandedRepresentation`, preloaded storage item, separator state machine.
- **Dependencies:** `SystemTrayState`, `CurrentItemHighLight`, `ItemLoader`, `ExpanderArrow`, `Plasmoid.systemTrayModel`, DnD mime handling, PlasmaCore popup APIs.
- **Integration role:** Top-level composition root that binds model state to panel strip and popup experience.
- **Risks:** High complexity and many cross-file globals (`root`, `dialog`, `expandedRepresentation`, `preloadedStorage`); layout/focus regressions likely when changing sizing or popup visibility timing.
- **Study notes:** Core integration map for the whole subsystem; trace from here when debugging behavior across files.

