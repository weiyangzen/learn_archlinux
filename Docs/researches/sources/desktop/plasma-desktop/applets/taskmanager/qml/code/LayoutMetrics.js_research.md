# Research: sources/desktop/plasma-desktop/applets/taskmanager/qml/code/LayoutMetrics.js

Source group: `group-011762-611982aa00cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/applets/taskmanager/qml/code/LayoutMetrics.js`

**Purpose**
- Centralizes sizing/margin/capacity math for Task Manager delegates (icon-only and text modes, horizontal/vertical panels, popup sizing).
- Encodes heuristics to balance density vs readability (e.g., `preferredMaxWidth()`, `optimumCapacity()`).

**Important symbols / configuration**
- Constants: `iconMargin`, `labelMargin`.
- Margin helpers: `horizontalMargins()`, `verticalMargins()`, `adjustMargin()`.
- Capacity/striping: `maxStripes()`, `optimumCapacity(width, height)`.
- Size policy: `preferredMinWidth/MaxWidth`, `preferredMinHeight/MaxHeight`, `preferredHeightInPopup()`, `preferredMinLauncherWidth()`.
- Text thresholds: `spaceRequiredToShowText()`, `maximumContextMenuTextWidth()`.
- Key config inputs:
  - `tasks.plasmoid.pluginName` (`org.kde.plasma.icontasks` path changes spacing behavior).
  - `tasks.plasmoid.configuration.iconSpacing`, `maxStripes`, `taskMaxWidth`.
  - `tasks.vertical`, `tasks.iconsOnly`, `tasks.width/height`.

**Dependencies**
- Kirigami units (`Kirigami.Units.*`) for spacing and icon-size baselines.
- Runtime QML context objects: `tasks`, `taskFrame` (not defined in this file; injected by surrounding QML).

**Integration role**
- Called by task delegate/layout QML to compute preferred/min/max dimensions and packing behavior.
- Influences when labels appear, how many tasks fit before grouping, and visual width limits on tall panels.

**Risks / edge cases**
- Division/ratio sensitivity around small dimensions (`adjustMargin` scales by `small/available`; if `available` becomes very small, outputs can swing sharply).
- `preferredMaxWidth()` returns `0` when `tasks.width`/`height` is `0` in icon-only startup states; callers must tolerate transient zero sizes.
- Heuristic constants (`20..50px` lane logic, `*1.2/1.6/2`) are tuned assumptions and may not generalize across themes/fonts.
- TODO indicates font-descender handling is approximate (`preferredMinHeight()` adds hardcoded `+4`).

**Study notes**
- The most behavior-heavy path is horizontal + text mode in `preferredMaxWidth()`.
- `maxStripes()` and `optimumCapacity()` are the key density controls; review together with grouping policy in task model/delegate.

---

## `sources/desktop/plasma-desktop/applets/taskmanager/qml/code/TaskTools.js`

**Purpose**
- Utility library for task activation/navigation behavior:
  - Mouse wheel task cycling.
  - Group activation policy.
  - Prefix resolution for themed assets by panel edge.
  - Lazy group dialog creation.

**Important symbols / configuration**
- Global mutable: `taskManagerInstanceCount` (shared across instances via `.pragma library`).
- Core actions:
  - `activateNextPrevTask(anchor, next, wheelSkipMinimized, wheelEnabled, tasks)`.
  - `activateTask(index, model, modifiers, task, plasmoid, tasks, windowViewAvailable)`.
  - `groupTopTask(childTaskList, attribute, tasks)`.
  - `createGroupDialog(visualParent, tasks)`.
- Visual/group policy switches via `plasmoid.configuration.groupedTaskVisualization`:
  - `0`: cycle group windows.
  - `1`: child tooltips.
  - `2`: Window View (if available).
  - fallback: group dialog list.
- Other behavior flags:
  - `minimizeActiveTaskOnClick`, `wheelSkipMinimized`, `wheelEnabled`.
  - Shift-click triggers `requestNewInstance`.

**Dependencies**
- Imports:
  - `org.kde.taskmanager` (`TaskManager.AbstractTasksModel` roles, model operations).
  - `org.kde.plasma.core` (`PlasmaCore.Types` for edge prefixes).
- Heavy reliance on `tasks.tasksModel` API (`requestActivate`, `requestToggleMinimized`, `rowCount`, `makeModelIndex`, role-based `data`).
- Uses QML globals like `Qt.ShiftModifier`.

**Integration role**
- Sits between UI events (click/wheel/hover) and task model requests.
- Encapsulates grouped-task UX mode decisions and active-window switching semantics.
- Provides prefix arrays (`taskPrefix`, `taskPrefixHovered`) for stateful asset lookup by panel edge.

**Risks / edge cases**
- Function comment already flags performance concern in wheel navigation (“convoluted and costly”); repeated scanning of delegates/model can be expensive with many tasks.
- Iteration uses `tasks.taskList.children.length - 1`; assumes trailing non-task child sentinel/layout item.
- Behavior depends on model roles possibly being `undefined` (handled in `groupTopTask`, but still logic-sensitive).
- Shared global `taskManagerInstanceCount` can couple behavior across multiple plasmoid instances.

**Study notes**
- For behavior debugging, start with `activateTask()` branches (group vs non-group) and `groupedTaskVisualization`.
- For scroll behavior issues, trace `activateNextPrevTask()` with `wheelEnabled===2` (TaskOnly) and group-parent handling first.

