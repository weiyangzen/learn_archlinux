# Research: sources/input/libinput/src/evdev-mt-touchpad-edge-scroll.c

Source group: `group-022666-3a2c02af5ca4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/src/builddir.h`

- **Purpose:** Debug-build helper to detect whether the running binary is executed from `MESON_BUILD_ROOT`.
- **Important symbols/config:**
  - `builddir_lookup(char **builddir)` (inline, returns `bool`)
  - Compile-time gates: `IS_DEBUG_BUILD`, `MESON_BUILD_ROOT`
  - Uses `/proc/self/exe` via `readlink`, compares dirname to build root.
- **Dependencies:** `config.h`, `unistd.h`, `util-strings.h` (`streq`, `safe_strdup`), `PATH_MAX`.
- **Integration role:** Lets runtime code conditionally enable behavior for in-build-tree execution without hardcoding paths.
- **Risks:** Linux `/proc` dependency; silently returns `false` for many failure modes; only active for debug builds.
- **Study notes:** Check where `builddir_lookup` is consumed to understand which debug-only features depend on this detection.

---

## `sources/input/libinput/src/evdev-fallback.c`

- **Purpose:** Main “fallback” evdev dispatch path converting raw `EV_*` events into libinput pointer/touch/key/switch events when specialized dispatchers are not used.
- **Important symbols/config:**
  - Core dispatch path: `fallback_interface_process_event()`, `fallback_handle_state()`, `fallback_dispatch_create()`
  - Event accumulation via `dispatch->pending_event` and flush on `EV_SYN`
  - Touch handling: ST/MT state flush (`fallback_flush_st_*`, `fallback_flush_mt_*`, palm/arbitration checks)
  - Wheel handling: hi-res v120 + legacy low-res + Lenovo ScrollPoint special case
  - Device mode/switch logic: lid, tablet mode, keypad slide, rotation config, left-handed + button-scroll config transitions
- **Dependencies:** `evdev-fallback.h`, `util-input-event.h`, libevdev APIs, libinput timers/listeners, pointer/scroll/filter helpers in evdev core.
- **Integration role:** Central glue layer between kernel event stream and higher-level libinput event model; coordinates per-device config/state and paired-device interactions.
- **Risks:**
  - High state-machine complexity (touch slots, palms, arbitration, button/key masks) can regress subtly.
  - Multiple asynchronous timers/listeners (arbitration, debounce, paired devices) increase lifecycle risk.
  - Mixed wheel units and transformations require careful consistency (hi-res vs low-res paths).
- **Study notes:** Trace one full frame: `EV_*` ingestion → `pending_event` bits → `fallback_handle_state()` flush order; then separately trace suspend/remove neutralization path.

---

## `sources/input/libinput/src/evdev-fallback.h`

- **Purpose:** Data model and inline helpers for fallback dispatcher state.
- **Important symbols/config:**
  - `struct fallback_dispatch` (rotation, abs/mt/rel/wheel, switches, debounce, lid, arbitration, key masks)
  - Enums: `debounce_state`, `mt_slot_state`, `palm_state`
  - Key-mask helpers: `hw_set_key_down`, `hw_key_has_changed`, `hw_key_update_last_state`, `hw_is_key_down`
- **Dependencies:** `evdev.h`, `util-input-event.h`, `config.h`.
- **Integration role:** Shared contract between fallback implementation and other compilation units (e.g., debounce handling).
- **Risks:** Struct is broad and tightly coupled; field misuse can desynchronize key/touch state.
- **Study notes:** Map each `fallback_dispatch` sub-struct to the corresponding handler block in `evdev-fallback.c`.

---

## `sources/input/libinput/src/evdev-frame.h`

- **Purpose:** Strongly-typed evdev event abstraction plus fixed-size event-frame container and capability-mask helpers.
- **Important symbols/config:**
  - `enum evdev_usage` + `DECLARE_NEWTYPE(evdev_usage, uint32_t)`
  - `struct evdev_event`, conversion helpers to/from `struct input_event`
  - `struct evdev_frame` lifecycle: `new/ref/unref/reset/append/set/clone`
  - `struct evdev_mask` with per-type/code tracking (`ev`, `rel`, `sw`, `key`, `btn`, `abs`)
- **Dependencies:** Linux input headers, `util-bits.h`, `util-newtype.h`, `util-mem.h`.
- **Integration role:** Shared low-level API used across input processing to avoid raw `(type,code)` mistakes and to batch SYN_REPORT-terminated frames.
- **Risks:** Fixed frame size can return `-ENOMEM` if callers underestimate max events; timestamp semantics depend on caller discipline.
- **Study notes:** Review append semantics around SYN_REPORT replacement and count handling; this is critical for frame correctness.

---

