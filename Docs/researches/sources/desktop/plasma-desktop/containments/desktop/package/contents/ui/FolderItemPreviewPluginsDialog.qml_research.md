# Research: sources/desktop/plasma-desktop/containments/desktop/package/contents/ui/FolderItemPreviewPluginsDialog.qml

Source group: `group-011772-f7aa2d8d186a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ActionButton.qml`
- **Purpose:** Reusable toolbox button for applet overlay actions.
- **Important symbols/config:** `qAction` (`PlasmaCore.Action`), adaptive `iconSize` via `Kirigami.Settings.hasTransientTouchInput`, tooltip alias.
- **Dependencies:** `PC3.ToolButton`, `Plasmoid.containment.corona.editMode`, external `appletContainer`.
- **Integration role:** Used by config overlay buttons (`configure`, `remove`, `rotate`, etc.).
- **Risks:** Relies on context-provided globals (`appletContainer`); click handler also mutates edit mode state.
- **Study notes:** Check callsites where `qAction` may be null/disabled and where tooltip text is overridden.

### `BackButtonItem.qml`
- **Purpose:** “Back” row item for folder popup navigation history.
- **Important symbols/config:** `ignoreClick`, `containsDrag`, `active` (`hoverActivateTimer.running`), `doBack()`.
- **Dependencies:** `history`, `root.isPopup`, `dir`, `Plasmoid.configuration.url`, `gridView`.
- **Integration role:** Injected by `FolderView` when list-mode popup navigation is active.
- **Risks:** Back-button mouse press vs click logic can double-trigger without `ignoreClick`; strong dependence on parent context symbols.
- **Study notes:** Follow drag-hover path (`handleDragMove`/timer) and back mouse button handling consistency.

### `CompactRepresentation.qml`
- **Purpose:** Compact icon representation for folder applet in panels, with drag-open/drop support.
- **Important symbols/config:** `inPanel`, `toggle()`, `folderView.model.dropCwd(event)`, hover activation timer.
- **Dependencies:** `DragDrop.DropArea`, `Plasmoid.configuration.useCustomIcon/icon`, `root.expanded`.
- **Integration role:** Assigned as custom `compactRepresentation` in `main.qml` for non-containment folder mode.
- **Risks:** `folderView` must be injected; null `folderView/model` would break drop path.
- **Study notes:** Verify timing interaction between hover-open and click toggle to avoid rapid open/close oscillation.

### `ConfigFilter.qml`
- **Purpose:** KCM page for filename/MIME filtering and hidden file visibility.
- **Important symbols/config:** `cfg_filterMode`, `cfg_filterPattern`, `cfg_filterMimeTypes`, `cfg_showHiddenFiles`; proxy `filteredMimeTypesModel`.
- **Dependencies:** `Folder.MimeTypesModel`, `KItemModels.KSortFilterProxyModel`, Kirigami form/table controls.
- **Integration role:** Binds directly to Plasmoid config keys consumed by `FolderView`/`FolderModel`.
- **Risks:** `RegExp(mimeFilter.text, "i")` accepts user regex input; checkbox toggles mutate array in-place (binding sensitivity).
- **Study notes:** Inspect model role assumptions (`name`, `comment`, `decoration`, `Qt.UserRole`) against C++ model contract.

### `ConfigIcons.qml`
- **Purpose:** Main icon/view behavior configuration UI.
- **Important symbols/config:** Large `cfg_*` alias surface (sorting, sizing, previews, rename, tooltips, KRunner type-ahead), kiosk lock via `KAuthorized`.
- **Dependencies:** `Plasmoid.configuration`, `Folder.KRunnerChecker`, `KIconThemes.IconDialog`, dynamic `FolderItemPreviewPluginsDialog.qml`.
- **Integration role:** Authoritative editor for settings read at runtime by `FolderView`, `FolderItemDelegate`, and layer/menu logic.
- **Risks:** Manual sort-mode mapping (`indexToMode`/`modeToIndex`) is brittle; async component creation for preview dialog relies on window/content availability.
- **Study notes:** Track each `cfg_*` to runtime consumers to validate no dead or mismatched config keys.

