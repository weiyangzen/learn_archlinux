# Research: sources/input/libinput/src/evdev-mt-touchpad-thumb.c

Source group: `group-022667-351dd5c6ea38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libinput/src/evdev-mt-touchpad-tap.c`
- **Purpose**: Implements touchpad tap/clickfinger behavior as a strict state machine (1/2/3-finger taps, drag, drag-lock, double-tap interaction, palm/thumb interaction).
- **Important symbols/config**:
  - Time/motion constants: `DEFAULT_TAP_TIMEOUT_PERIOD`, `DEFAULT_DRAG_TIMEOUT_PERIOD_BASE`, `DEFAULT_DRAGLOCK_TIMEOUT_PERIOD`, `DEFAULT_TAP_MOVE_THRESHOLD`.
  - Core FSM: `enum tp_tap_state` transitions via `tp_tap_handle_event()` and per-state handlers.
  - Output path: `tp_tap_notify()` maps finger count to logical button depending on `tap.map`.
  - Runtime options: enable/disable tap, button map, drag, drag-lock (`tp_tap_config_*`).
- **Dependencies**:
  - Touch lifecycle and per-touch flags from `tp_dispatch`/`tp_touch` (`evdev-mt-touchpad.h`).
  - Gesture/button systems (`tp_gesture_*`, clickpad button events) and timer framework (`libinput_timer_*`).
  - Thumb/palm detectors (`tp_thumb_ignored*`, `t->palm.state`).
- **Integration role**:
  - Called from touchpad event pipeline via `tp_tap_handle_state()`.
  - Can suppress/shape motion handling while tap decision is pending (`filter_motion` return).
  - Exposes helpers queried by other modules (`tp_tap_dragging`, `tp_tap_dragging_or_double_tapping`).
- **Risks**:
  - High complexity and transition sensitivity; explicit warning says FSM edits must match external diagram.
  - Many corner cases for palm conversion and saved timestamps (`saved_press_time` reuse).
  - Behavior depends on ordering with button/gesture state; regressions can be subtle.
- **Study notes**:
  - Start from `tp_tap_handle_state()` entry and follow emitted events in `tp_tap_notify()`.
  - Trace a few canonical paths: single tap, tap-and-drag, two-finger tap, palm/ thumb interruption.
  - Cross-check with state diagram in `doc/touchpad-tap-state-machine.svg`.

## FILE: `sources/input/libinput/src/evdev-mt-touchpad-thumb.c`
- **Purpose**: Detects and suppresses thumb contacts to reduce accidental pointer/gesture/tap input.
- **Important symbols/config**:
  - Thumb FSM: `THUMB_STATE_FINGER/JAILED/PINCH/SUPPRESSED/REVIVED/...`.
  - Spatial heuristics: `upper_thumb_line`, `lower_thumb_line`, exclusion area checks.
  - Pressure/size heuristics: `tp_thumb_detect_pressure_size()` gated by quirks thresholds.
  - Context heuristics: multi-finger distance (`SCROLL_MM_X/Y`), speed-based suppression, `THUMB_TIMEOUT`.
- **Dependencies**:
  - Per-touch motion speed counters (`t->speed.exceeded_count`) from main touchpad processing.
  - Scroll mode (`tp->scroll.method`) and gesture state (`tp->gesture.state`).
  - Quirks database for thumb thresholds.
- **Integration role**:
  - Updated per-touch in `tp_thumb_update_touch()` and per-frame multifinger context in `tp_thumb_update_multifinger()`.
  - Exposes filtering predicates used by tap/gesture/pointer paths: `tp_thumb_ignored*`.
- **Risks**:
  - Heuristic conflicts between scrolling/pinch/tap can misclassify valid touches as thumb.
  - Stateful revival/suppression transitions are easy to regress if event order changes.
  - Device-specific threshold quality heavily impacts correctness.
- **Study notes**:
  - Follow state transitions through `tp_thumb_set_state()` log stream.
  - Validate behavior in three scenarios: resting thumb + one finger move, 2fg scroll, pinch start/end.

