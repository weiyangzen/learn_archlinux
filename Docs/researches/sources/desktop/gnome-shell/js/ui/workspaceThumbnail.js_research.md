# Research: sources/desktop/gnome-shell/js/ui/workspaceThumbnail.js

Source group: `group-010245-f3519eac495f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/js/ui/workspaceThumbnail.js`
- **Purpose:** Implements workspace thumbnail UI in Overview, including per-window clones, drag/drop targeting, dynamic workspace insertion/removal visuals, and thumbnail indicator/animation orchestration.
- **Important symbols/configuration:**
- `MAX_THUMBNAIL_SCALE`, `RESCALE_ANIMATION_TIME`, `SLIDE_ANIMATION_TIME`, `WORKSPACE_CUT_SIZE`, `WORKSPACE_KEEP_ALIVE_TIME`, `NUM_WORKSPACES_THRESHOLD`.
- `PrimaryActorLayout`: size requests are based on one “primary” actor while still using fixed allocation.
- `WindowClone`: wraps `Clutter.Clone` of a real window, tracks attached dialogs, supports DND (`drag-begin/cancelled/end`) and click selection.
- `ThumbnailState`: explicit lifecycle state machine (`NEW` → `EXPANDING` → `EXPANDED` → `ANIMATING_IN` … and removal path).
- `WorkspaceThumbnail`: owns clones for one `Meta.Workspace` + monitor; handles add/remove/minimize/monitor-move events and drop acceptance.
- `ThumbnailsBox`: container/state machine for all thumbnails, placeholder logic for workspace creation by drag, scale/layout math, indicator animation.
- **Dependencies:**
- GNOME platform libs: `Clutter`, `St`, `Meta`, `Shell`, `Gio`, `GLib`, `Graphene`, `GObject`.
- Internal modules: `dnd.js`, `main.js`, `workspace.js`, `util.js`, `signalTracker.js`.
- Settings schema `org.gnome.mutter` (`dynamic-workspaces`).
- **Integration role:**
- Receives drag events from overview DND monitors and delegates to `WorkspaceThumbnail`.
- Coordinates with `Main.overview` drag lifecycle and `Main.wm` workspace/window operations.
- Tracks workspace manager/display signals to stay in sync with dynamic workspace count and monitor changes.
- **Risks / edge cases:**
- Complex async state transitions (`LaterType.BEFORE_REDRAW` + multiple animation callbacks) can stall if state counters desync.
- Window creation race is handled with idle retry; still timing-sensitive around compositor-private availability.
- Heavy signal wiring across many windows/workspaces; cleanup correctness is crucial to avoid stale references.
- Placeholder/index behavior during drag-created workspace insertion is subtle and sensitive to reorder timing.
- **Study notes:**
- Trace `_updateStates()` first; it is the central animation/state pipeline.
- Then read `handleDragOver()/acceptDrop()` in `ThumbnailsBox` and `handleDragOverInternal()/acceptDropInternal()` in `WorkspaceThumbnail`.
- Finally inspect `vfunc_allocate()` for scale/spacing/RTL/indicator interpolation behavior.

