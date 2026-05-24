# Research: sources/desktop/plasma-desktop/applets/kicker/DashboardRepresentation.qml

Source group: `group-011741-a9a8f37c77f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/kicker/ActionMenu.qml`
- **Purpose:** Singleton context-menu controller that builds and opens per-item action menus (including nested submenus) for Kicker delegates.
- **Important symbols/config:** `actionList`, `visualParent`, `delegate`, `opened`, `triggerAction()`, `open()`, `__refreshMenu()`, recursive `__fillMenu()`, `actionClicked`/`closed` signals.
- **Dependencies:** `PlasmaExtras.Menu/MenuItem`, local `code/tools.js` (`Tools.triggerAction`), expects `ItemAbstractDelegate` with `baseModel/index/interactionConcluded`.
- **Integration role:** Shared by list/grid/sidebar delegates via `ItemAbstractDelegate.openActionMenu()`; acts as a central menu lifecycle owner.
- **Risks:** Re-creating menu object on every action list change can be churny; tightly coupled to action item schema from `tools.js`; submenu `visualParent` correctness is critical for positioning/focus.
- **Study notes:** Cross-read with `tools.js` to confirm expected action item fields and trigger semantics.

### `sources/desktop/plasma-desktop/applets/kicker/CMakeLists.txt`
- **Purpose:** Build wiring for the plasmoid QML sources/resources.
- **Important symbols/config:** Marks `ActionMenu.qml` as `QT_QML_SINGLETON_TYPE TRUE`; registers applet `org.kde.plasma.kicker`; adds JS source via `ecm_target_qml_sources`.
- **Dependencies:** KDE ECM macros (`plasma_add_applet`, `ecm_target_qml_sources`), QML packaging pipeline.
- **Integration role:** Ensures singleton import behavior and bundles all representation/delegate files and `main.xml`.
- **Risks:** Missing file in list causes runtime QML import failures; singleton flag mismatch would break global `ActionMenu` usage.
- **Study notes:** Validate this list when adding/removing QML files to avoid packaging regressions.

### `sources/desktop/plasma-desktop/applets/kicker/CompactRepresentation.qml`
- **Purpose:** Compact launcher button UI for panel; also toggles Dash window when running as kickerdash.
- **Important symbols/config:** `isDash`, `vertical`, `useCustomButtonImage`, `dashWindow`, `updateSizeHints()`, icon/image fallback behavior.
- **Dependencies:** `Plasmoid.configuration` icon/image keys, `Kicker.DashboardWindow`, `Kirigami.Icon`, `Image`, keyboard activation via `Plasmoid.activated()`.
- **Integration role:** Entry point interaction surface; chooses between popup menu expansion and dashboard toggle.
- **Risks:** Size-hint math depends on parent dimensions/implicit image sizes; fallback image source uses `Plasmoid.icon` path logic that can diverge from `customButtonImage`.
- **Study notes:** Verify behavior for rectangular custom images and vertical panels; this is where button footprint policy lives.

### `sources/desktop/plasma-desktop/applets/kicker/ConfigGeneral.qml`
- **Purpose:** Main configuration UI (General page) for icon/button, menu behavior, recents, search, and dash dark-mode option.
- **Important symbols/config:** `cfg_*` bindings for all major settings (`appNameFormat`, `limitDepth`, `alphaSort`, recents toggles/order, runners, `alignResultsToBottom`, `forceDarkMode`).
- **Dependencies:** `KCMUtils.SimpleKCM`, `KIconThemes.IconDialog`, drag-and-drop URL handling, Kirigami form controls, `Plasmoid.configuration`.
- **Integration role:** Writes persistent settings consumed by `main.qml`, `MenuRepresentation.qml`, `DashboardRepresentation.qml`, and compact icon rendering.
- **Risks:** DnD image validation is extension-based only; potential UX confusion between icon name and file URL modes; dash-specific controls are conditionally shown.
- **Study notes:** Map each `cfg_*` to `main.xml` entries and consuming QML bindings for full setting flow.

### `sources/desktop/plasma-desktop/applets/kicker/DashboardRepresentation.qml`
- **Purpose:** Full-screen/overlay dashboard launcher implementation with favorites grids, category filter list, all-apps/runner grids, and search.
- **Important symbols/config:** Core layout math (`smallScreen`, `iconSize`, `cellSize`, `columns`), `reset()`, `filterList.applyFilter()`, `preloadAllAppsTimer`, splitter-based `favoritesColumns`.
- **Dependencies:** `Kicker.DashboardWindow`, `RootModel`, `RunnerModel`, `FunnelModel`, `ItemGridView`, `ItemMultiGridView`, `HoverBlocker`, `Plasmoid.configuration.forceDarkMode`.
- **Integration role:** Dash-mode primary UI; orchestrates keyboard navigation and model switching between categories/all-apps/search results.
- **Risks:** Very high key-navigation complexity (RTL/LTR, multi-grid row/col handoff); heavy dynamic sizing can break on extreme dimensions; many timers/focus transitions can race.
- **Study notes:** Best studied by interaction paths: open/reset, category switch, search enter/launch timer, DnD favorite add/remove.

