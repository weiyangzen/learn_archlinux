# Research: sources/desktop/plasma-desktop/applets/taskmanager/qml/ToolTipWindowMouseArea.qml

Source group: `group-011761-21b85d5657d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AudioStream.qml`
- **Purpose:** Renders the per-task audio indicator icon, including muted/playing state and optional click-to-mute interaction.
- **Important symbols/config:** `states` (`playing`, `muted`), delayed transition (`PauseAnimation` with `task.delayAudioStreamIndicator`), `toggleMuted()`, `Plasmoid.configuration.interactiveMute`, accessibility metadata.
- **Dependencies:** Expects parent `Task` context (`task`, `frame`, `iconBox`, `taskFrame`, `inPopup`), Kirigami sizing, Plasma highlight styling.
- **Integration role:** Created on-demand by `Task.qml` when audio streams exist and indicators are enabled.
- **Risks/study notes:** Layout is state-heavy (`horizontal`/`vertical`/`verticalIconsOnly`) and sensitive to parent geometry; check edge cases for tiny task sizes and RTL icon names.

### `ConfigAppearance.qml`
- **Purpose:** Appearance settings page for task manager KCM.
- **Important symbols/config:** `cfg_*` aliases and booleans (tooltips, audio indicators, interactive mute, tooltip controls, fill, stripes, width, icon spacing); `plasmaPaAvailable` gating audio features.
- **Dependencies:** `KCMUtils.SimpleKCM`, `Kirigami.FormLayout`, `Plasmoid.configuration`, dynamic component check for `PulseAudio.qml`.
- **Integration role:** Writes configuration keys read by `main.qml`, `Task.qml`, tooltip/audio UI, and layout logic.
- **Risks/study notes:** Manual radio init in `Component.onCompleted` avoids binding conflicts; verify consistency between `maxStripes` + `forceStripes` and runtime stripe calculation.

### `ConfigBehavior.qml`
- **Purpose:** Behavior settings page (grouping, sorting, click/wheel actions, filtering, attention, ordering).
- **Important symbols/config:** Large set of `cfg_*` aliases; sorting model maps to `TaskManager.TasksModel` enum values; warning message bound to `unhideOnAttention`.
- **Dependencies:** `TaskManager` enums, `DBusServiceWatcher` for KWin WindowView effect availability, `Plasmoid.pluginName/formFactor`.
- **Integration role:** Controls model behavior in `main.qml` and interaction logic in `Task.qml`/`MouseHandler.qml`.
- **Risks/study notes:** `cfg_sortingStrategy` is numeric enum value (not simple index), unlike many other options; maintainers must keep enum/index mapping aligned across QML/C++.

### `ContextMenu.qml`
- **Purpose:** Full task context menu with dynamic sections, window operations, launcher pinning, activities/desktops, media controls, and mute.
- **Important symbols/config:** `loadDynamicLaunchActions()`, dynamic `Qt.createQmlObject` menu items, nested menus (`virtualDesktopsMenu`, `activitiesDesktopsMenu`, `moreMenu`), `showAllPlaces` flow.
- **Dependencies:** `tasksModel` roles/actions, `TaskManagerApplet.Backend`, MPRIS model, `activityInfo`, `virtualDesktopInfo`, `Plasmoid` internal actions.
- **Integration role:** Instantiated from `main.qml`/`Task.qml` per task; central action hub for task/window/launcher operations.
- **Risks/study notes:** Complex runtime menu generation and many bindings/callbacks increase maintenance risk; watch lifecycle (`menu.destroy()` on close) and ensure no stale closures or duplicate signal connections.

### `GroupDialog.qml`
- **Purpose:** Popup window showing child tasks of a grouped task, with keyboard navigation and manual reorder support.
- **Important symbols/config:** `findActiveTaskIndex()`, `MouseHandler.moveRow()` (`Ctrl+Shift+Up/Down`), `DelegateModel` with `rootIndex`, `groupFilter.updateMaxTextWidth()`.
- **Dependencies:** `Task` delegate reuse, `tasksModel.move()`, `TaskManagerApplet.LayoutMetrics`, `Plasmoid.location/reverseMode`.
- **Integration role:** Created when hovering grouped tasks (via `MouseHandler.qml`/`TaskTools`), provides grouped-task selection UI.
- **Risks/study notes:** Width/height estimates use bounded sampling (first 20 items) for performance; could mis-estimate for large groups with long-tail title lengths.

### `GroupExpanderOverlay.qml`
- **Purpose:** Draws group-expander arrow overlay on grouped tasks.
- **Important symbols/config:** `visible: parent.model.IsGroupParent`, location-dependent states and `elementForLocation()`.
- **Dependencies:** `KSvg.SvgItem`, `Plasmoid.location`, parent `Task` geometry (`iconBox`).
- **Integration role:** Created by `Task.qml` for window tasks to indicate expandable groups.
- **Risks/study notes:** Pure visual helper; correctness depends on matching SVG element IDs in theme asset `widgets/tasks`.

