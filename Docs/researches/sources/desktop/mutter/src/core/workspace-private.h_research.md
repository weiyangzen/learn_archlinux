# Research: sources/desktop/mutter/src/core/workspace-private.h

Source group: `group-011646-056a49258716`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/core/window-private.h`

**Purpose**
- Private internal definition of Mutter’s managed window object (`MetaWindow`) and its core operations.
- Acts as the internal boundary between public window API (`meta/window.h`) and core/compositor/backend-specific behavior.

**Important symbols / configuration**
- Constants:
- `META_WINDOW_TITLEBAR_HEIGHT` (50)
- `MAX_UNMAXIMIZED_WINDOW_AREA` (`.8`) for auto-maximize/unmaximize heuristics.
- State/behavior enums:
- `MetaMoveResizeFlags`, `MetaMoveResizeResultFlags`, `MetaPlaceFlag`
- Placement types: `MetaPlacementGravity`, `MetaPlacementAnchor`, `MetaPlacementConstraintAdjustment`, `MetaPlacementState`
- Monitor/state control: `MetaWindowUpdateMonitorFlags`, `MetaWindowSuspendState`, `MetaWindowApplyFlags`
- `MetaSizeHints` mirrors X11 `XSizeHints` ABI layout (explicit compatibility note).
- `struct _MetaWindow`:
- Central state store: monitor/workspace links, geometry (`config`, `saved_rect`, `unconstrained_rect`, `buffer_rect`), struts, stacking, focus, compositor visibility, tiling/fullscreen/session-ish metadata, many bitfield flags.
- `struct _MetaWindowClass` vfunc table:
- Backend/protocol-specific hooks for manage/unmanage/focus/delete/ping, move-resize internals, monitor updates, coordinate transforms (`stage<->protocol`), stackability/focusability checks, Wayland surface access.

**Dependencies**
- Backend and monitor internals (`meta-logical-monitor-private.h`)
- Clutter input/events, compositor interfaces, Wayland types
- Window config and stacking internals (`core/stack.h`, `meta-window-config-private.h`)

**Integration role**
- Core coordination object used by workspace, stack, compositor, monitor, focus, tiling, fullscreen, and protocol translation codepaths.
- Provides both generic helpers and per-backend overridable hooks via class vfuncs.

**Risks**
- High state complexity: many interacting flags/queues can drift into inconsistent combinations.
- Mixed coordinate spaces (`frame`, `buffer`, `stage`, protocol coordinates) increase subtle geometry bugs risk.
- ABI-sensitive `MetaSizeHints` layout must remain stable for X11 interop.
- Async/event ordering hazards (queueing, focus updates, compositor visibility, grab ops).

**Study notes**
- Trace `meta_window_move_resize_internal()` and `meta_window_apply_config()` call chains first; these are central for geometry/state transitions.
- Map all vfunc implementers (X11/Wayland subclasses) to understand protocol-specific behavior.
- Track interactions with workspace work-area invalidation and monitor update paths.

---

## `sources/desktop/mutter/src/core/workspace-private.h`

**Purpose**
- Private workspace object layout and internal APIs for workspace/window membership, focus behavior, and work-area computation.

**Important symbols / configuration**
- `struct _MetaWorkspace` fields:
- Membership lists: `windows`, per-workspace `mru_list`
- Geometry/cache: `work_area_screen`, regions/edges caches, per-monitor data hash table
- Strut tracking: `builtin_struts`, `all_struts`, plus `work_areas_invalid`
- Mode bit: `showing_desktop`
- Core internal APIs:
- Membership changes (`add/remove/relocate windows`)
- Work-area APIs by logical monitor
- Focus selection helpers (`default_focus_*`)
- Region queries and invalidation entry points

**Dependencies**
- Depends directly on private window internals (`core/window-private.h`)
- Public workspace type API (`meta/workspace.h`)

**Integration role**
- Defines workspace as the aggregation layer between display/workspace-manager state and per-window visibility/focus/workarea decisions.

**Risks**
- Cache invalidation correctness is critical (`work_areas_invalid`, logical monitor hash lifecycle).
- Per-workspace MRU can diverge from global/user-perceived recency if updates are missed.
- Strut/region ownership and lifetime management is manual (linked lists + free paths).

**Study notes**
- Keep this header paired with `workspace.c`; most behavior is cache lifecycle + focus policy.
- Cross-check where `mru_list` is updated outside add/remove (activation/focus transitions).

---

## `sources/desktop/mutter/src/core/workspace.c`

**Purpose**
- Implements workspace lifecycle, activation/switching, focus fallback policy, and strut-based work-area/edge computation.

**Important symbols / configuration**
- GObject properties/signals:
- Properties: `n-windows`, `workspace-index`, `active`
- Signals: `window-added`, `window-removed`
- Internal cache type:
- `MetaWorkspaceLogicalMonitorData` stores per-monitor region + work area.
- Work-area pipeline (`ensure_work_areas_validated`):
1. Aggregate struts (`builtin` + window struts)
2. Build monitor/screen spanning regions
3. Compute clipped work areas
4. Enforce sanity floor via `MIN_SANE_AREA` (100)
5. Build edge caches for snapping/resistance
- Activation path:
- `meta_workspace_activate_with_focus()` handles sound, a11y notification, compositor direction animation, drag-in-progress behavior, and final focus resolution.
- Focus policy:
- Uses MRU, ancestor traversal, pointer-based selection depending on focus mode and mouse mode.
- Includes guard logic for async/global-active focus clients (`meta_window_is_focus_async`).

**Dependencies**
- Backend/context/monitor manager, cursor tracker, compositor internals
- Region geometry helpers (`core/boxes-private.h`)
- Workspace-manager layout calculations
- Preferences (`meta/prefs.h`) and accessibility via Clutter/ATK

**Integration role**
- Operational hub connecting workspace manager, window objects, compositor transitions, monitor layout, and user focus policy.

**Risks**
- Performance: repeated full-window scans (`meta_display_list_windows`, list traversals) can be costly under many windows.
- Cache coherence: missed invalidation could produce stale work areas/edges and bad constraints.
- API side-effect risk: `meta_workspace_set_builtin_struts()` mutates passed-in strut rects before copying.
- Focus race sensitivity: use of `META_CURRENT_TIME` is explicitly warned as potentially incorrect.
- Existing code comment notes a likely bug/mismatch in move-during-workspace-switch comment vs behavior.

**Study notes**
- Read alongside `meta-window` move/queue/focus code to confirm ordering guarantees.
- Validate assumptions around strut ownership and mutability at call sites of `meta_workspace_set_builtin_struts`.
- For debugging focus issues, start with `meta_workspace_focus_default_window()` and `focus_ancestor_or_mru_window()`.

