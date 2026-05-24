# Research: sources/desktop/mutter/src/core/window.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/mutter/src/core/window.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/mutter/src/core/window.c/chunk-874372716de1-00001-of-00002_research.md` |
| 2 | 262144-277281 | `Docs/researches/chunks/sources/desktop/mutter/src/core/window.c/chunk-874372716de1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-874372716de1-00001-of-00002`

## `sources/desktop/mutter/src/core/window.c` (CHUNK `00001/00002`)

### Purpose
`MetaWindow` is the core, display-protocol-agnostic window model in Mutter.  
This chunk implements most of the state machine for window lifecycle, visibility, focus, workspace placement, monitor transitions, geometry/constraints, stacking, tiling/maximize/fullscreen, and capability recalculation.

### Important symbols and configuration
- **Core type/private state**
  - `MetaWindow` is an abstract `GObject` + `GInitable`.
  - `MetaWindowPrivate` tracks queue flags, suspend state/inhibitors, transient children, auto-maximize state, external constraints.
- **Global/constants**
  - `next_window_stamp` (non-recycled 64-bit stamp, offset beyond XID space).
  - `SUSPEND_HIDDEN_TIMEOUT_S = 3`.
  - `SNAP_SECURITY_LABEL_PREFIX = "snap."`.
- **Properties/signals**
  - Properties cover title, fullscreen/maximized/minimized, workspace sticky state, mapped/suspend state, monitor, tag/a11y fields, etc.
  - Signals include `workspace-changed`, `focus`, `raised`, `shown`, `size-changed`, `position-changed`, `configure`, etc.
- **Major control paths**
  - Lifecycle: `meta_window_constructed()`, `meta_window_unmanage()`, `meta_window_finalize()`.
  - Visibility: `meta_window_should_be_showing*()`, `meta_window_show()`, `meta_window_hide()`, queue/flush helpers.
  - Geometry: `meta_window_move_resize_internal()` (central move/resize+constraints pipeline).
  - State ops: minimize/unminimize, maximize/unmaximize, fullscreen/unfullscreen, tile/untile.
  - Focus/activation: `meta_window_focus()`, `meta_window_activate_full()`, focus-appearance propagation.
  - Workspace/sticky: `set_workspace_state()`, `meta_window_on_all_workspaces_changed()`, stick/unstick.
  - Feature recomputation: `meta_window_recalc_features()`.

### Dependencies
- **Mutter internals:** compositor, stack, workspaces/workspace manager, constraints, placement, monitor/backend/context.
- **Wayland path:** `MetaWaylandSurface`, buffer checks for showability/mapped state.
- **X11/Xwayland path (conditional):** WM state/NET_WM state, frame borders, groups/layer updates, pointer checks.
- **System/logind (conditional):** cgroup lookup via `sd_pid_get_*`.
- **GLib/GObject/Clutter/Cogl:** object model, signals, timeouts/idles, input events, tracing.

### Integration role
This file is the policy and orchestration layer between:
1. protocol-specific window subclasses (`MetaWindowX11`, `MetaWindowWayland`) via virtual methods, and  
2. global compositor/window-manager subsystems (stacking, focus, workspaces, monitors, animations/effects).

It effectively defines “what a window means” in Mutter and when each subsystem is invoked.

### Risks and edge cases
- **State complexity:** many interacting flags (`hidden`, `iconic`, `mapped`, `minimized`, `showing_for_first_time`, `on_all_workspaces`, `unmanaging`) can drift if update order changes.
- **Async ordering/races:** queueing (`META_QUEUE_CALC_SHOWING`, move/resize), idle auto-maximize, timeout-based suspend transitions.
- **Focus policy fragility:** timestamp-based anti-focus-stealing and transient ancestry logic are subtle and easy to regress.
- **Performance hotspots:** repeated global window scans (`meta_display_list_windows`) for transients/ancestors/tile-match logic are potentially O(n²)-ish.
- **Environment-coupled parsing:** sandboxed app-id detection from `/proc` and Snap label rewriting can fail silently or vary by runtime.
- **Maintainability footgun:** typo-like field name `suspend_timoeut_id` appears consistently; harmless functionally but error-prone for future edits.