### `MouseHandler.qml`
- **Purpose:** Handles drag/drop, hover activation, URL drop behavior, and wheel actions on the task list/group dialog.
- **Important symbols/config:** `ignoredItem` anti-jitter logic, manual sort drag moves (`tasksModel.move`), delayed activation timer, wheel mode 3 volume adjustment.
- **Dependencies:** `DropArea`, `tasksModel`, `tasks`, `TaskManagerApplet.TaskTools`, `pulseAudio.item`, `Plasmoid.configuration`.
- **Integration role:** Main input router wrapping the `TaskList` in `main.qml`.
- **Risks/study notes:** Wheel volume path writes directly to stream model and logs via `console.log`; check for noisy logs/perf and ensure `pulseAudio.item` availability in all wheel-enabled scenarios.

### `PipeWireThumbnail.qml`
- **Purpose:** Provides Wayland thumbnail source through PipeWire screencasting.
- **Important symbols/config:** `PipeWireSourceItem.nodeId` bound from `TaskManager.ScreencastingRequest.uuid`.
- **Dependencies:** `org.kde.pipewire`, `org.kde.taskmanager`.
- **Integration role:** Loaded by tooltip thumbnail logic on Wayland as fallback/primary preview path.
- **Risks/study notes:** Very thin wrapper; behavior depends almost entirely on plugin/runtime availability and `thumbnailSourceItem.winId` validity upstream.

### `PlayerController.qml`
- **Purpose:** Tooltip media control row (track/artist + previous/play-pause/next buttons).
- **Important symbols/config:** `isPlaying` derived from MPRIS status; icon mirroring for RTL; `ScrollableTextWrapper` usage for long text.
- **Dependencies:** `toolTipDelegate.playerData`, MPRIS enums, PlasmaComponents buttons.
- **Integration role:** Lazily loaded in `ToolTipInstance.qml` when media controls are enabled and relevant.
- **Risks/study notes:** Control enablement depends on nullable playerData; verify state transitions when player disappears mid-tooltip.

### `PulseAudio.qml`
- **Purpose:** Abstracts PulseAudio sink-input streams and app-to-stream matching logic for task-level audio features.
- **Important symbols/config:** `streamsForAppId`, `streamsForPid` (with parent PID fallback), `streamsForAppName` guarded by `pidMatches`, `streamsChanged` signal.
- **Dependencies:** `org.kde.plasma.private.volume` models (`SinkInputModel`, filter model), backend `parentPid()` lookup.
- **Integration role:** Loaded once in `main.qml`; consumed by `Task.qml`, wheel volume handling, and tooltip volume controls.
- **Risks/study notes:** Matching heuristics are intentionally layered and imperfect; multi-instance apps are a known ambiguity area, partially mitigated by `pidMatches` cache semantics.

### `ScrollableTextWrapper.qml`
- **Purpose:** Hover-triggered horizontal scroll wrapper for elided single-line text.
- **Important symbols/config:** `required property Text textItem`, delayed state switch (`Timer`), animated `x` transition to `"ShowRight"`.
- **Dependencies:** Generic QtQuick `MouseArea`/states/animation.
- **Integration role:** Used in media controller text lines to reveal overflowing track/artist names.
- **Risks/study notes:** Reparents provided `Text` item; any external assumptions about original parent/layout would break.

### `Task.qml`
- **Purpose:** Core delegate representing a task/launcher: rendering, activation, tooltip/context menu, drag-and-drop, audio/smart-launcher overlays, accessibility.
- **Important symbols/config:** `updateAudioStreams()`, `toggleMuted()`, `modelIndex()`, `updateMainItemBindings()`, multiple handlers (`TapHandler`, `Keys`, `DragHandler`), state-derived frame prefixes.
- **Dependencies:** Heavy coupling to `tasksRoot` globals (`tasksModel`, `backend`, `pulseAudio`, `mpris2Source`, `effectWatcher`, `taskInitComponent`), optional dynamic components (`AudioStream`, `GroupExpanderOverlay`, `SmartLauncherItem`).
- **Integration role:** Primary repeater delegate in `main.qml`; central bridge between model data and interactive UI.
- **Risks/study notes:** High complexity and many side effects/lifecycle paths; key regression hotspots are tooltip binding churn, dynamic object creation/destruction, and drag/move animation synchronization.

### `TaskBadgeOverlay.qml`
- **Purpose:** Notification badge overlay (smart launcher count) with icon cutout effect.
- **Important symbols/config:** `shiftBadgeDown` when audio indicator coexists, shader mask pipeline (`ShaderEffectSource` + `KGraphicalEffects.BadgeEffect`), capped display text at `9,999+`.
- **Dependencies:** Parent `icon`, `task.smartLauncherItem`, Kirigami badge and spacing.
- **Integration role:** Loaded through `iconBox` loader in `Task.qml` when badge counts are visible.
- **Risks/study notes:** Shader/mask update hooks on geometry changes are explicit; verify behavior on software renderer and rapid count updates.

