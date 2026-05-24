# Research: sources/desktop/mutter/src/compositor/meta-window-group-private.h

Source group: `group-011640-6dd938179b04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/mutter/src/compositor/meta-window-actor-x11.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/compositor/meta-window-actor-x11.c)
**Purpose**
X11-specific `MetaWindowActor` implementation handling paint lifecycle, X sync counters (`_NET_WM_FRAME_*` flow), shadow computation/painting, and shape/input/opaque region maintenance.

**Important symbols/configuration**
- `MetaWindowActorX11` fields: repaint/frame-message timers, shape/shadow caches, freeze state.
- Frame sync path: `meta_window_actor_x11_queue_frame_drawn()`, `assign_frame_counter_to_frames()`, `meta_window_actor_x11_frame_complete()`, timeout fallback when obscured.
- Shadow path: `has_shadow()`, `check_needs_shadow()`, `get_shadow_class()/params()`, `meta_shadow_paint()`.
- Shape/region path: `meta_window_actor_x11_update_shape()`, `update_shape_region()`, `build_and_scan_frame_mask()`, `update_input_region()`, `update_opaque_region()`.
- Freeze/thaw handling tied to X11 commit freeze (`meta_window_x11_freeze_commits/thaw_commits`).
- Xwayland-related behavior via `meta_window_x11_always_update_shape()`.

**Dependencies**
Clutter/Cogl/Cairo, `MetaSurfaceActor`/`MetaShapedTexture`, X11 window/frame/sync-counter internals, monitor refresh-rate data via logical monitors.

**Integration role**
Subclass vfunc provider for core actor hooks (`before_paint`, `after_paint`, `paint`, `queue_destroy`, `set_frozen`, etc.) and `MetaCullable` clip propagation.

**Risks**
- `scan_visible_region()` is pixel-scan heavy; can be expensive for large textures.
- Multiple async paths (timeouts, repaint flags, frozen state) are race-prone if ordering assumptions change.
- Shadow correctness depends on many window-state predicates (maximize/tile/frame/ARGB/custom extents).

**Study notes**
Trace end-to-end from damage to `_NET_WM_FRAME_DRAWN`/`COMPLETE`, then separately trace shape invalidation to shadow invalidation to paint-volume changes.

---

### [sources/desktop/mutter/src/compositor/meta-window-actor-x11.h](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/compositor/meta-window-actor-x11.h)
**Purpose**
Public declaration for the X11 window-actor final type.

**Important symbols/configuration**
- `META_TYPE_WINDOW_ACTOR_X11`
- `meta_window_actor_x11_update_shape()` exported entry for region/shadow recomputation trigger.

**Dependencies**
`meta-window-actor-private.h`, Xdamage headers.

**Integration role**
Small ABI surface used by compositor/X11 code to poke shape updates without exposing internals.

**Risks**
Very thin API; behavior contracts live in `.c`, so callers must understand deferred/frozen update semantics.

**Study notes**
Use this as type boundary; implementation details are entirely in the source file.

---

### [sources/desktop/mutter/src/compositor/meta-window-actor.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/compositor/meta-window-actor.c)
**Purpose**
Backend-agnostic base class for compositor window actors: lifecycle, surface attachment, freeze/thaw accounting, effects integration, visibility, geometry sync, first-frame signaling, and screencast capture paths.

**Important symbols/configuration**
- Private state: `freeze_count`, effect counters, `first_frame_state`, mapped/obscured counters, `screen_cast_usage_count`.
- Signals: `first-frame`, `effects-completed`, `damaged`, `thawed`.
- Core APIs: `meta_window_actor_freeze()/thaw()`, `assign_surface_actor()`, `sync_actor_geometry()`, `queue_destroy()`, `show()/hide()`.
- Screencast iface methods: buffer bounds, cursor transform, capture/blit.

**Dependencies**
Clutter actor lifecycle, compositor/plugin manager, Wayland surface actor integration, Cogl/Cairo offscreen rendering, backend/display monitor scale APIs.

**Integration role**
Defines virtual hooks consumed by backend subclasses (X11/Wayland specifics) and centralizes common behavior expected by compositor, plugins, and screencast pipeline.

**Risks**
- Freeze/thaw/effect counter accounting is sensitive; inconsistencies are guarded but can cause stuck state.
- Offscreen capture/blit paths can be costly; culling inhibition broadens repaint work.
- Visibility derivation from clone/surface counters can desync if signal wiring breaks.

**Study notes**
Read with subclass files to map which vfuncs are overridden and where backend-specific semantics enter.

---

### [sources/desktop/mutter/src/compositor/meta-window-drag.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/compositor/meta-window-drag.c)
**Purpose**
Implements interactive move/resize grabs (pointer + keyboard), including edge resistance/snap, tiling preview, shake-loose unmaximize behavior, and grab lifecycle.

**Important symbols/configuration**
- `MetaWindowDrag` state: effective grab window, anchor points, latest motion, pending later ID, tile preview timeout, initial config snapshot.
- Entry/lifecycle: `meta_window_drag_begin()`, `meta_window_drag_process_event()`, `meta_window_drag_end()`.
- Deferred motion/resize via `MetaLaters` (`META_LATER_BEFORE_REDRAW`) to coalesce updates.
- Tiling and maximize heuristics: `update_move_maybe_tile()`, `maybe_maximize_tiled_window()`.
- Preferences used: `raise_on_click`, `edge_tiling`, `drag_threshold`, resize mouse button.

**Dependencies**
Clutter events/grabs/cursor/sprite, compositor laters and tile preview API, window config/state APIs, edge-resistance module, optional Xwayland sync-resize gate.

**Integration role**
Primary state machine for compositor-level window manipulation; emits/consumes display grab-op signals and coordinates with `MetaWindow` move/resize internals.

**Risks**
- Complex branchy state transitions (keyboard vs pointer, tile modes, maximize/tiled transitions).
- Deferred callbacks plus object lifecycle require careful cleanup (`clear_move_resize_later()`).
- The snippet includes `#ifdef HAVE_XXWAYLAND` near monitor move logic; if literal, likely typo risk vs `HAVE_XWAYLAND`.

