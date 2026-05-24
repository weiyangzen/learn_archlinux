# Research: sources/desktop/systemsettings/app/qml/HamburgerMenuButton.qml

Source group: `group-017547-b7d18e0b7d26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/systemsettings/app/qml/CategoriesPage.qml`
- **Purpose:** Main sidebar category/search page for System Settings; renders searchable category list, header controls, and empty-search placeholder.
- **Important symbols/configuration:** `searchMode` (`searchField.text.length > 0`), `Binding` for `categoryView.currentIndex` to `systemsettings.activeSearchRow/activeCategoryRow`, custom header height pixel-rounded with `systemsettings.devicePixelRatio`, `__placeholder` `Loader` to avoid `ScrollablePage` reparenting side effects.
- **Dependencies:** Qt Quick/Controls/Layout, Kirigami (`ScrollablePage`, `SearchField`, `PlaceholderMessage`), local `CategoryItem`, local `HamburgerMenuButton`, `org.kde.systemsettings` singleton/models.
- **Integration role:** Entry point list UI that drives module loading via `systemsettings.loadModule(model.index(...))`; coordinates with `root.pageStack` to reveal second column when needed.
- **Risks:** Heavy implicit coupling to backend roles (`isCategory`, `isKCM`, `depth`, `iconName`, `categoryDisplayRole`); keyboard navigation is complex and regression-prone; `showArrow` logic assumes `rowCount(modelIndex) > 1` as subcategory signal.
- **Study notes:** Verify backend model role contract and `active*Row` synchronization rules; test RTL key behavior and search/no-result transitions.

### `sources/desktop/systemsettings/app/qml/CategoryItem.qml`
- **Purpose:** Reusable delegate component for category/subcategory rows with icon+title, optional default-indicator badge, optional auxiliary action control, and optional arrow.
- **Important symbols/configuration:** Required props `showDefaultIndicator`, `auxiliaryAction`; computed `selected`; `Loader` switches between auxiliary `ToolButton` and `Switch` based on `QAction`-like fields (`visible`, `enabled`, `checkable`, `checked`).
- **Dependencies:** Qt Quick Controls/Layout, Kirigami (`IconTitleSubtitle`, `Badge`, `Icon`), global `systemsettings` helper `actionIconName(...)`.
- **Integration role:** Shared delegate used by both category and subcategory lists; encapsulates accessibility and action rendering logic consistently.
- **Risks:** Strong dynamic dependency on `auxiliaryAction` shape (QtObject treated like `QAction`); null-safe optional chaining reduces crashes but can hide backend contract issues; visual states for selected/pressed/focus could diverge across styles.
- **Study notes:** Confirm where `showDefaultIndicator`/`auxiliaryAction` are supplied and whether all model items provide consistent action metadata.

### `sources/desktop/systemsettings/app/qml/HamburgerMenuButton.qml`
- **Purpose:** Reusable menu button that opens the action menu from current global coordinates.
- **Important symbols/configuration:** `checkable`, `checked: systemsettings.actionMenuVisible`, `onToggled` calls `systemsettings.showActionMenu(mapToGlobal(0, height))`.
- **Dependencies:** QtQuick Controls 2.15, Kirigami units (tooltip delay), `org.kde.systemsettings`.
- **Integration role:** Used in both category and subcategory headers to expose app actions in compact/mobile-like layouts.
- **Risks:** One-way behavior only on `checked == true`; expected close/reset path depends on backend (`actionMenuVisible`) staying authoritative.
- **Study notes:** Validate backend emits menu visibility changes reliably so button checked state never desynchronizes.

### `sources/desktop/systemsettings/app/qml/IntroPage.qml`
- **Purpose:** Static intro/splash-like branding panel (Plasma + System Settings headings/icons).
- **Important symbols/configuration:** `Rectangle` with `Kirigami.Theme.backgroundColor`, centered `RowLayout`, Plasma SVG via `Qt.resolvedUrl(...)`, fixed heading levels.
- **Dependencies:** QtQuick 2.5, Layouts 1.1, Kirigami 2.5.
- **Integration role:** Likely shown when no module page is active or as initial content area companion to sidebar.
- **Risks:** Uses older import versions vs other files; branding asset path is hardcoded to qrc location.
- **Study notes:** Confirm where/when this page is mounted and whether mixed Kirigami/Qt import versions are intentional for compatibility.

### `sources/desktop/systemsettings/app/qml/Main.qml`
- **Purpose:** Root sidebar container item composing `SideBarItem` and visual separators/header filler.
- **Important symbols/configuration:** Exposes `headerHeight` for C++ backend, enables `LayoutMirroring` for RTL globally, uses two `Kirigami.Separator`s with header-relative anchoring/pixel rounding.
- **Dependencies:** QtQuick 2.15, Kirigami 2.20, local `SideBarItem`, global `systemsettings.devicePixelRatio`.
- **Integration role:** Bridges sidebar geometry to host UI, ensures header/separator visuals align with current page header.
- **Risks:** Several bindings depend on `sideBar.pageStack.currentItem?.header.height`; missing headers or timing changes can affect layout heights.
- **Study notes:** Check consumers of exported `headerHeight` and verify separator math under fractional scaling and RTL.

### `sources/desktop/systemsettings/app/qml/SideBarItem.qml`
- **Purpose:** Kirigami `ApplicationItem` managing the two-column sidebar navigation (`CategoriesPage` + `SubCategoryPage`).
- **Important symbols/configuration:** `wideScreen` heuristic (`pageStack.depth > 1 && systemsettings.width > gridUnit*70`), `pageStack.initialPage`, dynamic `defaultColumnWidth`, alias `searchMode`, exported `headerHeight`.
- **Dependencies:** QtQuick 2.15, Kirigami 2.20, local `CategoriesPage` and `SubCategoryPage`, `systemsettings.width`.
- **Integration role:** Central navigation shell deciding single vs split column behavior and hosting page stack transitions.
- **Risks:** Screen-mode logic combines depth and width, so behavior can shift during navigation; assumes backend `systemsettings.width` reflects effective UI width accurately.
- **Study notes:** Validate UX around threshold crossing/resizes and page stack depth transitions.

### `sources/desktop/systemsettings/app/qml/SubCategoryPage.qml`
- **Purpose:** Secondary list page for subcategories/modules beneath a selected top-level category.
- **Important symbols/configuration:** Header switches between back button (narrow mode) and heading (wide mode); `subCategoryView.model = systemsettings.subCategoryModel`; `onCountChanged` pushes/pops page stack based on item count; `Connections` reacts to `activeSubCategoryRow`.
- **Dependencies:** QtQuick/Controls/Layout, Kirigami, local `HamburgerMenuButton` and `CategoryItem`, `org.kde.systemsettings`.
- **Integration role:** Handles deeper navigation state and focus movement, including keyboard escape/left-right behavior and automatic page-stack synchronization.
- **Risks:** Navigation logic is stateful and duplicated across handlers (`onCountChanged`, `onActiveSubCategoryRowChanged`), increasing edge-case risk; delegate `onFocusChanged` block contains unusual labeled statement syntax (`onCurrentIndexChanged:`) that looks accidental and harms readability.
- **Study notes:** Trace all page stack mutations with backend row changes; verify the delegate focus handler intent and consider cleanup for maintainability.

