# Research: sources/desktop/mutter/src/core/display-private.h

Source group: `group-011642-2724560f2268`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/core/bell.c`
- **Purpose**: Implements Mutter bell behavior: visual flash and/or audible sound, driven by user prefs.
- **Important symbols/config**
  - `MetaBell` GObject with signal `is-audible-changed`.
  - Throttling constants:
    - `MIN_TIME_BETWEEN_VISUAL_ALERTS_MS` (500ms)
    - `MIN_TIME_BETWEEN_DOUBLE_VISUAL_ALERT_MS` (3000ms)
  - `meta_bell_notify()` is the public dispatcher.
  - Visual path: `bell_visual_notify()` -> fullscreen/frame flash via compositor.
  - Audible path: `bell_audible_notify()` plays `"bell-window-system"` sound.
- **Dependencies**
  - Prefs APIs (`meta_prefs_*`), compositor flash APIs, sound player APIs.
  - `MetaDisplay.last_visual_bell_time_us` (state kept on display object).
- **Integration role**
  - Connects preference system, compositor effects, and sound theme playback for bell events.
  - Emits runtime signal when audible setting changes.
- **Risks**
  - Global display-level throttling can suppress bursts across all windows (intentional for seizure safety, but behavior tradeoff).
  - Audible failure handling is delegated to sound player return semantics; no explicit fallback.
- **Study notes**
  - Read alongside `display-private.h` (timestamp field ownership) and compositor flash implementation for effect timing/stacking.

---

### `sources/desktop/mutter/src/core/bell.h`
- **Purpose**: Public/private interface for bell subsystem usage in core.
- **Important symbols/config**
  - `MetaBell` final type declaration.
  - `meta_bell_new()`, `meta_bell_notify()`.
- **Dependencies**
  - Includes `display-private.h`; interfaces use `MetaDisplay` and `MetaWindow`.
- **Integration role**
  - Thin API surface used by display/window event handling code.
- **Risks**
  - Header exposes minimal contract; behavior detail is entirely in `bell.c`.
- **Study notes**
  - Treat as entry point; behavioral expectations come from `meta_bell_notify()` doc + `bell.c`.

---

### `sources/desktop/mutter/src/core/boxes-private.h`
- **Purpose**: Internal geometry toolbox for rectangles/regions/edges used by placement and constraints logic.
- **Important symbols/config**
  - Box macros: `BOX_LEFT/RIGHT/TOP/BOTTOM`.
  - `FixedDirections` bitmask (`X`, `Y`) used during constrained adjustments.
  - APIs for:
    - Region construction from struts
    - Expand/clip/shove/clamp against regions
    - Edge discovery/sorting/intersection removal
    - Utility stringify/debug helpers
- **Dependencies**
  - GLib list types, `MetaGravity`, `MetaDirection`, `MetaEdge`, `MetaStrut`, `MtkRectangle`.
- **Integration role**
  - Shared low-level geometry engine for `constraints.c`, workspace region handling, monitor edge logic.
- **Risks**
  - Many APIs mutate list contents/rects in place; caller ownership discipline is required.
  - Performance can degrade with large strut/edge sets.
- **Study notes**
  - Cross-reference with `boxes.c` implementation details and ownership expectations (especially returned `GList*` lifetimes).

---

### `sources/desktop/mutter/src/core/boxes.c`
- **Purpose**: Implements rectangle/region/edge algorithms for visibility, strut avoidance, snapping boundaries, and monitor-edge derivation.
- **Important symbols/config**
  - `meta_rectangle_resize_with_gravity()`: anchor-preserving resize logic.
  - `meta_rectangle_get_minimal_spanning_set_for_region()`: subtract struts from base rect and merge into minimal cover.
  - Region-fitting helpers:
    - `meta_rectangle_clamp_to_fit_into_region`
    - `meta_rectangle_clip_to_region`
    - `meta_rectangle_shove_into_region`
  - Edge pipeline:
    - `meta_rectangle_find_onscreen_edges`
    - `meta_rectangle_find_nonintersected_monitor_edges`
    - intersection splitting/comparison helpers.
- **Dependencies**
  - `mtk` rectangle ops (`overlap`, `intersect`, `contains`, `area`, adjacency checks).
  - GLib list allocation/sort/delete primitives.
- **Integration role**
  - Core computational backend for window constraints and work-area/monitor topology behavior.
- **Risks**
  - Several O(n²) list-splitting/merging routines (explicitly documented).
  - Heavy dynamic allocation and in-place list surgery increase bug risk if ownership contracts are violated.
  - Integer arithmetic and edge-thickness-zero semantics need careful reasoning in boundary cases.
- **Study notes**
  - Focus on three conceptual layers:
    1. Region generation from struts
    2. Region fit strategies (clamp/clip/shove)
    3. Edge extraction/splitting for snapping/monitor transitions

---

### `sources/desktop/mutter/src/core/constraints.c`
- **Purpose**: Central window move/resize constraint engine; iteratively applies prioritized constraints until a satisfiable set is found.
- **Important symbols/config**
  - `ConstraintPriority` enum defines dropping order (low priority dropped first when conflicts exist).
  - `ConstraintInfo` carries mutable geometry, monitor/workarea regions, flags, fixed directions, action type.
  - Main flow: `meta_window_constrain()`:
    1. `setup_constraint_info()`
    2. optional placement
    3. enforce/check constraints by priority loop
    4. commit constrained rect and update requirements.
  - Constraint functions shown include:
    - external/custom rule/modal/maximize/tile/fullscreen
    - size increments/limits/aspect ratio
    - single-monitor/fully-onscreen/titlebar-visible/partially-onscreen.
- **Dependencies**
  - Backend/monitor manager/workspace regions.
  - `boxes.c` geometry helpers for fitting into regions.
  - Window config/state APIs, placement rules, compositor drag state.
  - Xwayland-conditional frame/border handling.
- **Integration role**
  - Geometry policy hub combining protocol hints, WM state, monitor topology, user interaction semantics, and app constraints.
- **Risks**
  - Priority interaction is complex; subtle regressions possible when adding/reordering constraints.
  - In-place temporary expansion of shared region lists in titlebar/partial constraints requires strict paired undo.
  - Behavior diverges across X11/Wayland paths and user vs non-user actions.
  - Custom placement state machine (`UNCONSTRAINED`/`PENDING`/etc.) is easy to desync.
- **Study notes**
  - Start with `meta_window_constrain()` loop, then trace one path each for:
    - normal user resize
    - maximized/tiled window
    - custom placement rule with flip/slide/resize adjustments.

---

### `sources/desktop/mutter/src/core/constraints.h`
- **Purpose**: Public declaration for constraint entrypoint.
- **Important symbols/config**
  - `meta_window_constrain(...)` with inputs/outputs for geometry, intermediate rect, and placement-relative offsets.
- **Dependencies**
  - `MetaWindow`, geometry and utility types.
- **Integration role**
  - Single external interface consumed by move/resize flow in core window management.
- **Risks**
  - Contract complexity is implicit; callers must provide coherent flags/gravity/orig/new combinations.
- **Study notes**
  - Use with `constraints.c` to understand which output fields are authoritative in async placement cases.

---

### `sources/desktop/mutter/src/core/delete.c`
- **Purpose**: Window close/kill lifecycle support, including unresponsive-app dialog and ping-based liveness tracking.
- **Important symbols/config**
  - `MAX_QUEUED_EVENTS` threshold for ping-time event buildup.
  - Close dialog helpers:
    - `meta_window_show_close_dialog()`, `meta_window_hide_close_dialog()`
    - response callback force-kills or extends timeout.
  - Liveness:
    - `meta_window_check_alive()`
    - `meta_window_check_alive_on_event()` increments `events_during_ping`, may mark dead.
  - Termination:
    - `meta_window_delete()` (polite protocol path + ping)
    - `meta_window_kill()` (`kill(pid, 9)` fallback + class virtual `kill`).
- **Dependencies**
  - Compositor-provided close dialog object.
  - Display ping/pong mechanism and prefs timeout.
  - Window class virtual methods for backend-specific delete/kill.
- **Integration role**
  - Bridges user-visible “app not responding” UX with WM protocol and hard-kill fallback.
- **Risks**
  - `SIGKILL` use is intentionally forceful; potential data loss.
  - Event-count heuristic during ping may classify busy windows as unresponsive.
- **Study notes**
  - Pair with ping handling in display code and window backend class implementations for full close semantics.

---

### `sources/desktop/mutter/src/core/display-private.h`
- **Purpose**: Internal `MetaDisplay` definition and display-level APIs/state.
- **Important symbols/config**
  - `MetaDisplay` struct contains focus tracking, ping queues, compositor handle, workspace manager, bell, sound player, selection state, etc.
  - Bell-related field: `int64_t last_visual_bell_time_us`.
  - Time-order macros: `XSERVER_TIME_IS_BEFORE*`.
  - Extensive internal API declarations: window lookup/registration, queueing, focus/raise, ping/pong, input capture, startup properties, fullscreen/workarea recalc.
- **Dependencies**
  - Core windowing, Clutter input, keybindings, monitor/selection subsystems, Xwayland conditionals.
- **Integration role**
  - Central coordination object for WM runtime state and subsystem entrypoints.
- **Risks**
  - Large mutable state surface; ordering bugs across async callbacks/timeouts are possible.
  - Mixed X11/Wayland abstractions increase conditional complexity.
- **Study notes**
  - Map fields to subsystems (focus, ping, compositor, bell/audio, clipboard, queueing) before tracing behaviors like close, constraints, or bell events.