### `TaskList.qml`
- **Purpose:** Grid layout container that computes stripe/row/column arrangement for tasks.
- **Important symbols/config:** `stripeCount` logic combining `maxStripes`, `forceStripes`, available size, and preferred task size; `animating` from `animationsRunning`.
- **Dependencies:** `Plasmoid.configuration`, `TaskManagerApplet.LayoutMetrics`, parent geometry.
- **Integration role:** Hosts repeated `Task` delegates and drives panel occupancy math in `main.qml`.
- **Risks/study notes:** Uses `children[0].implicit*` assumptions in stripe sizing; check behavior when count transitions around zero or delegates are not yet realized.

### `TaskProgressOverlay.qml`
- **Purpose:** Progress bar overlay for smart launcher progress on task buttons.
- **Important symbols/config:** `value: task.smartLauncherItem.progress`, themed frame prefix composition for progress+hover.
- **Dependencies:** `QtQuick.Templates.ProgressBar`, `KSvg.FrameSvgItem`, task theme prefix helpers.
- **Integration role:** Loaded on demand in `Task.qml` when smart-launcher progress is visible.
- **Risks/study notes:** Visual-only but theme-prefix concatenation is fragile if theme element naming changes.

### `ToolTipDelegate.qml`
- **Purpose:** Loader selecting single-window vs group tooltip content and binding active tooltip data from task model.
- **Important symbols/config:** `sourceComponent` switch by `isGroup`, `playerData` lookup, `blockingUpdates` guard, grouped `DelegateModel` size estimates.
- **Dependencies:** `tasksModel`, `ToolTipInstance`, `Mpris2Model`, `Plasmoid.configuration.showToolTips`.
- **Integration role:** Two instances in `main.qml` (`openWindowToolTipDelegate`, `pinnedAppToolTipDelegate`) reused by tasks.
- **Risks/study notes:** Tooltip activation depends on hover/visibility heuristics; pooled delegate sizing and rootIndex churn are likely areas for visual glitches.

### `ToolTipInstance.qml`
- **Purpose:** Renders one tooltip entry (header/title/subtext/thumbnail/album art/player controls/volume controls/close button).
- **Important symbols/config:** `title` normalization logic, `generateSubText()` integration, Wayland PipeWire/X11 thumbnail fallback chain, conditional player/volume loaders.
- **Dependencies:** `toolTipDelegate`, `tasksModel`, `virtualDesktopInfo`, `activityInfo`, `pulseAudio`, `backend.applicationCategories`.
- **Integration role:** Fundamental unit for both single and grouped tooltips.
- **Risks/study notes:** Complex conditional rendering and many loaders; race conditions around pooled items (`index == -1`) are explicitly mitigated and should stay preserved.

### `ToolTipWindowMouseArea.qml`
- **Purpose:** Mouse interaction layer inside tooltip previews (activate, close, context menu, hover highlight signaling).
- **Important symbols/config:** Required props (`modelIndex`, `winId`, `rootTask`), click-button switch behavior.
- **Dependencies:** `tasksModel`, `tasks` helper methods (`windowsHovered`, context menu creation).
- **Integration role:** Embedded by tooltip header/thumbnail loaders to make tooltip content actionable.
- **Risks/study notes:** `enabled: winId !== undefined` protects invalid entries; ensure `winId` typing remains consistent (`int|string`) across X11/Wayland.

### `config.qml`
- **Purpose:** Registers configuration dialog categories.
- **Important symbols/config:** Two `ConfigCategory` entries: `Appearance` -> `ConfigAppearance.qml`, `Behavior` -> `ConfigBehavior.qml`.
- **Dependencies:** `org.kde.plasma.configuration`.
- **Integration role:** Entry point for Task Manager configuration UI pages.
- **Risks/study notes:** Minimal; adding/removing categories here must match available QML pages.

### `main.qml`
- **Purpose:** Applet root composition and orchestration: model setup, layout, delegates, DnD, tooltips, context menus, audio, DBus integration.
- **Important symbols/config:** `TaskManager.TasksModel` bindings (filters/group/sort/launchers), helper functions (`windowsHovered`, `activateWindowView`, `createContextMenu`, `shouldBeMirrored`), `TaskList` + `Repeater`, `TriangleMouseFilter`.
- **Dependencies:** KDE Plasma APIs (`Plasmoid`, `TaskManager`, `DBus`, `Mpris`, `LayoutMetrics`, backend), local components (`Task`, `MouseHandler`, tooltips, menus, pulse audio, group dialog).
- **Integration role:** Central hub connecting config, model, and all per-task UI components.
- **Risks/study notes:** This is the integration hotspot; key study path is config key flow (`Plasmoid.configuration` -> model/UI behavior), plus lifecycle of singleton-ish objects (`tasksModel`, `pulseAudio`, `groupDialog`, `contextMenuComponent`) and multi-instance behavior (`taskManagerInstanceCount`).