**Study notes**
Best read by paths: begin grab setup → event dispatch → move or resize queue/update → end/cancel restoration semantics.

---

### [sources/desktop/mutter/src/compositor/meta-window-drag.h](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/compositor/meta-window-drag.h)
**Purpose**
Public API for creating/starting/processing/destroying a window drag operation.

**Important symbols/configuration**
- `MetaDragWindowFlags` with `META_DRAG_WINDOW_FLAG_FOREIGN_GRAB`.
- API for begin/end, event processing, edge updates, geometry calculations, position hinting.

**Dependencies**
`MetaWindow`, `MetaGrabOp`, Clutter event/sprite types.

**Integration role**
Used by higher compositor/window-management code to drive drag lifecycle while keeping internals encapsulated.

**Risks**
Callers must obey lifecycle (`begin`/event flow/`end`/`destroy`) and pass consistent sprite/timestamp context.

**Study notes**
Pair with `.c` to understand when API methods are immediate vs deferred (later/timeout driven).

---

### [sources/desktop/mutter/src/compositor/meta-window-group-private.h](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/compositor/meta-window-group-private.h)
**Purpose**
Private constructor declaration for `MetaWindowGroup`, a Clutter container with culling-aware window painting behavior.

**Important symbols/configuration**
- `meta_window_group_new(MetaDisplay *display)`.

**Dependencies**
`MetaDisplay`, public window-group type header.

**Integration role**
Internal creation point for compositor scene graph grouping of window actors.

**Risks**
None in header itself; behavior and performance characteristics are implementation-side.

**Study notes**
Use as an entry point to `meta-window-group.c`.

---

### [sources/desktop/mutter/src/compositor/meta-window-group.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/compositor/meta-window-group.c)
**Purpose**
Implements a Clutter actor group that performs redraw-clip-based culling for child windows and avoids pathological full repaints due to allocation tracking.

**Important symbols/configuration**
- `MetaCullable` methods delegate to child culling helpers.
- `meta_window_group_paint()` computes stage→actor transform, including clone-paint compensation, applies redraw clip to culling pass.
- `get_preferred_width/height()` forced to `0` as repaint/allocation workaround.
- `get_paint_volume()` unions mapped children volumes.

**Dependencies**
Clutter paint context/framebuffer matrices, `MetaCullable` utilities, compositor/display/window internals.

**Integration role**
Sits above window actors in scene graph; controls when child shadows/content are culled for redraw efficiency.

**Risks**
- If transform inversion/2D checks fail, fallback paint skips culling (correct but less efficient).
- Zero preferred size workaround relies on Clutter behavior; fragile if allocation semantics change.

**Study notes**
Focus on clone-paint transform logic and why clip-region culling is set before paint and reset after paint.