### `ConfigLocation.qml`
- **Purpose:** KCM page to choose folder source URL and optional title behavior.
- **Important symbols/config:** `cfg_url`, `cfg_labelMode`, `cfg_labelText`, `applyConfig(force)`, radio group + place/custom editors.
- **Dependencies:** `Folder.PlacesModel`, `Folder.DesktopSchemeHelper`, `Folder.DirectoryPicker`.
- **Integration role:** Normalizes user-selected location into desktop scheme URL used by `FolderView`.
- **Risks:** Bidirectional UI↔`cfg_url` sync can recurse if guard logic changes; custom text updates continuously on edit.
- **Study notes:** Validate `applyConfig` guard (`checkedButton !== null`) and URL conversion semantics for remote/local paths.

### `ConfigOverlay.qml`
- **Purpose:** Per-applet edit overlay with rotate/configure/background/move/remove controls.
- **Important symbols/config:** `removeAnim`, rotation handle math + snap at 0/90/180/270, drag area calling layout APIs.
- **Dependencies:** `ContainmentLayoutManager.ConfigOverlayWithHandles`, `ActionButton`, `appletContainer`, `applet.plasmoid.internalAction(...)`.
- **Integration role:** Loaded by `BasicAppletContainer.configOverlaySource` in `main.qml`.
- **Risks:** Heavy reliance on runtime context (`applet`, `appletContainer`, layout object); geometry/space calculations can misplace side panel in tight space.
- **Study notes:** Review remove flow race avoidance (animate then trigger action) and rotation persistence (`layout.save()`).

### `FolderItemActionButton.qml`
- **Purpose:** Small icon-overlay action button (select/open markers) for file delegates.
- **Important symbols/config:** `element` selects SVG state (`-normal/-hover/-pressed`), size derived from `Plasmoid.configuration.iconSize`.
- **Dependencies:** `KSvg.SvgItem`, `widgets/action-overlays`.
- **Integration role:** Instantiated by `FolderItemDelegate` for selection markers and popup-open button.
- **Risks:** Hardcoded icon-size switch duplicates theme mapping logic elsewhere.
- **Study notes:** Compare size mapping against `FolderTools.iconSizeFromTheme()` for consistency.

### `FolderItemDelegate.qml`
- **Purpose:** Visual + interaction delegate for each file/folder cell (icon/list modes).
- **Important symbols/config:** Required model props, async `Loader`, tooltip area, popup dialog handling, selection/popup action overlays, drag-image generation.
- **Dependencies:** `FolderViewDialog` component context, `FolderItemActionButton`, `PlasmaExtras.Highlight/ShadowedLabel`, `Folder.DesktopSchemeHelper`.
- **Integration role:** Core item renderer used by `FolderView.GridView.delegate`.
- **Risks:** Complex hover/popup lifecycle and async loading may create stale references; many parent-context globals (`root`, `gridView`, `dir`, `positioner`) increase coupling.
- **Study notes:** Focus on hover state transitions and popup cleanup paths to catch leak/dangling-dialog regressions.

### `FolderItemPreviewPluginsDialog.qml`
- **Purpose:** Modal selector for enabled thumbnail preview plugins.
- **Important symbols/config:** `previewPlugins` input, `previewPluginsModel.checkedPlugins`, accept/reject persistence behavior.
- **Dependencies:** `Folder.PreviewPluginsModel`, `Kirigami.Dialog`.
- **Integration role:** Spawned from `ConfigIcons` preview settings button.
- **Risks:** Directly writes `configIcons.cfg_previewPlugins` via ambient ID lookup; fragile if reused outside that config context.
- **Study notes:** Confirm lifecycle (`onClosed: destroy`) doesn’t race with model updates.

### `FolderView.qml`
- **Purpose:** Main folder browsing/selection/drag/drop/keyboard engine.
- **Important symbols/config:** Large alias API to `FolderModel`/`GridView`; history/back stack; inline rename; rubber-band selection; type-ahead; autoscroll; popup handling.
- **Dependencies:** `Folder.FolderModel`, `Folder.Positioner`, `Folder.ItemViewAdapter`, `MouseEventListener`, `FolderTools.js`, many child components.
- **Integration role:** Central runtime controller used both as desktop root view and nested popup-subfolder views.
- **Risks:** High state complexity (mouse press/click/double-click/touch synth paths), many timers and mutable flags; easy to regress selection/rename/drag behavior.
- **Study notes:** Map event flow in order: `pressed -> moved -> released/clicked`; pay special attention to `cachedRectangleSelection`, `previouslySelectedItemIndex`, and popup/list-mode forks.