### Study notes
- Read this file as **state transitions**, not isolated functions.
- Track invariants around:
  - workspace membership vs `on_all_workspaces`,
  - mapped/visible/compositor-known distinctions,
  - `unconstrained_rect` vs constrained rect behavior.
- Follow virtual-call boundaries (`META_WINDOW_GET_CLASS(...)`) to see what is generic policy vs backend/protocol implementation.
- This chunk ends mid-API docs (`meta_window_stage_to_protocol_size`), so coordinate transform helpers continue in chunk 2.

### Chunk 2: `chunk-874372716de1-00002-of-00002`

### `sources/desktop/mutter/src/core/window.c` (chunk `262144-277281`, partial file)

**Purpose**
- Provides mid-level `MetaWindow` operations for:
  - coordinate-space conversion (protocol ↔ stage),
  - applying window placement/state configs,
  - window-list visibility toggles,
  - mapped-state inhibition,
  - external constraint registration/application,
  - accessibility metadata,
  - size-hint queries,
  - target monitor assignment.

**Important symbols / configuration**
- Virtual dispatch via `MetaWindowClass`:
  - `stage_to_protocol_size`, `protocol_to_stage`, `protocol_to_stage_size`, `get_gravity`.
- Geometry helpers:
  - `meta_window_protocol_to_stage_rect/point/size`, `meta_window_stage_to_protocol_size`.
  - Uses `MtkRectangle`, `MtkRoundingStrategy` (`MTK_ROUNDING_STRATEGY_SHRINK` in rect conversion).
- Config application:
  - `meta_window_apply_config()` prioritizes: fullscreen → tile → maximize → positioned move/resize → forced resize (flag-gated).
  - Uses `MetaWindowApplyFlags`, `MetaTileMode`, `MetaMaximizeFlags`, `META_MOVE_RESIZE_*`.
- Conditional path:
  - `#ifdef HAVE_XWAYLAND` in `meta_window_get_client_content_rect()` for X11 SSD conversion.
- State/property mutation:
  - `meta_window_set_tag`, `meta_window_set_a11y_properties` with `g_object_notify_by_pspec(...)`.
- Constraint APIs:
  - `meta_window_add/remove_external_constraint`,
  - `meta_window_apply_external_constraints` over `priv->external_constraints`.
- Monitor targeting:
  - `meta_window_set_target_monitor`,
  - `meta_window_set_target_monitor_from_number` via backend/monitor manager lookup.

**Dependencies**
- GLib/GObject (`g_return_*`, `g_set_str`, `g_set_object`, `GHashTable`, `g_object_ref`, notifications).
- Mutter core types/managers (`MetaBackend`, `MetaMonitorManager`, `MetaLogicalMonitor`, `MetaExternalConstraint`, `MetaWindowConfig`).
- Xwayland/X11 interoperability when compiled with `HAVE_XWAYLAND`.

**Integration role**
- Acts as a central bridge between protocol-specific window backends and compositor/stage logic.
- Exposes stable core-window APIs used by placement logic, accessibility integration, monitor assignment, and external policy constraints.
- Encapsulates state transitions so callers use high-level operations instead of direct struct mutation.

**Risks / observations**
- `meta_window_apply_external_constraints()` initializes `constraint_satisfied = TRUE` and then uses `|=` with each constraint result; this keeps result `TRUE` once initialized. If intended semantics are “all constraints satisfied,” this looks suspicious and may mask failures.
- `mapped_inhibit_count` relies on balanced inhibit/uninhibit calls; misuse can leave windows permanently inhibited.
- `meta_window_apply_config()` is precedence-driven; simultaneous config intents are intentionally ignored after first match, which can surprise callers expecting combined actions.
- `meta_window_set_target_monitor()` hard-requires non-NULL monitor (`g_return_if_fail`), so callers must validate monitor lookup success beforehand.

**Study notes**
- Trace concrete `MetaWindowClass` implementations (Wayland vs X11 subclasses) to understand actual coordinate transforms.
- Verify intended boolean aggregation semantics in external constraint application (check call sites and `meta_external_constraint_constrain()` contract).
- Review where `META_WINDOW_APPLY_FLAG_ALWAYS_MOVE_RESIZE` is set to understand forced-resize flows.