### `sources/desktop/gnome-shell/js/ui/workspacesView.js`
- **Purpose:** Manages workspace views across primary/secondary monitors in Overview, including fit modes, transitions, scrolling/swipe navigation, keyboard/scroll interactions, and thumbnail/workspace composition on secondary monitors.
- **Important symbols/configuration:**
- Constants: `WORKSPACE_SWITCH_TIME`, `WORKSPACE_MIN_SPACING`, `WORKSPACE_MAX_SPACING`, `WORKSPACE_INACTIVE_SCALE`, `SECONDARY_WORKSPACE_SCALE`.
- `FitMode`: `SINGLE` vs `ALL`.
- `WorkspacesViewBase`: shared base for drag-mode and overview-adjustment reactions.
- `WorkspacesView`: primary logic for workspace list lifecycle, layout interpolation between fit modes, visibility culling, and active workspace syncing.
- `ExtraWorkspaceView`: single workspace representation for secondary displays when workspaces are primary-only.
- `SecondaryMonitorDisplay`: owns secondary monitor thumbnails + workspace view; animates thumbnail visibility/opacity/scale by overview state.
- `WorkspacesDisplay`: top-level orchestrator; sets up per-monitor views, swipe tracker, key/scroll handling, restacking sync.
- **Dependencies:**
- GNOME libs: `Clutter`, `St`, `Meta`, `Shell`, `Mtk`, `Gio`, `GObject`.
- Internal: `layout.js`, `main.js`, `overviewControls.js`, `swipeTracker.js`, `util.js`, `workspace.js`, `workspaceThumbnail.js`.
- Settings schema `org.gnome.mutter` (`workspaces-only-on-primary`).
- **Integration role:**
- Bridges global workspace manager/window manager state into animated overview UI.
- Uses shared `scrollAdjustment` as the position source for workspace switching and indicator sync.
- Coordinates overview state transitions (window picker/app grid) with workspace layout/opacity/scale behavior.
- **Risks / edge cases:**
- Multiple simultaneous drivers (`scrollAdjustment`, swipe gesture, WM switch signals, overview transitions) can race if transitions are not canceled/ordered correctly.
- Workspace add/remove/reorder logic is index-sensitive; destruction/replacement loops must stay consistent with manager order.
- Visibility optimization (`only active +/-1` in single-fit idle) can hide content unexpectedly if animation/gesture flags are wrong.
- Secondary monitor behavior depends on settings and primary index; monitor topology changes can stress lifecycle correctness.
- **Study notes:**
- Start with `WorkspacesDisplay` event flow (`prepareToEnterOverview`, swipe begin/update/end, active switch).
- Then map `WorkspacesView.vfunc_allocate()` and fit-mode interpolation (`_getInitialBoxes`, `_getSpacing`, first-box helpers).
- Review secondary path separately (`SecondaryMonitorDisplay`) to understand thumbnail/workspace split and transition params.

### `sources/desktop/gnome-shell/js/ui/xdndHandler.js`
- **Purpose:** Adapts backend Xdnd events into GNOME Shell’s internal drag-monitor + actor-delegate drag-over pipeline, including cursor-window clone handling when window group visibility changes.
- **Important symbols/configuration:**
- `XdndHandler` (`Signals.EventEmitter`) listens to backend DND signals: `dnd-enter`, `dnd-position-change`, `dnd-leave`.
- `_cursorWindowClone`: clone of override-redirect cursor window when `global.window_group` is hidden (e.g., overview).
- `_dummy`: fallback invisible actor used as drag actor when no cursor clone exists.
- `_onPositionChanged`: runs global drag monitors first, then bubbles through picked actor parents calling `_delegate.handleDragOver(...)`.
- **Dependencies:**
- GNOME libs: `Clutter`.
- Internal: `signals.js`, `dnd.js`, `main.js`.
- Global shell objects: `global.backend.get_dnd()`, `global.stage`, `global.window_group`.
- **Integration role:**
- Acts as external drag source (`source: this`) consumed by the same DND infrastructure as internal drags.
- Enables thumbnail/workspace targets to react to external drags consistently via `handleDragOver`.
- **Risks / edge cases:**
- Cursor-window detection uses “last window actor + override-redirect” heuristic (`FIXME` in code), potentially fragile.
- Frequent position-change processing may be hot-path sensitive (pick + monitor iteration + parent walk each event).
- Correct cleanup on leave is critical; stale clone/handlers would leak UI actors or stale behavior.
- **Study notes:**
- Follow the dispatch order in `_onPositionChanged` (drag monitors before delegate bubbling).
- Cross-reference with `workspaceThumbnail.js` drag-over handlers to see end-to-end external drop behavior.