### `sources/desktop/plasma-desktop/applets/kicker/HoverBlocker.qml`
- **Purpose:** Temporary hover suppression overlay to prevent accidental hover selection during keyboard-driven interaction.
- **Important symbols/config:** `mouseMoved`, `onPositionChanged` two-step disable logic, `reset()`.
- **Dependencies:** Simple `MouseArea` behavior; consumed by menu/dashboard/list/grid components.
- **Integration role:** Common UX guard used after search/filter/model changes to avoid hover stealing focus/selection.
- **Risks:** Depends on precise event ordering; if not reset at right times, hover can remain blocked or unblock too soon.
- **Study notes:** Track all `hoverBlock.reset()` calls in representations and list dialogs.

### `sources/desktop/plasma-desktop/applets/kicker/ItemAbstractDelegate.qml`
- **Purpose:** Base delegate abstraction for list/grid/sidebar items with common model fields, activation, and action-menu handling.
- **Important symbols/config:** Required role properties (`hasChildren`, `favoriteId`, `actionList`, etc.), `action` trigger, `openActionMenu()`.
- **Dependencies:** `PlasmaComponents3.ItemDelegate`, `Kirigami.Action`, singleton `ActionMenu`, `Tools.fillActionMenu`.
- **Integration role:** Shared behavioral contract that concrete delegates extend (`ItemGridDelegate`, `ItemListDelegate`, `SideBarItem`).
- **Risks:** Large required-property surface means role/schema mismatch breaks at runtime; depends on global `ActionMenu` singleton state.
- **Study notes:** Use this file as the canonical required model-role checklist for any new delegate/model.

### `sources/desktop/plasma-desktop/applets/kicker/ItemGridDelegate.qml`
- **Purpose:** Tile-style delegate for grid views (favorites, all apps, runner grids) with icon+label and DnD affordances.
- **Important symbols/config:** `showUnfavoritePlaceholder`, `isDraggableFavorite`, drag image capture via `grabToImage`, badge for newly installed apps.
- **Dependencies:** `ItemAbstractDelegate`, `DragHandler`, `Kirigami.Icon/Badge`, `KSvg.FrameSvgItem`, `ActionMenu` state for tooltip/highlight behavior.
- **Integration role:** Visual/interactive unit used inside `ItemGridView`.
- **Risks:** Drag image capture timing can flicker; placeholder and highlight state interplay is subtle during cross-grid drops.
- **Study notes:** Pair with `ItemGridView` drop logic to understand move vs add vs remove favorite transitions.

### `sources/desktop/plasma-desktop/applets/kicker/ItemGridView.qml`
- **Purpose:** Reusable keyboard-navigable grid container with optional favorite drag/drop and placeholder handling.
- **Important symbols/config:** `tryActivate(row,col)`, `currentRow/currentCol/lastRow`, `dropEnabled`, animated `move/moveDisplaced`, key-nav signals.
- **Dependencies:** `GridView`, `ItemGridDelegate`, `DropArea`, model APIs (`moveRow`, `addFavorite`, `removeFavorite`, `dropPlaceholderIndex`).
- **Integration role:** Core grid engine used by dashboard and multi-grid components.
- **Risks:** Assumes model supports optional favorite methods/properties; many branches for internal vs external drag can desync `currentIndex`/placeholder.
- **Study notes:** Verify model capability checks (`"dropPlaceholderIndex" in model`) and typo consistency (`dropPlaceHolderIndex` vs `dropPlaceholderIndex` appears mixed).

### `sources/desktop/plasma-desktop/applets/kicker/ItemListDelegate.qml`
- **Purpose:** Row-style delegate for cascading list menus with icons, labels, submenu arrow, optional separators, tooltip logic.
- **Important symbols/config:** `showIcons`, `showDescriptionInTooltip`, `hasChildren` handling, `PlasmaCore.ToolTipArea`, drag helper fallback for submenu safety.
- **Dependencies:** `ItemAbstractDelegate`, `Kicker.SimpleFavoritesModel` type check, global `dragHelper`/`kicker` objects from root context.
- **Integration role:** Main delegate in `ItemListView` and runner result lists; supports submenu navigation and DnD export.
- **Risks:** Uses global IDs (`dragHelper`, `kicker`) implicitly; tooltip content depends on `appNameFormat` and `compactName` availability.
- **Study notes:** Important for accessibility strings and submenu arrow direction behavior in RTL/LTR.