## `sources/input/libinput/src/evdev-middle-button.c`

- **Purpose:** Left+right chord emulation of middle mouse button via explicit state machine.
- **Important symbols/config:**
  - Timeout: `MIDDLEBUTTON_TIMEOUT` (50ms)
  - State/event handlers `evdev_middlebutton_*_handle_event`
  - Filter entrypoint: `evdev_middlebutton_filter_button()`
  - Config API hooks: `evdev_middlebutton_set/get/get_default`, `evdev_init_middlebutton()`
- **Dependencies:** `evdev.h`, timer infra, button notify functions.
- **Integration role:** Sits in button event path and may suppress/remap physical button events before they reach clients.
- **Risks:** State-machine edits must stay aligned with documented SVG; timing edge cases (fast taps/chords) are regression-prone.
- **Study notes:** Verify behavior by following transitions for four scenarios: simple left click, simple right click, L+R chord, and “other button while pending.”

---

## `sources/input/libinput/src/evdev-mt-touchpad-buttons.c`

- **Purpose:** Touchpad button interpretation: softbutton areas, clickpad behavior, clickfinger mapping, top buttons, and middle-emulation interplay.
- **Important symbols/config:**
  - Softbutton state machine (`BUTTON_STATE_*`, `BUTTON_EVENT_*`) with per-touch timers
  - Area geometry init: `tp_init_softbuttons()`, `tp_init_top_softbuttons()`
  - Click method config: button areas vs clickfinger (`tp_button_config_click_*`)
  - Event posting: `tp_post_clickpadbutton_buttons()`, `tp_post_physical_buttons()`
- **Dependencies:** `evdev-mt-touchpad.h`, `util-input-event.h`, quirk/model flags, middlebutton module.
- **Integration role:** Converts touch location + physical click state into final button events for touchpads and clickpads.
- **Risks:** Heavy quirk- and geometry-dependent logic; subtle interactions with thumb/palm/gesture paths and left-handed remapping.
- **Study notes:** Study click method switching effects on `bottom_area.top_edge`; this is the key mechanism that changes behavior without rewriting touch states.

---

## `sources/input/libinput/src/evdev-mt-touchpad-edge-scroll.c`

- **Purpose:** Implements edge-scrolling detection and scroll event emission via per-touch edge-state machine.
- **Important symbols/config:**
  - Thresholds: `DEFAULT_SCROLL_THRESHOLD`, lock timeout (300ms)
  - Edge state machine: `EDGE_SCROLL_TOUCH_STATE_*`, `SCROLL_EVENT_*`
  - Core APIs: `tp_edge_scroll_handle_state()`, `tp_edge_scroll_post_events()`, `tp_edge_scroll_stop_events()`
- **Dependencies:** `evdev-mt-touchpad.h`, timer infra, motion normalization/filtering.
- **Integration role:** Alternative scroll method (`LIBINPUT_CONFIG_SCROLL_EDGE`) that suppresses pointer movement for edge-active touches and emits axis events.
- **Risks:** Ambiguity in bottom-right corner direction lock; interactions with software button areas intentionally disable timeout-based edge lock.
- **Study notes:** Follow one touch from `TOUCH_BEGIN` near edge through `EDGE_NEW` thresholding to `EDGE`, then release/stop event behavior.

---

## `sources/input/libinput/src/evdev-mt-touchpad-gestures.c`

- **Purpose:** Large touchpad gesture engine for hold, pointer motion, two-finger scroll, pinch, swipe, and 3-finger drag/swipe arbitration.
- **Important symbols/config:**
  - Gesture states/events: `GESTURE_STATE_*`, `GESTURE_EVENT_*`
  - Timers: hold, finger-count switch debounce, 3fg drag release, 3fg drag-or-swipe decision
  - Detection logic: movement thresholds, direction comparisons, pinch disambiguation, thumb suppression interactions
  - Public flow: `tp_gesture_update_finger_state()`, `tp_gesture_post_events()`, `tp_gesture_cancel()/stop()`
  - Config hooks: hold enablement + 3fg drag settings (`tp_init_gesture()`)
- **Dependencies:** `evdev-mt-touchpad.h`, gesture notify APIs, tap/thumb subsystems, motion/scroll filtering.
- **Integration role:** Central arbitration layer deciding whether current multi-touch interaction becomes pointer motion vs specific gesture stream.
- **Risks:**
  - Very high state complexity with timer-driven transitions.
  - Tight coupling to tap/thumb/clickpad logic can cause cross-feature regressions.
  - Multiple disambiguation heuristics (distance/time/slope) are sensitive to tuning changes.
- **Study notes:** Build a transition map for common paths: 2fg scroll, 2fg pinch, 3fg drag, and hold-and-motion; then verify where cancellations emit proper *_END vs *_CANCEL events.

