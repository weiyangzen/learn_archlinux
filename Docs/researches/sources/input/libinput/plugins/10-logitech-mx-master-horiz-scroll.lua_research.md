# Research: sources/input/libinput/plugins/10-logitech-mx-master-horiz-scroll.lua

Source group: `group-022664-165bd6a593e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libinput/plugins/10-copilot-key-override.lua`
- **Purpose:** Detects Microsoft Copilot-key sequence (`LEFTMETA` + `LEFTSHIFT` + `F23`) on one specific keyboard VID/PID and rewrites it to a custom key sequence.
- **Important symbols/configuration:** `KEYBOARD_VID`, `KEYBOARD_PID`, `replacement_sequence`, global state `meta_is_down`/`shift_is_down`, `frame()` rewrite logic, `device_new()` device filter.
- **Dependencies:** libinput Lua plugin API (`new-evdev-device`, `evdev-frame`), `evdev` usage constants, frame mutation helpers `prepend_frame`/`append_frame`.
- **Integration role:** Device-scoped key remapper that intercepts and discards original Copilot frame, injecting replacement press/release events.
- **Risks:** Global modifier state is not per-device; assumptions about Copilot frame ordering are hardcoded; plugin is inactive unless `libinput:register({1})` is uncommented.
- **Study notes:** Good reference for multi-event sequence replacement and frame discard semantics (`return {}`).

### FILE: `sources/input/libinput/plugins/10-delay-motion.lua`
- **Purpose:** Adds fixed latency to any frame containing relative motion (`REL_X`/`REL_Y`) by buffering and replaying via timer.
- **Important symbols/configuration:** `DELAY` (1.5s, microseconds), `devices` queue map, `next_timer_expiry`, `timer_expired()` scheduler, `frame()` motion detection/enqueue.
- **Dependencies:** libinput timer API (`timer_set_absolute`, `timer-expired`), per-device `evdev-frame`, `device-removed`.
- **Integration role:** Global timing shim for relative pointer devices; non-motion frames pass through unchanged.
- **Risks:** Uses `table.remove(frames, 1)` (O(n)); whole frame delayed if any motion exists; timer scheduling is global across devices.
- **Study notes:** Demonstrates cross-device queueing and absolute-time replay pattern in plugin layer.

### FILE: `sources/input/libinput/plugins/10-disable-feature.lua`
- **Purpose:** Shows disabling an internal libinput feature (touchpad palm detection) from plugin hook.
- **Important symbols/configuration:** `device:udev_properties()`, check `ID_INPUT_TOUCHPAD`, call `device:disable_feature("touchpad-palm-detection")`.
- **Dependencies:** libinput `new-evdev-device` signal; feature string must match internal feature name.
- **Integration role:** One-shot device initialization override during discovery.
- **Risks:** Broadly disables palm detection on all touchpads; no replacement behavior implemented.
- **Study notes:** Minimal example for policy toggles at device attach time.

### FILE: `sources/input/libinput/plugins/10-dwt.lua`
- **Purpose:** Simple disable-while-typing: keyboard events disable touchpad for 2 seconds; touchpad frames dropped while disabled.
- **Important symbols/configuration:** Global `tp_enabled`, keyboard handler sets `timer_set_relative(2000000)`, timer callback re-enables, touchpad handler returns `{}` when blocked.
- **Dependencies:** udev property routing (`ID_INPUT_KEYBOARD`, `ID_INPUT_TOUCHPAD`), libinput timer and frame hooks.
- **Integration role:** Global cross-device gating between keyboard and touchpad event streams.
- **Risks:** Single global state for all devices; no filtering for specific key types; may over-block in multi-touchpad/keyboard setups.
- **Study notes:** Clear example of event suppression driven by timeout state.

### FILE: `sources/input/libinput/plugins/10-example.lua`
- **Purpose:** Canonical tutorial plugin; swaps left/right mouse buttons and demonstrates timers, device filtering, and udev logging.
- **Important symbols/configuration:** `frame()` button swap (`BTN_LEFT`/`BTN_RIGHT`), `device_new()` capability check via `device:usages()`, recurring `timer_expired()` reschedule.
- **Dependencies:** Core plugin API (`register`, `new-evdev-device`, `evdev-frame`, `timer-expired`), `evdev` constants.
- **Integration role:** Reference implementation showing pre-libinput frame mutation and lifecycle hooks.
- **Risks:** Example code prints all udev properties and sets perpetual timer even when not functionally needed.
- **Study notes:** Best entry point for understanding plugin callback signatures and return behavior (`nil` vs modified frame).