## FILE: `sources/input/libinput/src/evdev-mt-touchpad.c`
- **Purpose**: Main touchpad dispatcher and processing pipeline for evdev MT/ST devices: touch tracking, motion filtering, palm/thumb/tap/gesture/button/scroll integration, suspend/resume, and device pairing logic.
- **Important symbols/config**:
  - Processing stages: `tp_pre_process_state()` → `tp_process_state()` → `tp_post_events()` → `tp_post_process_state()`.
  - Touch lifecycle helpers: `tp_new_touch`, `tp_begin_touch`, `tp_maybe_end_touch`, `tp_end_touch`.
  - Motion quality controls: jump detection (`tp_detect_jumps`, MSC timestamp fix), hysteresis/wobble detection, speed calculation.
  - Feature init/config: accel profiles, scrolling, DWT/DWTP, palm detection, thumb detection, tap/buttons/gestures.
  - Suspend triggers: `SUSPEND_*` flags for external mouse, lid, tablet mode, send-events mode.
- **Dependencies**:
  - Heavy use of `libevdev`, `libinput` timers/listeners, quirks, optional `libwacom`.
  - Internal submodules: tap/buttons/edge-scroll/gesture/thumb implementations.
- **Integration role**:
  - Central event consumer in `tp_interface_process()` (called by evdev dispatch/plugin path).
  - Owns touchpad-level policy decisions across all subfeatures.
  - Handles inter-device coordination (keyboard for DWT, trackpoint, lid/tablet switches, external mouse, paired tablet rotation).
- **Risks**:
  - Very high coupling; behavior depends on strict phase ordering and shared mutable state.
  - Numerous vendor/model quirks and fallbacks can create hard-to-test branches.
  - Fake-touch and slot-recovery logic for legacy hardware is fragile.
- **Study notes**:
  - Read top-down by lifecycle: init (`tp_init`) then frame processing (`tp_interface_process`/`tp_handle_state`).
  - Track key state variables across phases: `nfingers_down`, `queued`, per-touch `state/dirty/history`.
  - Build scenario traces for suspend/resume and DWT/trackpoint interactions.

## FILE: `sources/input/libinput/src/evdev-mt-touchpad.h`
- **Purpose**: Shared definitions for touchpad subsystem: enums, structs, inline helpers, and cross-module function declarations.
- **Important symbols/config**:
  - Core enums: touch states, palm/tap/thumb/gesture/button states, queued event flags.
  - Primary data models: `struct tp_touch` and `struct tp_dispatch` (all runtime state).
  - Utility macros/helpers: `tp_for_each_touch`, coordinate scaling/normalization helpers.
- **Dependencies**:
  - Includes core evdev/timer interfaces and exposes APIs consumed by `tap`, `thumb`, `button`, `gesture`, `scroll` modules.
- **Integration role**:
  - Contract layer that keeps all touchpad source files consistent.
  - Any field or enum changes ripple across most touchpad logic.
- **Risks**:
  - Struct evolution can silently break invariants across modules.
  - Shared-state density encourages hidden coupling.
- **Study notes**:
  - Use this as the “state map” while reading `.c` files.
  - Pay special attention to per-touch substructures (`tap`, `palm`, `speed`, `history`) and their owners.

## FILE: `sources/input/libinput/src/evdev-plugin.c`
- **Purpose**: Registers a libinput plugin that dispatches evdev frames into per-device `evdev_dispatch` interfaces.
- **Important symbols/config**:
  - `evdev_process_frame()` flushes timers then calls dispatch `process`.
  - `evdev_device_dispatch_frame()` runs frame and resets it to mark consumption.
  - Plugin interface hooks only `device_added` and `evdev_frame`; others are `NULL`.
- **Dependencies**:
  - `libinput-plugin` APIs, evdev dispatch interface, timer flush.
- **Integration role**:
  - Glue layer between plugin framework and legacy evdev dispatch processing.
- **Risks**:
  - Ordering sensitivity: timer flush before frame processing is deliberate.
  - Minimal hooks mean lifecycle assumptions are delegated elsewhere.
- **Study notes**:
  - Good entry point to understand how evdev event frames enter touchpad/tablet dispatch paths.