### `sources/desktop/plasma-desktop/applets/kicker/ItemListDialog.qml`
- **Purpose:** Submenu popup wrapper around `ItemListView` for cascaded categories.
- **Important symbols/config:** `model` alias to `funnelModel.sourceModel`, `aboutToBeDestroyed`, `delayedDestroy()`, `onWindowDeactivated`.
- **Dependencies:** `Kicker.SubMenu`, `Kicker.FunnelModel`, embedded `HoverBlocker`, `kicker.reset` signal.
- **Integration role:** Dynamically created child menu window from `ItemListView.subMenuForCurrentItem()`.
- **Risks:** Lifecycle is fragile (destroy-on-empty, window deactivate handling); focus/hover races possible during submenu churn.
- **Study notes:** Study with `ItemListView` child dialog spawn/clear timers.

### `sources/desktop/plasma-desktop/applets/kicker/ItemListView.qml`
- **Purpose:** Reusable scrollable list controller for root menu, submenus, and runner columns with keyboard/mouse navigation.
- **Important symbols/config:** `subMenuForCurrentItem()`, `clearChildDialog()`, `dialogSpawnTimer`, `resetIndexTimer`, left/right/up/down handler functions.
- **Dependencies:** `ItemListDelegate`, `ItemListDialog` component from root context, `ActionMenu`, `windowSystem` (X11 focus workaround), `kicker.expanded`.
- **Integration role:** Central list-navigation primitive across menu UI.
- **Risks:** Complex focus arbitration between search field, parent list, and child dialog; timer-driven submenu opening may feel jumpy under latency.
- **Study notes:** Key file for understanding cascading behavior and keyboard contracts.

### `sources/desktop/plasma-desktop/applets/kicker/ItemMultiGridView.qml`
- **Purpose:** Vertical stack of labeled `ItemGridView` sections (multi-category grids) with shared scrolling and cross-grid nav.
- **Important symbols/config:** `subGridAt()`, `selectFirstElement()`, `tryActivate(row,col)`, per-section header/footer sizing.
- **Dependencies:** `Repeater` over model rows, `ItemGridView`, `Kicker.WheelInterceptor` for wheel forwarding.
- **Integration role:** Used for dashboard all-apps and runner multi-section result displays.
- **Risks:** Navigation row mapping is acknowledged as messy; wheel interception hack may be brittle if ScrollView internals change.
- **Study notes:** Review with dashboard `onKeyNavLeft/Right/Up/Down` handlers for end-to-end movement logic.

### `sources/desktop/plasma-desktop/applets/kicker/MenuRepresentation.qml`
- **Purpose:** Classic popup menu representation with sidebar favorites, root category list, and search-driven runner result columns.
- **Important symbols/config:** `reset()`, `ensureVisible()`, focus helper methods, side bar + root list + runner columns layout orchestration, search launch timer.
- **Dependencies:** `ItemListView`, `RunnerResultsList`, `SideBarSection`, `HoverBlocker`, `RunnerModel`, `RootModel`, `Plasmoid.configuration`.
- **Integration role:** Default non-dash full representation connected in `main.qml`.
- **Risks:** High focus-management complexity across columns/sidebar/search; visibility conditions for runner columns involve delay timer and querying state.
- **Study notes:** Trace by modes: idle root list, searching with results, searching with no matches, DnD unfavorite drop area.

### `sources/desktop/plasma-desktop/applets/kicker/Messages.sh`
- **Purpose:** Translation extraction script for QML/JS/C++ strings into `.pot`.
- **Important symbols/config:** Uses `$XGETTEXT` on `find . -name *.js|*.qml|*.cpp`.
- **Dependencies:** KDE l10n toolchain conventions (`$podir`).
- **Integration role:** Build/l10n support, not runtime UI logic.
- **Risks:** Broad `find` invocation may include unintended paths if directory structure changes.
- **Study notes:** Keep in sync if sources move or additional translatable file types are introduced.

### `sources/desktop/plasma-desktop/applets/kicker/RunnerResultsList.qml`
- **Purpose:** One search-results column (header + `ItemListView`) inside multi-column runner result layout.
- **Important symbols/config:** `isFirstColumn/isLastColumn`, `giveFocus()`, fixed width, placeholder spacer matching search-field height.
- **Dependencies:** `ItemListView`, `runnerModel` connection (`onAnyRunnerFinished`), `Plasmoid.configuration.alignResultsToBottom`.
- **Integration role:** Repeated by `MenuRepresentation` for each runner category/model row.
- **Risks:** Relies on parent `visibleChildren` indexing conventions; focus initialization timing can conflict with user movement.
- **Study notes:** Check how column adjacency navigation callbacks map back to parent `MenuRepresentation`.

