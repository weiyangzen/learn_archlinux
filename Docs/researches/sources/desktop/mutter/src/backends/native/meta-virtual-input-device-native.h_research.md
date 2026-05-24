# Research: sources/desktop/mutter/src/backends/native/meta-virtual-input-device-native.h

Source group: `group-011636-386a131ff24b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/backends/native/meta-seat-native.c`
- **Purpose:** Native `ClutterSeat` implementation that bridges Clutter seat APIs to `MetaSeatImpl` (evdev/input thread side), keyboard keymap state, virtual devices, cursor renderer ownership, and device release/reclaim lifecycle.
- **Important symbols/config:** `MetaSeatNative` GObject properties (`seat-id`, `flags`, `backend`, overridden `touch-mode`), signal `keymap-changed`, `meta_seat_native_set_keymap_async/sync`, virtual touch slot allocator (`virtual_touch_slot_base`, `reserved_virtual_slots`), cursor renderer management (`cursor_renderer`, `secondary_cursor_renderers`).
- **Dependencies:** `MetaSeatImpl`, `MetaBackend`, `MetaKeymapNative/Description`, `MetaCursorRenderer(Native)`, Clutter seat/keymap/sprite APIs, xkbcommon keymap objects.
- **Integration role:** Core adapter between compositor backend and Clutter input abstractions; used for pointer warping/querying, keymap propagation, a11y/bell signal proxying, creating `MetaVirtualInputDeviceNative`, and per-sprite cursor rendering decisions.
- **Risks:** Lifetime/threading complexity (async keymap + input tasks), duplicate cleanup call for `keymap_description` in `dispose`, potential slot-leak if virtual devices not disposed, state-loss warning when changing keymap with pressed keys.
- **Study notes:** Track flow: constructor → `meta_seat_impl_new/setup` → signal proxying → default keymap setup; inspect how `handle_event_post` updates device list and proximity-driven cursor renderer cleanup.

### `sources/desktop/mutter/src/backends/native/meta-seat-native.h`
- **Purpose:** Public/private interface for `MetaSeatNative`.
- **Important symbols/config:** Full struct layout (backend, impl, keymap/xkb state, cursor renderers, virtual slot bookkeeping), API surface for keymap ops, barrier manager, pointer constraint, viewports, impl-task dispatch, cursor renderer cleanup.
- **Dependencies:** Clutter seat/input APIs, native backend types, pointer constraints, cursor renderer native, xkb utils.
- **Integration role:** Contract consumed by native backend, virtual input device code, and renderer/cursor paths.
- **Risks:** Struct fields are directly visible internally, so cross-module tight coupling (e.g., direct `seat_native->impl` access) increases refactor fragility.
- **Study notes:** Map each exported function to its `.c` implementation and callsites in native backend pipeline.

### `sources/desktop/mutter/src/backends/native/meta-sprite-native.c`
- **Purpose:** Native `MetaSprite` specialization that updates cursor renderer position when sprite focus updates from events.
- **Important symbols/config:** `meta_sprite_native_update_from_event()` override of `ClutterFocusClass.update_from_event`.
- **Dependencies:** `MetaBackend`, `MetaCursorRenderer`, Clutter sprite/focus internals.
- **Integration role:** Keeps cursor renderer synchronized with sprite event-driven movement.
- **Risks:** Relies on backend returning correct renderer per sprite; no fallback behavior if renderer missing.
- **Study notes:** Small but important glue point between event updates and cursor redraw behavior.

### `sources/desktop/mutter/src/backends/native/meta-sprite-native.h`
- **Purpose:** Type declaration for `MetaSpriteNative`.
- **Important symbols/config:** `META_TYPE_SPRITE_NATIVE`, final type deriving from `MetaSprite`.
- **Dependencies:** `backends/meta-sprite.h`.
- **Integration role:** Enables native backend to instantiate/use sprite subtype.
- **Risks:** None notable; minimal declaration-only header.
- **Study notes:** Pair with `.c` to understand only behavioral override.

### `sources/desktop/mutter/src/backends/native/meta-stage-native.c`
- **Purpose:** Native `MetaStageImpl`/`ClutterStageWindow` backend for frame lifecycle and geometry/view discovery.
- **Important symbols/config:** Overrides `can_clip_redraws`, `get_geometry`, `get_views`, `prepare_frame`, `redraw_view`, `finish_frame`; tracks presented counters (currently initialized but not used in shown code).
- **Dependencies:** `MetaBackend`, `MetaRendererNative`, `MetaSeatNative`, `MetaCursorRendererNative`, monitor manager.
- **Integration role:** Orchestrates per-view render prep/finish and cursor renderer per-frame preparation.
- **Risks:** Direct access to `seat_native->cursor_renderer` couples stage to seat internals; frame result fallback logic depends on CRTC kind and could hide upstream timing bugs.
- **Study notes:** Follow frame result transitions (`PENDING_PRESENTED`/`IDLE`) and where actual present completion is signaled elsewhere.

