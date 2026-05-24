# Research: sources/desktop/plasma-desktop/desktoppackage/contents/activitymanager/ActivityManager.qml

Source group: `group-011782-3e22dce2f230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/desktoppackage/contents/activitymanager/ActivityItem.qml`
- **Purpose:** Delegate/card UI for one activity (background, title/icon, status, drag/drop actions, and configure button).
- **Important symbols/configuration:**
  - Public API: `title`, `icon`, `hasWindows` aliases; `activityId`, `background`, `current`, `selected`.
  - Visual state machine: `plain`, `showingControls`, `dropAreasShown`.
  - `onBackgroundChanged` switches between color fallback (`backgroundColor`) and wallpaper thumbnail (`image://wallpaperthumbnail/...`).
  - Drag/drop actions call `ActivitySwitcher.Backend.dropMove()` / `dropCopy()`.
  - Configure action uses `KCMLauncher.openSystemSettings("kcm_activities", root.activityId)`.
- **Dependencies:** QtQuick; Kirigami units/theme/icons; Plasma components/extras; `org.kde.plasma.activityswitcher` backend; `org.kde.kcmutils`; local `TaskDropArea.qml`; `static.js`.
- **Integration role:** Rendered by `ActivityList.qml` repeater; emits `clicked` to activate activity; collaborates with `static.js` to show one controls bar at a time.
- **Risks:**
  - `background[0]` assumes non-empty string; empty/invalid values may incorrectly hide fallback color.
  - Heavy visuals (wallpaper thumbnail + gradients + animations) can impact list performance on many items.
  - Drop UX depends on backend `dropEnabled`; if false, affordance disappears entirely.
- **Study notes:** Good example of QML delegate composition + local state transitions + backend command wiring.

### `sources/desktop/plasma-desktop/desktoppackage/contents/activitymanager/ActivityList.qml`
- **Purpose:** Scrollable list of running activities with filtering and keyboard selection helpers.
- **Important symbols/configuration:**
  - `filterString`, `selectedIndex`, `itemsWidth`.
  - Selection helpers: `_selectRelativeToCurrent`, `selectNext`, `selectPrevious`, `_updateSelectedItem`, `openSelected`.
  - Repeater binds each model row to `ActivityItem` fields (`id`, `name`, `iconSource`, `background`, `isCurrent`, `hasWindows`).
- **Dependencies:** QtQuick `Flickable`/`Repeater`; Kirigami spacing/animation timings; ActivitySwitcher backend model and `setCurrentActivity`.
- **Integration role:** Embedded by `ActivityManager.qml` inside `ScrollView`; receives filter text from `Heading`.
- **Risks:**
  - Assumes `itemAt(i)` is available/visible-checkable for all indexes.
  - `model` property on root is unused while repeater fetches backend model directly (possible drift/confusion).
  - `showSwitcherOnly` property currently not used in list logic.
- **Study notes:** Keyboard navigation intentionally wraps and skips invisible filtered delegates.

### `sources/desktop/plasma-desktop/desktoppackage/contents/activitymanager/ActivityManager.qml`
- **Purpose:** Top-level activity switcher panel (`FocusScope`) combining header, list, and bottom actions.
- **Important symbols/configuration:**
  - Signal: `closed()`.
  - `showSwitcherOnly` toggles header/bottom visibility.
  - Key handling on `activityBrowser`: `Esc` (clear search or close), arrows (move selection), Enter (activate selection).
  - “Create activity…” button gated by `KConfig.KAuthorized.authorize("plasma-desktop/add_activities")`.
- **Dependencies:** Plasma components `ScrollView`/`ToolButton`; Kirigami units; `KConfig` authorization; `KCMLauncher`; local `Heading.qml` and `ActivityList.qml`.
- **Integration role:** Container/orchestrator for the activity manager UI and close lifecycle.
- **Risks:**
  - Key routing may be sensitive to focus ownership (search field vs container).
  - Hardcoded width/unit scaling may need tuning across form factors.
