# Research: sources/graphics/wlroots/backend/libinput/tablet_tool.c

Source group: `group-022273-46f5cbf09e1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/backend/libinput/backend.c`
- **Purpose**: Core lifecycle and event-loop glue for wlroots’ libinput backend (`wlr_backend` implementation): creation, startup, dispatch, suspend/resume, teardown.
- **Important symbols/config**:
  - Backend type checks/accessors: `wlr_backend_is_libinput`, `get_libinput_backend_from_backend`, `wlr_backend_get_libinput`.
  - Libinput restricted I/O hooks: `libinput_open_restricted`, `libinput_close_restricted` bridge through `wlr_session_open_file/close_file`.
  - Event pump: `handle_libinput_readable` (`libinput_dispatch` + `libinput_get_event` loop).
  - Lifecycle: `backend_start`, `backend_destroy`, `wlr_libinput_backend_create`.
  - Session hooks: `session_signal` (calls `libinput_resume/suspend`), `handle_session_destroy`.
  - Env gate: `WLR_LIBINPUT_NO_DEVICES` bypasses “no devices found” startup failure.
- **Dependencies**: libinput, wlroots backend/session/log APIs, Wayland event loop/listener APIs, env parsing helper.
- **Integration role**: Central dispatcher to `handle_libinput_event` and owner of the per-backend device list; exposes raw libinput handle for advanced callers.
- **Risks/edge cases**:
  - `wlr_libinput_get_device_handle` asserts on unsupported/invalid device mappings.
  - Startup fails if no devices unless env override is set.
  - Dispatch failure destroys backend immediately; callers must tolerate abrupt backend loss.
  - `log_libinput` uses a static format buffer (single-thread assumptions).
- **Study notes**: This file defines the backend contract boundary; device-type logic is mostly delegated to `events.c` and per-device files.

### `sources/graphics/wlroots/backend/libinput/events.c`
- **Purpose**: Translate libinput event stream into wlroots device add/remove and per-device event handlers.
- **Important symbols/config**:
  - Device lifetime: `destroy_libinput_input_device`.
  - Backend ownership check: `wlr_input_device_is_libinput` via impl pointer matching.
  - Device hotplug: `handle_device_added` allocates wrapper, refs libinput handle, initializes capabilities, emits `new_input`.
  - Hot-unplug: `handle_device_removed`.
  - Main switchboard: `handle_libinput_event`.
  - Enum helper: `button_state_from_libinput`.
- **Dependencies**: All per-device init/finish/handler functions (`keyboard/pointer/touch/tablet/switch` modules), libinput capability/event APIs, wlroots input interfaces.
- **Integration role**: Single routing point called by backend dispatcher; binds libinput device user-data to wlroots device wrapper.
- **Risks/edge cases**:
  - Non-`DEVICE_ADDED` events with missing user-data log error and are dropped.
  - One physical libinput device may produce multiple wlroots logical devices (by capability), so cleanup must handle partially initialized members.
  - Unknown event types are debug-logged only.
- **Study notes**: This file is the event taxonomy map; useful starting point to trace any input behavior end-to-end.

### `sources/graphics/wlroots/backend/libinput/keyboard.c`
- **Purpose**: Keyboard device init + key event translation + LED updates.
- **Important symbols/config**:
  - Impl: `libinput_keyboard_impl` with `.led_update = keyboard_set_leds`.
  - Init: `init_device_keyboard` (`wlr_keyboard_init`, clear LEDs).
  - Routing helper: `device_from_keyboard` (assert impl identity).
  - State mapping: `key_state_from_libinput`.
  - Event handler: `handle_keyboard_key` -> `wlr_keyboard_notify_key`.
- **Dependencies**: libinput keyboard event APIs, wlroots keyboard interface.
- **Integration role**: Used from `events.c` when keyboard capability exists and keyboard events arrive.
- **Risks/edge cases**:
  - Unknown key state is dropped with debug log.
  - Assumes impl pointer integrity; misuse triggers assert.
- **Study notes**: `update_state = true` means wlroots key state tracking is updated from these events.

### `sources/graphics/wlroots/backend/libinput/meson.build`
- **Purpose**: Build-system gate for libinput backend sources and feature macros.
- **Important symbols/config**:
  - Dependency requirement: `libinput >= 1.19.0`.
  - Conditional inclusion requires both libinput and `features['session']`.
  - Source list registers all libinput backend C files.
  - Feature flag export: `features['libinput-backend'] = true`.
  - Version-conditioned config macros:
    - `HAVE_LIBINPUT_BUSTYPE` for `>=1.26.0`
    - `HAVE_LIBINPUT_SWITCH_KEYPAD_SLIDE` for `>=1.30.901`
- **Dependencies**: Meson `dependency()` resolution and existing backend/session feature selection.
- **Integration role**: Controls whether this backend compiles at all and which conditional code paths are enabled.
- **Risks/edge cases**:
  - Missing `session` feature silently disables subdir via `subdir_done()`.
  - Macro/version drift can change ABI-visible behavior across builds.
- **Study notes**: These macros are consumed in `tablet_tool.c` and `switch.c`; build config directly affects runtime capabilities.

### `sources/graphics/wlroots/backend/libinput/pointer.c`
- **Purpose**: Pointer init and translation for motion, buttons, scrolling, and gesture events.
- **Important symbols/config**:
  - Impl/init: `libinput_pointer_impl`, `init_device_pointer`.
  - Event handlers: motion (relative/absolute), button, axis (`handle_pointer_axis`, `handle_pointer_axis_value120`), swipe/pinch/hold begin/update/end.
  - Mapping helpers: `pointer_button_state_from_libinput`, `axis_source_from_libinput`.
  - Uses `WLR_POINTER_AXIS_DISCRETE_STEP` when converting legacy discrete scroll values.