### `sources/desktop/mutter/src/backends/native/meta-stage-native.h`
- **Purpose:** Type declaration for native stage impl.
- **Important symbols/config:** `META_TYPE_STAGE_NATIVE`, final type derives `MetaStageImpl`.
- **Dependencies:** stage impl private API + Clutter mutter headers.
- **Integration role:** Registration point for backend stage window implementation.
- **Risks:** None beyond standard private API coupling.
- **Study notes:** Mostly boilerplate; behavior lives in `.c`.

### `sources/desktop/mutter/src/backends/native/meta-thread-impl.c`
- **Purpose:** Generic implementation-context executor (`MetaThreadImpl`) with task queue, custom `GSource`s, fd registration, and dispatch/feedback plumbing.
- **Important symbols/config:** private `task_queue`, `impl_source`, `in_impl_task`, signal `reset`, `meta_thread_impl_queue_task/dispatch/run/terminate`, `MetaThreadTask` lifecycle, source priorities (`G_PRIORITY_HIGH+2` etc.).
- **Dependencies:** GLib main loop/sources/async queue, `MetaThread` APIs.
- **Integration role:** Execution engine used by `MetaThread` to run backend work either on wrapped user context or dedicated kernel thread.
- **Risks:** Concurrency correctness relies on disciplined queue/source usage; fd-dispatch warning path assumes non-NULL error message; termination marker is raw sentinel pointer.
- **Study notes:** Understand three source types: impl task source, idle source wrapper (`in_impl_task` toggling), fd source. This is key to input/render thread behavior.

### `sources/desktop/mutter/src/backends/native/meta-thread-impl.h`
- **Purpose:** Interface for `MetaThreadImpl` base class and task API.
- **Important symbols/config:** derivable class with optional `setup` vfunc, task creation/free, queue/run/dispatch/priority getters, source/fd registration.
- **Dependencies:** `meta-thread.h`, GLib object types.
- **Integration role:** Used by concrete thread-impl subclasses (e.g., input thread impl) and `MetaThread`.
- **Risks:** Public task structs are opaque but semantics depend on caller choosing correct feedback context.
- **Study notes:** Compare with `.c` to see exactly when callbacks occur inline vs cross-context callback queueing.

### `sources/desktop/mutter/src/backends/native/meta-thread-private.h`
- **Purpose:** Internal helpers extending `meta-thread.h` for impl type registration and low-level thread inspection.
- **Important symbols/config:** `meta_thread_class_register_impl_type`, `meta_thread_get_thread_type`, kernel-thread accessor, callback dispatch helper.
- **Dependencies:** internal `MetaThread` definitions.
- **Integration role:** Used by internals to bind each `MetaThread` subclass to a specific `MetaThreadImpl` type.
- **Risks:** Private header leakage would expose fragile internals; intended for backend-local use only.
- **Study notes:** Tiny but important for class initialization flow.

### `sources/desktop/mutter/src/backends/native/meta-thread.c`
- **Purpose:** High-level thread abstraction managing user-vs-kernel execution mode, scheduling priority via RTKit, callback routing across `GMainContext`s, and sync/async impl task APIs.
- **Important symbols/config:** properties (`backend`, `name`, `thread-type`, `preferred-scheduling-priority`), RTKit request helpers, wrapper source for user-thread mode, callback-source hash table, `meta_thread_run_impl_task_sync`, `meta_thread_post_impl_task`, realtime inhibit/uninhibit.
- **Dependencies:** GLib threading/main contexts, `MetaThreadImpl`, DBus RTKit proxy (`meta-dbus-rtkit1`), backend/profiler hooks.
- **Integration role:** Backbone for backend worker execution model; all impl tasks and cross-thread callbacks flow through here.
- **Risks:** Complex teardown/flush paths; scheduling transitions depend on RTKit availability and can silently degrade to warnings; kernel/user switching (`meta_thread_reset_thread_type`) is sensitive to pending callbacks/tasks.
- **Study notes:** Study lifecycle phases: initable init → create impl/context → start thread (wrapper or kernel thread) → run impl loop → teardown and callback flush.

### `sources/desktop/mutter/src/backends/native/meta-thread.h`
- **Purpose:** Public API for `MetaThread` and task/callback contracts.
- **Important symbols/config:** `MetaThreadType`, `MetaSchedulingPriority`, task func typedefs, sync/async impl task APIs, callback registration/flush APIs, assertion macros for impl-context invariants.
- **Dependencies:** GLib object layer, backend type defs.
- **Integration role:** External entrypoint used by native backend modules to schedule impl work safely.
- **Risks:** Misuse of sync calls from wrong context can deadlock/perf regress without assertion coverage in release builds.
- **Study notes:** Keep macros (`meta_assert_in_thread_impl`, etc.) in mind when reading callsites.