### `FolderViewDialog.qml`
- **Purpose:** Hover/opened subfolder popup dialog containing a nested `FolderView`.
- **Important symbols/config:** `containsDrag`, `childDialog`, delayed close `Timer`, `requestDestroy()` behavior during drag.
- **Dependencies:** `Folder.SubDialog`, `FolderViewDropArea`, nested `FolderView`.
- **Integration role:** Created from `FolderItemDelegate.openPopup()` for folder previews.
- **Risks:** Nested dialog lifetime management is delicate (`childDialog`, timers, delayed destroy); wrong teardown can leak or close active drag targets.
- **Study notes:** Validate destroy path references (`itemDialog.destroy()` usage) and drag-in-progress suppression logic.

### `FolderViewDropArea.qml`
- **Purpose:** Shared drop/autoscroll wrapper that forwards drag/drop to a `FolderView`.
- **Important symbols/config:** `handleDragMove`, `handleDragEnd`, edge thresholds using `Kirigami.Units.gridUnit * 3`.
- **Dependencies:** `org.kde.draganddrop`, injected `folderView`.
- **Integration role:** Used as full-representation root and inside popup dialogs.
- **Risks:** No drop rejection granularity at this layer; relies on downstream checks.
- **Study notes:** Good entry point for understanding autoscroll behavior during external drops.

### `FolderViewLayer.qml`
- **Purpose:** Composition layer tying `FolderView` to plasmoid-level actions, labels, and view-properties menu.
- **Important symbols/config:** `sharedActions`, `updateContextualActions()`, `goHome()`, `LabelGenerator`, `ViewPropertiesMenu`, kiosk lock.
- **Dependencies:** `Plasmoid.contextualActions`, `FolderView`, `Folder.LabelGenerator`, `Folder.ViewPropertiesMenu`.
- **Integration role:** Bridge between configuration/action UI and the actual view model.
- **Risks:** Multiple bidirectional config sync paths can drift; dynamic label/home/pin components depend on popup/URL state.
- **Study notes:** Trace contextual action population and refresh timing (`contextualActionsAboutToShow`) for stale enable/text bugs.

### `RenameEditor.qml`
- **Purpose:** Inline rename editor overlay aligned over selected item label.
- **Important symbols/config:** `targetItem`, geometry helpers (`getXY/getWidth/getHeight`), commit on Enter, cancel on Escape, dynamic scrollbars.
- **Dependencies:** `PlasmaComponents.ScrollView`, `QQC2.TextArea`, ambient `main/gridView/dir/positioner`.
- **Integration role:** Instantiated lazily by `FolderView.rename()` and attached to selected delegate.
- **Risks:** Geometry logic is branchy (popup/list/RTL/scrollbars) and tightly coupled to parent IDs; typo-prone sizing paths.
- **Study notes:** Test long names, RTL, and popup mode; ensure file-extension selection boundary from model is correct.

### `main.qml`
- **Purpose:** Top-level containment/folder applet orchestrator (representation, layout, DnD, applet edit integration).
- **Important symbols/config:** mode flags (`isFolder/isContainment/isPopup/useListViewMode`), preferred sizing, custom compact rep, drop handling, `AppletsLayout`, `FolderViewLayerLoader`.
- **Dependencies:** `ContainmentItem`, `FolderViewDropArea`, `ContainmentLayoutManager.*`, `FolderTools.js`, plasmoid corona/edit mode APIs.
- **Integration role:** Root wiring point connecting desktop applet layout manager and folder-view subsystem.
- **Risks:** Dual-path behavior (desktop containment vs folder widget) is complex; drag/drop has many special-case guards (immutability, listing state, Firefox tabs).
- **Study notes:** Start architecture study here, then descend into `FolderViewLayer -> FolderView -> FolderItemDelegate` for interaction details.