## FILE: `sources/input/libinput/src/evdev-plugin.h`
- **Purpose**: Small declaration header for evdev plugin registration.
- **Important symbols/config**:
  - `libinput_evdev_dispatch_plugin(struct libinput *libinput)`.
- **Dependencies**:
  - `libinput-plugin.h`, `libinput.h`.
- **Integration role**:
  - Public/internal interface boundary for plugin bootstrap.
- **Risks**:
  - Low; mostly ABI/signature stability.
- **Study notes**:
  - Pair with `evdev-plugin.c`; no hidden behavior here.

## FILE: `sources/input/libinput/src/evdev-tablet-pad-leds.c`
- **Purpose**: Manages tablet pad mode groups, mode toggle buttons, and LED-backed mode detection (primarily Wacom via libwacom/sysfs).
- **Important symbols/config**:
  - Structures: `pad_led_group`, `pad_mode_toggle_button`, `pad_mode_led`.
  - LED mode readback: `pad_led_group_get_mode()` reads sysfs brightness FDs.
  - Group construction: `pad_add_mode_group()`, fallback single-group init.
  - Mode switching on button press: `pad_button_update_mode()`.
- **Dependencies**:
  - `evdev-tablet-pad.h`, optional `libwacom`, sysfs paths, restricted open/close helpers.
- **Integration role**:
  - Supplies pad mode group metadata used when reporting button/ring/strip/dial events.
  - Bridges hardware LED state to logical current mode.
- **Risks**:
  - Sysfs path assumptions and LED semantics are device-specific.
  - libwacom metadata mismatches can break group mapping.
  - Fallback mode grouping may hide device-specific granularity.
- **Study notes**:
  - Trace initialization path: libwacom-derived groups first, fallback if unavailable.
  - Inspect how button flags map to group indices and target mode semantics.

## FILE: `sources/input/libinput/src/evdev-tablet-pad.c`
- **Purpose**: Evdev dispatch implementation for tablet pad devices (buttons, rings, strips, dials, mode-aware event emission, left-handed behavior).
- **Important symbols/config**:
  - Event handling: `pad_process_event()` routes EV_REL/ABS/KEY/SYN.
  - Axis normalization: Wacom-specific ring/strip normalization helpers.
  - Button edge detection: `pad_get_buttons_pressed/released`, mapped emission via `pad_notify_button_mask`.
  - Flush point: `pad_flush()` emits aggregated updates per SYN frame.
- **Dependencies**:
  - `evdev-tablet-pad-leds.c` for mode groups and toggle behavior.
  - Optional `libwacom` for button mapping and reversibility.
- **Integration role**:
  - Device-specific dispatch plugged into generic evdev framework (`evdev_tablet_pad_create`).
  - Exposes query helpers for pad capabilities (buttons/rings/strips/dials/groups).
- **Risks**:
  - Duplicate ABS events in one frame require heuristics (`pad_update_changed_axis`).
  - Vendor-specific normalization assumptions can affect consistency.
  - Mapping fallback order (libwacom vs kernel codes) impacts button identity.
- **Study notes**:
  - Follow event frame path to `pad_flush()` to see actual notification boundaries.
  - Validate mapping tables (`button_map`) before debugging wrong button indices.

## FILE: `sources/input/libinput/src/evdev-tablet-pad.h`
- **Purpose**: Shared declarations/state for tablet pad dispatch and mode/axis/button mapping.
- **Important symbols/config**:
  - `enum pad_status`, `enum pad_axes`, `struct pad_dispatch`.
  - Key/button map encoding macros (`map_set_button_map`, `map_set_key_map`, `map_is_*`).
- **Dependencies**:
  - Core evdev types; optional `WacomDevice` typedef fallback when libwacom missing.
- **Integration role**:
  - Contract between pad core (`evdev-tablet-pad.c`) and LED/mode logic (`evdev-tablet-pad-leds.c`).
- **Risks**:
  - Bitmask/mapping encoding correctness is critical for event identity.
- **Study notes**:
  - Keep this open while reading pad source to decode status flags and mapping semantics.