- **Study notes:** This file is the control hub; child components remain mostly presentation/interaction delegates.

### `sources/desktop/plasma-desktop/desktoppackage/contents/activitymanager/Heading.qml`
- **Purpose:** Header row with title, search toggle/field, configure, and close controls.
- **Important symbols/configuration:**
  - `searchString` alias (`searchText.text`), `showingSearch`, `closeRequested`.
  - `focusSearch()` helper.
  - `onShowingSearchChanged` clears search text when search hides.
  - Configure button visibility uses `authorizeControlModule("kcm_activities")`.
- **Dependencies:** QtQuick + Layouts; Plasma components/extras (`SearchField`); Kirigami heading; `KCM.KCMLauncher`; `KConfig`.
- **Integration role:** Mounted by `ActivityManager`; drives filtering via bound `searchString`; emits close events upward.
- **Risks:**
  - `searchText.focus: true` may produce aggressive focus behavior.
  - Escape handling only collapses search here; outer handler also uses Escape, so behavior depends on acceptance/focus path.
- **Study notes:** Clean separation: header owns search UI state, parent consumes text and close signal.

### `sources/desktop/plasma-desktop/desktoppackage/contents/activitymanager/TaskDropArea.qml`
- **Purpose:** Reusable drop target overlay with optional action label and click/hover accessibility behavior.
- **Important symbols/configuration:**
  - Signals: `taskDropped(mimeData, modifiers)`, `clicked()`, `entered()`.
  - UI flags: `isHovered`, `actionVisible`, `topPadding`, `actionTitle`.
  - Uses `PlasmaExtras.Highlight` and centered `Text` for drag affordance.
- **Dependencies:** `org.kde.draganddrop` `DropArea`; Kirigami units/theme; Plasma extras.
- **Integration role:** Used twice in each `ActivityItem` (left: move, right: copy).
- **Risks:**
  - Overlay `MouseArea` + drag/drop handling can be interaction-sensitive if event propagation changes.
  - `enabled: true` and full-area capture may affect sibling interactions.
- **Study notes:** Centralizes DnD behavior, reducing duplicate logic in `ActivityItem`.

### `sources/desktop/plasma-desktop/desktoppackage/contents/activitymanager/WindowPreview.qml`
- **Purpose:** Simple draggable image preview mock (`window2.png`) with floating title pill (“Firefox”).
- **Important symbols/configuration:**
  - Static size/source; `Drag.active` bound to `mouseArea.drag.active`; draggable `title` item.
- **Dependencies:** QtQuick `Image`, `MouseArea`, drag API; Kirigami corner radius.
- **Integration role:** Likely demo/test artifact for drag visuals; no references shown in provided files.
- **Risks:**
  - Hardcoded text/source/size; not production-dynamic.
  - If unused, may become stale dead asset.
- **Study notes:** Useful as a minimal drag behavior reference pattern.

### `sources/desktop/plasma-desktop/desktoppackage/contents/activitymanager/static.js`
- **Purpose:** Shared singleton-style helper for activity-item hover/control-bar state.
- **Important symbols/configuration:**
  - `.pragma library` creates shared JS context.
  - `currentlyHoveredActivityItem` global tracks active card.
  - `showActivityItemActionsBar(activityItem)` resets previous item to `"plain"` then sets new one to `"showingControls"`.
- **Dependencies:** Imported by QML (`import "static.js" as S`).
- **Integration role:** Called from `TaskDropArea.onEntered` in `ActivityItem` to enforce one expanded controls bar at a time.
- **Risks:**
  - Global mutable state can outlive delegates; stale references are possible if items are destroyed/recreated unexpectedly.
  - Tight coupling to delegate state names (`plain`, `showingControls`).
- **Study notes:** Lightweight coordination mechanism; works but is fragile versus model/view churn.