- **Dependencies**: libinput pointer + gesture APIs, wlroots pointer event structs/signals.
- **Integration role**: Emits wlroots pointer signals consumed by compositor input pipelines.
- **Risks/edge cases**:
  - `LIBINPUT_EVENT_POINTER_AXIS` intentionally ignored in `events.c` in favor of `SCROLL_*`; behavior depends on libinput event model.
  - Natural-scroll flag flips `relative_direction` only in `handle_pointer_axis` path; `value120` path does not set that field.
  - Unknown button/axis source states are dropped.
- **Study notes**: There are two scroll conversion paths (legacy axis vs `v120`); understand both when debugging wheel precision issues.

### `sources/graphics/wlroots/backend/libinput/switch.c`
- **Purpose**: Handle hardware switch devices/events (lid, tablet mode, optional keypad slide).
- **Important symbols/config**:
  - Impl/init: `libinput_switch_impl`, `init_device_switch`.
  - Mapping helpers: `switch_type_from_libinput`, `switch_state_from_libinput`.
  - Event handler: `handle_switch_toggle`.
  - Compile-time conditional: `HAVE_LIBINPUT_SWITCH_KEYPAD_SLIDE`.
- **Dependencies**: libinput switch event APIs, wlroots switch interface, generated `config.h`.
- **Integration role**: Emits wlroots switch toggle events for power/form-factor policy in compositors.
- **Risks/edge cases**:
  - Switch types/states unknown to mapper are ignored with debug log.
  - Capability presence depends on libinput version + build macro.
- **Study notes**: This module is small but version-sensitive; behavior differs by libinput at compile time.

### `sources/graphics/wlroots/backend/libinput/tablet_pad.c`
- **Purpose**: Initialize/teardown tablet pad devices and translate pad button/ring/strip events.
- **Important symbols/config**:
  - Impl: `libinput_tablet_pad_impl`.
  - Group construction: `add_pad_group_from_libinput` builds `wlr_tablet_pad_group` membership arrays and mode counts.
  - Init/finish: `init_device_tablet_pad`, `finish_device_tablet_pad`.
  - Event handlers: `handle_tablet_pad_button`, `handle_tablet_pad_ring`, `handle_tablet_pad_strip`.
  - Reuses shared mapping helper `button_state_from_libinput`.
- **Dependencies**: libinput tablet-pad + mode-group APIs, wlroots tablet-pad interface, udev syspath extraction.
- **Integration role**: Supplies logical pad topology (groups/modes/controls) and runtime control events.
- **Risks/edge cases**:
  - Allocation failures in group assembly degrade group configuration (logged error).
  - `wl_array_add`/`strdup` return values are not checked here.
  - Correct ref/unref symmetry for mode groups is essential; done via `libinput_tablet_pad_mode_group_ref/unref`.
- **Study notes**: Group topology is precomputed at init; event path later references group/mode IDs from libinput.

### `sources/graphics/wlroots/backend/libinput/tablet_tool.c`
- **Purpose**: Tablet tool tracking (pen/eraser/etc.), capability introspection, and axis/proximity/tip/button event translation.
- **Important symbols/config**:
  - Internal wrapper: `struct tablet_tool` (`wlr_tool` + libinput handle + list link).
  - Impl/init/finish: `libinput_tablet_impl`, `init_device_tablet`, `finish_device_tablet`.
  - Tool cache/factory: `get_tablet_tool` (user-data based), `tool_destroy`.
  - Handle export: `wlr_libinput_get_tablet_tool_handle`.
  - Event handlers: `handle_tablet_tool_axis/proximity/tip/button`.
  - Compile-time conditional: `HAVE_LIBINPUT_BUSTYPE` gates USB bus-type check for vendor/product assignment.
- **Dependencies**: libinput tablet-tool APIs, wlroots tablet interface/events, Linux input `BUS_USB`, config macros, udev syspath.
- **Integration role**: Maintains identity/capabilities for tools across events and emits rich tool events to compositor.
- **Risks/edge cases**:
  - `handle_tablet_tool_*` paths dereference `tool` without null-check after `get_tablet_tool`; relies on successful mapping/allocation.
  - Non-unique tools are destroyed on proximity-out by design; tool lifetime differs by hardware uniqueness.
  - Multiple handlers call `handle_tablet_tool_axis` first, so consumers may receive axis before tip/button.
- **Study notes**: Tool identity persistence is key: unique tools survive across proximity transitions; non-unique tools are ephemeral.

### `sources/graphics/wlroots/backend/libinput/touch.c`
- **Purpose**: Touch device init and translation of touch down/up/motion/cancel/frame events.
- **Important symbols/config**:
  - Impl/init: `libinput_touch_impl`, `init_device_touch` (includes physical size).
  - Routing helper: `device_from_touch`.
  - Event handlers: `handle_touch_down/up/motion/cancel/frame`.
  - Coordinates normalized via libinput transformed getters with extent `1` (compositor-space normalized input).
- **Dependencies**: libinput touch APIs, wlroots touch interface and signals.
- **Integration role**: Emits wlroots touch event stream for gesture/interaction layers above.
- **Risks/edge cases**:
  - `handle_touch_frame` emits frame with `NULL` payload by API design; consumers must not expect event struct.
  - Assumes impl identity in `device_from_touch` via assert.
- **Study notes**: Minimal translation layer; mostly one-to-one field mapping from libinput to wlroots touch events.