### `sources/desktop/plasma-desktop/applets/kicker/SideBarItem.qml`
- **Purpose:** Icon-only favorite item delegate for sidebar, with drag-and-drop and placeholder visuals.
- **Important symbols/config:** `isDropPlaceHolder`, `showUnfavoritePlaceholder`, drag image capture, tooltip text.
- **Dependencies:** `ItemAbstractDelegate`, `PlasmaExtras.Highlight`, `KSvg.FrameSvgItem`, `DragHandler`.
- **Integration role:** Building block for `SideBarSection` favorite strips.
- **Risks:** Placeholder state depends on base model property presence; drag-active toggling intentionally avoids binding loops.
- **Study notes:** Compare placeholder icon semantics (`list-add` vs `list-remove`) with section drop logic.

### `sources/desktop/plasma-desktop/applets/kicker/SideBarSection.qml`
- **Purpose:** Reorderable/drop-target container for a favorite type (apps or system actions) in sidebar.
- **Important symbols/config:** `FavoriteType` enum, MIME type mapping, `onPositionChanged/onDropped` logic, flow move animation timer.
- **Dependencies:** `DropArea`, `Flow`, `SideBarItem`, model APIs (`moveRow`, `isFavorite`, `addFavorite`, `dropPlaceholderIndex`).
- **Integration role:** Hosts favorites and mediates intra-/inter-section DnD operations.
- **Risks:** Depends on custom MIME types and model method contracts; active focus behavior assumes at least one item or fallback navigation target.
- **Study notes:** Validate drop placeholder reset paths (`onExited`, rejection cases) to avoid stale visual state.

### `sources/desktop/plasma-desktop/applets/kicker/config.qml`
- **Purpose:** Declares configuration page model for plasmoid settings dialog.
- **Important symbols/config:** Single `ConfigCategory` named “General” pointing to `ConfigGeneral.qml`.
- **Dependencies:** `org.kde.plasma.configuration`.
- **Integration role:** Entry binding between KCM host and QML config UI.
- **Risks:** Minimal; breakage only if source filename changes.
- **Study notes:** Add categories here if future settings pages are split.

### `sources/desktop/plasma-desktop/applets/kicker/main.qml`
- **Purpose:** Root plasmoid composition and state wiring for Kicker and Kickerdash variants.
- **Important symbols/config:** Representation selection (`compactRepresentation`/`fullRepresentation`), `RootModel`, `RunnerModel`, favorites sync connections, contextual action, reset/modelRefreshed signals.
- **Dependencies:** `Kicker` private QML types (`RootModel`, `RunnerModel`, `DragHelper`, `ProcessRunner`, `WindowSystem`), `Plasmoid.configuration`, child representation components.
- **Integration role:** Central orchestrator linking config, models, UI representations, and persistence back to configuration keys.
- **Risks:** Many bidirectional configuration/model sync paths can loop if contracts change; mode switch (`isDash`) alters multiple assumptions.
- **Study notes:** This is the primary integration map; start here when tracing data flow or behavior differences between menu and dashboard.

### `sources/desktop/plasma-desktop/applets/kicker/main.xml`
- **Purpose:** KConfig schema for all persisted Kicker settings with defaults and documentation.
- **Important symbols/config:** Keys for icon/custom image, naming/sort/depth, favorites, recents, runner settings, dashboard appearance, `favoritesColumns`.
- **Dependencies:** Consumed via `Plasmoid.configuration` in QML and model setup.
- **Integration role:** Source of truth for persisted settings and default behavior.
- **Risks:** Type/default changes can silently alter UX; migration flag `favoritesPortedToKAstats` must remain coherent with porting logic.
- **Study notes:** Useful reference when auditing config bindings; ensure each active key has both reader and writer paths where needed.

### `sources/desktop/plasma-desktop/applets/kicker/metadata.json`
- **Purpose:** Plasmoid plugin metadata (identity, i18n strings, category, API compatibility, capabilities).
- **Important symbols/config:** `KPlugin` block, `EnabledByDefault`, `X-Plasma-API-Minimum-Version: 6.0`, `X-Plasma-Provides: org.kde.plasma.launchermenu`.
- **Dependencies:** Plasma plugin discovery/packaging infrastructure.
- **Integration role:** Declares launcher as installable/visible plasma applet and advertised provider.
- **Risks:** Metadata inconsistency can break discovery, naming, or compatibility gating.
- **Study notes:** Keep API minimum and bug-report/component metadata updated with platform evolution.