### `sources/desktop/mutter/src/backends/native/meta-virtual-input-device-native.c`
- **Purpose:** Native `ClutterVirtualInputDevice` that injects synthetic pointer/keyboard/scroll/touch events into `MetaSeatImpl` input context.
- **Important symbols/config:** per-device `ImplState` with synthetic `ClutterInputDevice` and `button_count[KEY_CNT]`, slot-base property, notify_* overrides for all input classes, keyval→keycode resolution via current xkb group, modifier-level synthesis (`Shift_L` / `ISO_Level3_Shift`), cleanup path releasing pressed states.
- **Dependencies:** `MetaSeatNative/MetaSeatImpl`, input-thread task runner, xkb/keymap helpers, Linux input codes.
- **Integration role:** Core for automation/testing/remote-control style input injection while preserving backend event processing semantics.
- **Risks:** Count-based press/release bookkeeping can desync under incorrect caller sequences; keyval mapping fails when key not present in current layout; heavy async task usage requires seat impl alive during dispose.
- **Study notes:** Event path pattern repeats: allocate event struct → queue `GTask` to impl thread → notify_*_in_impl. Good target for auditing consistency and latency.

### `sources/desktop/mutter/src/backends/native/meta-virtual-input-device-native.h`
- **Purpose:** Type declaration for native virtual input device.
- **Important symbols/config:** `META_TYPE_VIRTUAL_INPUT_DEVICE_NATIVE`, final type over `ClutterVirtualInputDevice`.
- **Dependencies:** Clutter virtual input API.
- **Integration role:** Enables seat to instantiate native virtual devices.
- **Risks:** None in header itself.
- **Study notes:** Behavior entirely defined in `.c`.

### `sources/desktop/mutter/src/backends/native/meta-virtual-monitor-native.c`
- **Purpose:** Native virtual monitor implementation creating/updating virtual CRTC/output/mode objects.
- **Important symbols/config:** `MetaVirtualMonitorNative.id`, global static `mode_id` counter, `set_modes` vfunc implementation, constructor `meta_virtual_monitor_native_new()`.
- **Dependencies:** virtual CRTC/mode/output native modules, `MetaVirtualMonitorInfo`.
- **Integration role:** Provides backend-side representation for virtual displays and dynamic mode updates.
- **Risks:** `mode_id` is process-global static (no locking shown), so thread-safety/ID predictability depends on call context; assumes `mode_infos` non-empty when using `modes[0]`.
- **Study notes:** Check how monitor creation is serialized and whether mode ID uniqueness is required across backend lifetime only.

### `sources/desktop/mutter/src/backends/native/meta-virtual-monitor-native.h`
- **Purpose:** API for native virtual monitor creation and ID access.
- **Important symbols/config:** constructor taking backend/id/info and `meta_virtual_monitor_native_get_id`.
- **Dependencies:** `MetaVirtualMonitor`, backend type headers.
- **Integration role:** Entrypoint for virtual monitor management code.
- **Risks:** Minimal; correctness mostly in `.c`.
- **Study notes:** Use with virtual monitor orchestration code to trace virtual display pipeline.

### `sources/desktop/mutter/src/backends/native/meta-xkb-utils.c`
- **Purpose:** Utility conversions between evdev/xkb/Clutter key representations and modifier state packaging.
- **Important symbols/config:** `meta_key_event_new_from_evdev`, `meta_key_state_event_new`, `meta_xkb_translate_modifiers`, evdev↔xkb keycode offset helpers (`±8` rule).
- **Dependencies:** xkbcommon, Clutter event APIs/keysyms.
- **Integration role:** Shared translation layer used by native input handling and synthetic key event generation.
- **Risks:** Hardcoded `+8/-8` convention is critical; wrong assumptions break key mapping globally. UTF-8 conversion handles invalid sequences by zeroing unicode value.
- **Study notes:** This file encodes historical X11/xkb keycode offset behavior; treat as protocol boundary logic.

### `sources/desktop/mutter/src/backends/native/meta-xkb-utils.h`
- **Purpose:** Declarations for key event/modifier/keycode translation utilities.
- **Important symbols/config:** function signatures for evdev→Clutter key event generation and keycode conversions.
- **Dependencies:** xkbcommon and Clutter types.
- **Integration role:** Included by input/backend modules needing consistent xkb translation behavior.
- **Risks:** API misuse (passing already-shifted keycodes) would double-apply offset.
- **Study notes:** Pair with `.c` comments to keep evdev vs xkb numbering semantics clear.

