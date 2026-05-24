# Research: sources/desktop/plasma-desktop/applets/kickoff/AbstractKickoffItemDelegate.qml

Source group: `group-011743-ca2ca6e5d3a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `AbstractKickoffItemDelegate.qml`
- **Purpose:** Base delegate for Kickoff list/grid items; centralizes activation, hover/focus, drag-and-drop, context menu opening, tooltips, and accessibility.
- **Important symbols/config:** `AppNameFormat` enum; required model props (`model`, `index`, `url`, `decoration`, `description`, `isMultilineText`); `hasActionList`; `dragEnabled` gated by `Plasmoid.immutability`; `openActionMenu()` merges model actions with favorite actions.
- **Dependencies:** Qt Quick Templates `T.ItemDelegate`; `ActionMenu` singleton; `Tools.createFavoriteActions`; global `kickoff` object (`rootModel`, `dragSource`, `searchField`, `fullRepresentationItem`).
- **Integration role:** Shared behavioral foundation used by `KickoffListDelegate` and `KickoffGridDelegate`, ensuring consistent item semantics across apps/favorites/search/category views.
- **Risks:** Heavy reliance on dynamic model fields (`actionList`, `favoriteId`, `hasActionList`, `trigger`) can break silently if model contracts change; drag image capture (`grabToImage`) can race with drag cancellation; hover/focus logic is stateful and easy to regress.
- **Study notes:** Trace `openActionMenu()` and `action.onTriggered` first; then follow drag lifecycle (`performDrag`, handlers, `kickoff.dragSource`).

## `ActionMenu.qml`
- **Purpose:** Singleton adapter from model action descriptors to `PlasmaExtras.Menu` / `MenuItem` instances, including nested submenus.
- **Important symbols/config:** `actionList`, `plasmoid`; `Instantiator` populates menu items dynamically; recursive submenu creation from `modelData.subActions`.
- **Dependencies:** `PlasmaExtras.Menu`, `PlasmaExtras.MenuItem`, `Tools.triggerAction`, `menu.visualParent.view.model`.
- **Integration role:** Context menu backend called by delegates; keeps only one open menu and closes launcher after successful actions when configured.
- **Risks:** Singleton state shared across plasmoid instances; stale `visualParent`/`actionList` can cause cross-instance coupling if not reset correctly.
- **Study notes:** Validate action object schema (`text`, `actionId`, `subActions`, etc.) from backing models.

## `ApplicationsPage.qml`
- **Purpose:** Main Applications tab page: sidebar categories + content stack (favorites/all apps/category-specific views).
- **Important symbols/config:** `flashFavoriteAnimation`; `preferred*ViewComponent/ObjectName` tied to `Plasmoid.configuration.{favoritesDisplay,applicationsDisplay}`; `appsModelRow` + `modelForRow`.
- **Dependencies:** `KickoffListView`, `DropAreaListView`, `DropAreaGridView`, `ListOfGridsView`, `SectionView`, `VerticalStackView`, `Kicker.AppsModel`.
- **Integration role:** Orchestrates view switching and section drill-in; binds active sidebar/content items back to global `kickoff`.
- **Risks:** `modelForRow(0)` workaround and manual rebinding (`appsModelRowChanged`) are fragile; many `replace()` branches can desync objectName-based switching if components change names.
- **Study notes:** Map sidebar index semantics: `0=favorites`, `1=all apps`, `>1=category`.

## `BasePage.qml`
- **Purpose:** Shared two-pane page scaffold (sidebar + separator + content) with keyboard focus routing.
- **Important symbols/config:** `preferredSideBarWidth/Height`; component/item aliases; `TriangleMouseFilter` enabled by `switchCategoryOnHover`; `kickoff.sideBarOnRight`.
- **Dependencies:** `TriangleMouseFilter` (workspace module), `KSvg.SvgItem`, global `kickoff` focus-chain nodes (`header`, `footer`).
- **Integration role:** Base for `ApplicationsPage` and `PlacesPage`, enforcing consistent pane geometry and key navigation.
- **Risks:** Focus logic tightly coupled to global item availability; null/late-bound header/footer children can create focus dead-ends.
- **Study notes:** Keep a focus-chain diagram when modifying key handlers.

## `CMakeLists.txt`
- **Purpose:** Build registration for Kickoff plasmoid QML sources/resources.
- **Important symbols/config:** Marks `KickoffSingleton.qml` and `ActionMenu.qml` as QML singletons; `plasma_add_applet(org.kde.plasma.kickoff ...)`; includes `code/tools.js`.
- **Dependencies:** KDE ECM/plasma CMake macros.
- **Integration role:** Defines packaged QML module contents and singleton behavior.
- **Risks:** Missing file in `QML_SOURCES` or wrong singleton declaration causes runtime import/instantiation failures.
- **Study notes:** Singleton behavior here must match `pragma Singleton` in QML.

## `ConfigGeneral.qml`
- **Purpose:** Settings UI for Kickoff general behavior/appearance.
- **Important symbols/config:** `cfg_*` properties mapped to `Plasmoid.configuration`; icon chooser/reset/remove logic; controls for sort mode, compact mode, hover switching, pane side, favorites/apps display mode, footer primary actions.
- **Dependencies:** Kirigami + QQC2 controls, `KCM.KCMLauncher`, `KConfig.KAuthorized`, `Tools.defaultIconName`.
- **Integration role:** Writes config consumed heavily by `main.qml`, delegates, and page switchers.
- **Risks:** Mixed direct bindings and copied config values can diverge if not consistently synced; string-based `systemFavorites` handling is easy to mishandle.
- **Study notes:** Cross-check each `cfg_*` with entries in `main.xml`.

## `DropAreaGridView.qml`
- **Purpose:** Grid view wrapper with embedded drag-drop area for favorite reordering/add.
- **Important symbols/config:** `KickoffDropArea` anchored to full view; `scrollUpMargin/scrollDownMargin` from header/footer heights.
- **Dependencies:** `KickoffGridView`, `KickoffDropArea`.
- **Integration role:** Enables DnD behavior for grid-style favorites.
- **Risks:** Depends on header/footer sizing assumptions for autoscroll trigger zones.
- **Study notes:** Functionally parallel to `DropAreaListView.qml`.

## `DropAreaListView.qml`
- **Purpose:** List view wrapper with same drop-area behavior as grid version.
- **Important symbols/config:** Same `KickoffDropArea` setup against list view.
- **Dependencies:** `KickoffListView`, `KickoffDropArea`.
- **Integration role:** DnD-capable list-style favorites/apps container.
- **Risks:** Same autoscroll threshold sensitivity.
- **Study notes:** Keep behavior parity with grid wrapper.

## `EmptyPage.qml`
- **Purpose:** Minimal `T.Page` with robust implicit size calculations independent of visible header/footer.
- **Important symbols/config:** Custom `implicitHeaderWidth2/Height2`, `implicitFooterWidth2/Height2`; overrides `implicitWidth/implicitHeight`.
- **Dependencies:** Qt Quick Templates.
- **Integration role:** Lightweight base for custom page-like containers (`KickoffListView`, `KickoffGridView`, `FullRepresentation`, etc.).
- **Risks:** Divergence from upstream `T.Page` sizing semantics may affect layout expectations.
- **Study notes:** Useful reference for avoiding `header/footer visible` implicit-size edge cases.

## `Footer.qml`
- **Purpose:** Bottom heading containing app/places tab switcher and leave/system action buttons.
- **Important symbols/config:** `tabBar`, `leaveButtons`; custom tab highlight; keyboard navigation; wheel-driven tab switching; `Ctrl+Tab` shortcut.
- **Dependencies:** `LeaveButtons`, `PlasmaExtras.PlasmoidHeading`, `PC3.TabBar/TabButton`, `KSvg.FrameSvgItem`.
- **Integration role:** Controls top-level mode (`Applications` vs `Places`) and exposes bottom focus-chain anchors.
- **Risks:** Extensive custom input handling can conflict across keyboard/mouse/wheel paths.
- **Study notes:** Tab change drives `NormalPage` stack replacement, not direct model switch.

## `FullRepresentation.qml`
- **Purpose:** Full popup composition root: header + central stack (normal/search) + global DnD remove zone.
- **Important symbols/config:** `blockingHoverFocus`, `interceptedPosition` to suppress accidental hover focus; search-driven replace between `NormalPage` and `searchView`.
- **Dependencies:** `Header`, `VerticalStackView`, `KickoffListView`, `Kicker.KAStatsFavoritesModel`, `PlasmaExtras.PlaceholderMessage`.
- **Integration role:** Main runtime container for expanded kickoff UX.
- **Risks:** Complex state transitions (search text, hover interception, stack busy) are regression-prone; typo-like duplicated activation check in `StackView.status` condition merits scrutiny.
- **Study notes:** Follow three flows: expand/collapse reset, search transitions, DnD remove-from-favorites.

## `Header.qml`
- **Purpose:** Top heading with user avatar/info, search field, configure button, and pin toggle.
- **Important symbols/config:** `searchText` alias; `tabSetFocus()` helper; binding `kickoff.searchField`; pin toggles `hideOnWindowDeactivate`.
- **Dependencies:** `KCoreAddons.KUser`, `KirigamiComponents.AvatarButton`, `PlasmaExtras.SearchField`, KCM launcher.
- **Integration role:** Primary command entry (search) and focus-chain anchor between header/central/footer.
- **Risks:** High coupling to `kickoff` global focus references; directional key logic differs for RTL and pane swap, easy to break.
- **Study notes:** Search field `Keys.forwardTo` includes special handling for `ListOfGridsView`.

## `HorizontalStackView.qml`
- **Purpose:** Reusable horizontally animated `StackView` wrapper.
- **Important symbols/config:** `reverseTransitions`, `movementTransitionsEnabled`; custom enter/exit `NumberAnimation` on `x` + `opacity`.
- **Dependencies:** Qt Quick Templates, Kirigami durations.
- **Integration role:** Used by `NormalPage` to switch `ApplicationsPage`/`PlacesPage`.
- **Risks:** `clip: busy` can hide content unexpectedly during long transitions if stack stays busy.
- **Study notes:** Mirroring-aware transition direction logic is centralized here.

## `KickoffDropArea.qml`
- **Purpose:** Core drag-drop logic for reordering favorites, adding dropped URLs, keyboard row movement shortcuts, and autoscroll during drag.
- **Important symbols/config:** required `targetView`; `dragMoves` rollback history; `onPositionChanged` reorder; `onExited` undo; `Ctrl+Shift+Arrow` shortcuts.
- **Dependencies:** `kickoff.dragSource`, `view.model.moveRow/addFavoriteTo`, `Plasmoid.immutability`.
- **Integration role:** Shared drop behavior for list/grid wrappers and DnD UX consistency.
- **Risks:** Uses `view` identifier though required prop is `targetView`; relies on inherited IDs from caller context and may be brittle; reorder rollback can misbehave if model mutates concurrently.
- **Study notes:** Verify runtime scoping of `view` vs `targetView` in each embedding context.

## `KickoffGridDelegate.qml`
- **Purpose:** Grid tile presentation for app/favorite entries.
- **Important symbols/config:** Large icon + two-line centered label; optional “New!” badge; `descriptionVisible=false`; uses base delegate actions/drag.
- **Dependencies:** `AbstractKickoffItemDelegate`, `Kirigami.Badge`, `KickoffSingleton`.
- **Integration role:** Visual delegate for `KickoffGridView` and nested grids.
- **Risks:** Label height heuristic (`lineCount===1 ? 2x`) may clip atypical fonts/translations.
- **Study notes:** Removal placeholder swaps icon to `list-remove` and hides labels.

## `KickoffGridView.qml`
- **Purpose:** Grid container with highlight, keyboard navigation (ARIA-like), wheel support, scrollbar, and state reset.
- **Important symbols/config:** `columns/rows` calculations; width centering logic with possible scrollbar; custom key handling incl. `Ctrl+H/J/K/L`; `Keys.onMenuPressed`.
- **Dependencies:** `KickoffGridDelegate`, `PlasmaExtras.Highlight`, `Kirigami.WheelHandler`, `PC3.ScrollBar`.
- **Integration role:** Main grid engine reused in favorites/apps/section views.
- **Risks:** PageUp/PageDown index search loops are linear and potentially costly; custom navigation may diverge from standard behavior.
- **Study notes:** `keyNavigationEnabled=false` means all keyboard behavior lives in this file.

## `KickoffListDelegate.qml`
- **Purpose:** Row-style delegate for sidebar/content/search lists with optional compact mode and optional description line.
- **Important symbols/config:** `compact` from config; description visibility rules tied to search group and `appNameFormat`; separator loader for model separators.
- **Dependencies:** `AbstractKickoffItemDelegate`, `KickoffSingleton`, `Plasmoid.configuration`.
- **Integration role:** Default list rendering across sidebar/apps/search/places.
- **Risks:** Description visibility conditions are complex and model-group-name dependent (`Applications`, `System Settings` string checks).
- **Study notes:** Separator entries are real delegates; navigation code in views explicitly skips them.

## `KickoffListView.qml`
- **Purpose:** List container with section headers, keyboard navigation, wheel tracking, optional section-drilldown signal, and launch-on-enter debounce.
- **Important symbols/config:** `mainContentView`, `hasSectionView`; `showSectionViewRequested`; `launchMatchTimer` for async search queries.
- **Dependencies:** `KickoffListDelegate`, `PlasmaExtras.ListSectionHeader`, `kickoff.runnerModel`.
- **Integration role:** Central list engine for sidebar, apps list, places list, and search results.
- **Risks:** `reuseItems=false` avoids model-switch bugs but may hurt performance; delayed enter behavior tied to query matching can feel inconsistent.
- **Study notes:** Check interaction between `onCountChanged`, focus state, and current index persistence.

## `KickoffSingleton.qml`
- **Purpose:** Shared singleton for reusable data sources and UI metrics (line SVGs, delegate-derived sizes, font metrics).
- **Important symbols/config:** `powerManagement` datasource; `lineSvg`; `gridCellSize`; `compactListDelegateHeight`; hidden delegate instances for measurement.
- **Dependencies:** `P5Support.DataSource`, `KSvg`, `KickoffGridDelegate`, `KickoffListDelegate`.
- **Integration role:** Central metric/provider object referenced across many QML files.
- **Risks:** Singleton shared by all instances; measurement delegates depend on assumptions about fonts/config defaults.
- **Study notes:** Build marks this as singleton; do not instantiate manually elsewhere.

## `LeaveButtons.qml`
- **Purpose:** Footer system/session actions toolbar with adaptive collapse into overflow menu.
- **Important symbols/config:** computed `__layout` (collapse decisions); `FilteredModel` proxy filtering by `systemFavorites`; two overflow button variants for layout calculation.
- **Dependencies:** `Kicker.SystemModel`, `KItemModels.KSortFilterProxyModel`, `PlasmaExtras.Menu`, `Plasmoid.configuration`.
- **Integration role:** Executes power/session commands and manages responsive footer action presentation.
- **Risks:** `String(...).includes(favoriteId)` matching can false-positive on substrings; dynamic layout logic is dense and sensitive to implicit width changes.
- **Study notes:** `primaryActions===3` (“all primary”) alters overflow visibility semantics.

## `ListOfGridsView.qml`
- **Purpose:** “All apps as grouped grids” mode: list sections each hosting an inner grid delegate.
- **Important symbols/config:** `gridModel` required; outer model uses `gridModel.sections`; per-section proxy filters by `group`.
- **Dependencies:** `KickoffListView`, `ListOfGridsViewDelegate`, `KItemModels.KSortFilterProxyModel`.
- **Integration role:** Alternative to plain list/grid for applications display mode.
- **Risks:** Nested list+grid focus/hover interactions are complex; filtering by localized/variable `group` strings can be fragile.
- **Study notes:** Trigger maps filtered row back to source model before invoking app launch.

## `ListOfGridsViewDelegate.qml`
- **Purpose:** Embeds a `KickoffGridView` as a list delegate for one section.
- **Important symbols/config:** exposes synthetic `action.triggered()` for compatibility with list expectations; section-level highlight shown only for current section.
- **Dependencies:** `KickoffGridView`, `KickoffGridDelegate`, `PlasmaExtras.Highlight`.
- **Integration role:** Bridge between list semantics and nested grid interaction.
- **Risks:** Parent view coupling (`parentView` + `movedWithKeyboard`) is brittle; typo in comments suggests historical complexity.
- **Study notes:** Mouse movement in child delegates updates parent list current index to keep section selection synced.

## `Messages.sh`
- **Purpose:** i18n extraction helper script.
- **Important symbols/config:** Runs `$XGETTEXT` over `*.qml`, `*.js`, `*.cpp` to produce kickoff POT file.
- **Dependencies:** gettext tooling and KDE translation workflow (`$podir`).
- **Integration role:** Translation maintenance support.
- **Risks:** `find` command unquoted glob style is simple but can include unintended files in unusual trees.
- **Study notes:** No runtime impact.

## `NormalPage.qml`
- **Purpose:** Non-search main body: horizontal stack between Applications and Places plus shared footer.
- **Important symbols/config:** `preferredSideBarWidth` computed from footer/app page; `reverseTransitions` based on tab index.
- **Dependencies:** `HorizontalStackView`, `ApplicationsPage`, `PlacesPage`, `Footer`.
- **Integration role:** Core non-search navigation shell under `FullRepresentation`.
- **Risks:** Tab-index assumptions (`0/1`) hardcoded; replacing with component instance vs component definition differs between first and second page paths.
- **Study notes:** Binds `kickoff.footer` for global focus/navigation coordination.

## `PlacesPage.qml`
- **Purpose:** Places tab: fixed sidebar categories and corresponding content models (computer/history/frequent).
- **Important symbols/config:** sidebar `ListModel` with translated labels; content model switch on sidebar index; laptop icon switch via power-management data.
- **Dependencies:** `BasePage`, `KickoffListView`, `KickoffSingleton.powerManagement`, `kickoff.{computerModel,recentUsageModel,frequentUsageModel}`.
- **Integration role:** Secondary top-level mode under `NormalPage`.
- **Risks:** Sidebar indexes tightly coupled to switch statement and model ordering; dynamic icon tweak depends on datasource availability.
- **Study notes:** Similar kickoff sideBar/contentArea bindings to `ApplicationsPage`, but `contentArea` binding targets item directly.

## `SectionView.qml`
- **Purpose:** Compact section picker grid for quick jump within applications.
- **Important symbols/config:** `currentSection`, `parentView`, `hideSectionViewRequested(index)`; computes cell size from parent implicit width.
- **Dependencies:** `KickoffGridView`, `PC3.AbstractButton`, `Plasmoid.configuration.applicationsDisplay`.
- **Integration role:** Drilldown navigation helper invoked from section headers/list-of-grids.
- **Risks:** Startup lookup uses exact display-string match; localization/casing inconsistencies may miss initial positioning.
- **Study notes:** Returns different destination index for grid vs list modes.

## `VerticalStackView.qml`
- **Purpose:** Reusable vertically animated `StackView` wrapper.
- **Important symbols/config:** `reverseTransitions`, `movementTransitionsEnabled` (default false), enter/exit `y` and opacity animations.
- **Dependencies:** Qt Quick Templates, Kirigami units.
- **Integration role:** Used for content swaps in `FullRepresentation` and section transitions in app page.
- **Risks:** Disabled movement by default can create abrupt transitions unless explicitly enabled by callers.
- **Study notes:** Mirrors `HorizontalStackView` architecture with Y-axis motion.

## `config.qml`
- **Purpose:** Config module registration for plasmoid settings dialog.
- **Important symbols/config:** One category “General” loading `ConfigGeneral.qml`.
- **Dependencies:** `org.kde.plasma.configuration`.
- **Integration role:** Entry point for settings UI.
- **Risks:** Minimal; breakage only if source path/category metadata changes.
- **Study notes:** Simple mapping layer, no business logic.

## `main.qml`
- **Purpose:** Plasmoid root object; wires models, global shared properties, compact/full representations, sizing, context actions.
- **Important symbols/config:** `rootModel`, `runnerModel`, `computerModel`, usage models; pane swap/focus-chain helpers; drag source object; `backgroundMetrics`; `minimumGridRowCount`; compact representation custom button/drop-open behavior.
- **Dependencies:** Kicker models, Kirigami/Plasma UI, `Tools.js`, `FullRepresentation`, `KickoffListDelegate`.
- **Integration role:** Runtime hub for all pages/delegates; exposes `kickoff` global API consumed throughout QML tree.
- **Risks:** Very high coupling surface; many derived readonly properties depend on config and live sub-items; lifecycle ordering bugs can cascade widely.
- **Study notes:** Start system-level understanding here, then trace references to `kickoff.*` in child QML.

## `main.xml`
- **Purpose:** KConfig schema for Kickoff persistent settings.
- **Important symbols/config:** Defines defaults and meaning for icon/label/app display modes/sorting/pinning/sidebar swap/footer actions/new app highlighting, etc.
- **Dependencies:** KDE KConfig runtime + QML `Plasmoid.configuration`.
- **Integration role:** Contract between config UI and runtime behavior.
- **Risks:** Enum-like `Int` fields (`appNameFormat`, `primaryActions`, display modes) require synchronized assumptions across QML.
- **Study notes:** Use as authoritative source of config keys/defaults.

## `metadata.json`
- **Purpose:** Plugin metadata, localization strings, capabilities, identity.
- **Important symbols/config:** `KPlugin` fields; icon/name/description; bug URL; `X-Plasma-API-Minimum-Version: 6.0`; provides `org.kde.plasma.launchermenu`.
- **Dependencies:** Plasma plugin loader/metadata system.
- **Integration role:** Packaging/discovery descriptor; no direct UI logic.
- **Risks:** Metadata drift (wrong API min/version/provides) affects discoverability/compatibility, not in-session behavior.
- **Study notes:** Confirms component ownership and supported platform contract.