### FILE: `sources/input/libinput/plugins/10-logitech-mx-master-horiz-scroll.lua`
- **Purpose:** Inverts horizontal scroll direction for Logitech Bolt receiver device id `046D:C548`.
- **Important symbols/configuration:** VID/PID filter in `device:info()`, flips `event.value` for `REL_HWHEEL` and `REL_HWHEEL_HI_RES`.
- **Dependencies:** `new-evdev-device`, `evdev-frame`, `evdev` wheel usage constants.
- **Integration role:** Targeted device quirk at plugin layer when built-in quirking is insufficient on Bolt receiver path.
- **Risks:** Receiver-level ID may affect other attached devices behind same receiver; hardcoded device match.
- **Study notes:** Useful pattern for vendor/product-specific event-value transformation.

### FILE: `sources/input/libinput/plugins/10-pointer-go-faster.lua`
- **Purpose:** Multiplies relative pointer motion by 3.
- **Important symbols/configuration:** Device capability check `usages[REL_X]`; frame loop scales `REL_X` and `REL_Y` values.
- **Dependencies:** `new-evdev-device`, `evdev-frame`, relative axis constants.
- **Integration role:** Straightforward pointer acceleration override before libinput processing.
- **Risks:** No clamping or precision handling; simple multiplier can feel jumpy or break expected accel profile.
- **Study notes:** Minimal example of in-place numeric transform of motion events.

### FILE: `sources/input/libinput/plugins/10-pointer-go-slower.lua`
- **Purpose:** Reduces pointer speed to roughly one-third while preserving sub-unit motion via remainder accumulation.
- **Important symbols/configuration:** `remainders` per device, `split(v)` integer/fraction separation with sign handling, `decelerate()` carry logic, cleanup on `device-removed`.
- **Dependencies:** Relative axis frame hooks, Lua math ops, per-device state map.
- **Integration role:** Precision-preserving deceleration shim for relative motion devices.
- **Risks:** Stateful math per device can drift if assumptions break; independent handling of X/Y events depends on frame composition.
- **Study notes:** Good example of fractional accumulation technique to avoid losing small deltas after scaling.

### FILE: `sources/input/libinput/plugins/10-tablet-mouse-control.lua`
- **Purpose:** Converts tablet stylus input into mouse/pointer events by forwarding mapped events to a mouse device.
- **Important symbols/configuration:** Globals `pointer_device`, `tablet_device`, `maximum_x/y`; `setup()` copies tablet ABS info to pointer; `on_tablet_frame()` maps `ABS_X/Y`, `BTN_TOUCH/STYLUS/STYLUS2` to mouse usages; optional `adjust_for_aspect_ratio()`.
- **Dependencies:** Device classification via udev (`ID_INPUT_TABLET`, `ID_INPUT_MOUSE`), absinfo APIs (`absinfos`, `set_absinfo`), frame append/discard behavior.
- **Integration role:** Cross-device bridge: tablet becomes controller for pointer device while original tablet frames are suppressed (when pointer exists).
- **Risks:** Global single-tablet/single-pointer design; aspect correction is hardcoded example; drops non-mapped tablet signals (pressure/tilt/etc.).
- **Study notes:** Most complex sample; illustrates bidirectional device setup, dynamic attach/remove handling, and event remapping across device types.

### FILE: `sources/input/libinput/plugins/10-wheel-to-button.lua`
- **Purpose:** Reinterprets wheel direction as press/release of a chosen button (`BTN_EXTRA`).
- **Important symbols/configuration:** `wheel_button`, per-device `button_states`, `evdev_frame()` converts `REL_WHEEL` to button transitions and drops `REL_WHEEL_HI_RES`, optional `enable_evdev_usage(wheel_button)`.
- **Dependencies:** Wheel-capable device detection, event rewrite hooks, device removal cleanup.
- **Integration role:** Input semantic conversion plugin (scroll gesture to button state machine).
- **Risks:** Assumes sign of `REL_WHEEL` maps directly to down/up intent; high-res wheel data discarded by design.
- **Study notes:** Demonstrates adding missing evdev capability and maintaining per-device logical button latch.

### FILE: `sources/input/libinput/plugins/meson.build`
- **Purpose:** Build/install helper for plugin examples by copying listed Lua scripts.
- **Important symbols/configuration:** `plugins` array defines inclusion set/order; `fs = import('fs')`; `fs.copyfile(plugin)` in loop.
- **Dependencies:** Meson `fs` module; plugin files present in same directory.
- **Integration role:** Packaging/staging of sample plugins into build artifacts/install tree.
- **Risks:** Manual plugin list can drift from directory contents; order in list affects copied sequence only, not runtime behavior by itself.
- **Study notes:** Useful for discovering official sample plugin surface and expected filenames.

