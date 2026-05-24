# Research: sources/input/libinput/src/libinput-plugin-tablet-proximity-timer.h

Source group: `group-022669-60557171a481`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libinput/src/filter-low-dpi.c`
- **Purpose:** Adaptive pointer acceleration variant for low-DPI mice (<1000 DPI), preserving low-speed pixel precision while boosting high-speed travel.
- **Important symbols/config:** `pointer_accelerator_low_dpi`, `pointer_accel_profile_linear_low_dpi()`, `DEFAULT_THRESHOLD/MINIMUM_THRESHOLD`, `DEFAULT_ACCELERATION`, `DEFAULT_INCLINE`; DPI-dependent scaling (`max_accel /= dpi_factor`, `threshold *= dpi_factor`).
- **Dependencies/integration:** Uses `trackers_*` velocity history and `calculate_acceleration_simpsons()` from `filter.c`; exports `create_pointer_accelerator_filter_linear_low_dpi()`.
- **Risks/study notes:** Heavy “magic-number” tuning; profile assumes `dpi_factor < 1` (comment expectation) and uses device-native units unlike normalized mouse path.

### `sources/input/libinput/src/filter-mouse.c`
- **Purpose:** Main adaptive mouse acceleration filter using normalized 1000-DPI space.
- **Important symbols/config:** `pointer_accelerator`, `pointer_accel_profile_linear()`, threshold/accel/incline speed tuning in `accelerator_set_speed()`, wheel pass-through logic in `accelerator_filter_scroll()`.
- **Dependencies/integration:** Calls `normalize_for_dpi()`, `trackers_velocity()`, Simpson averaging; interface wired via `accelerator_interface`; factory `create_pointer_accelerator_filter_linear()`.
- **Risks/study notes:** Behavior depends on empirically tuned constants; scroll path intentionally bypasses acceleration for wheel events.

### `sources/input/libinput/src/filter-private.h`
- **Purpose:** Internal acceleration/filter contracts and shared velocity-tracker utilities.
- **Important symbols/config:** `motion_filter_interface`, `motion_filter`, `pointer_tracker`, `pointer_trackers`, `pointer_delta_smoothener`, inline unit conversions and `normalize_for_dpi()`.
- **Dependencies/integration:** Bridges public `filter.h` API to per-device implementations; declares `calculate_acceleration_simpsons()` and tracker lifecycle APIs implemented in `filter.c`.
- **Risks/study notes:** Private ABI-like surface across many C files; changes here cascade broadly across all filter implementations.

### `sources/input/libinput/src/filter-tablet.c`
- **Purpose:** Flat (non-adaptive) tablet motion scaling for tablet tools, with distinct handling for tablet “mouse/lens” vs pen-like tools.
- **Important symbols/config:** `tablet_accelerator_flat`, `tablet_accelerator_filter_flat_mouse()`, `tablet_accelerator_filter_flat_pen()`, `DPI_CONVERSION` constant.
- **Dependencies/integration:** Uses `libinput_tablet_tool_get_type()` from tool data; exposed by `create_pointer_accelerator_filter_tablet()`.
- **Risks/study notes:** Strong trial-and-error constants and assumptions (e.g., 96 DPI display mapping); cross-tablet consistency may vary.

### `sources/input/libinput/src/filter-touchpad-flat.c`
- **Purpose:** Flat touchpad profile (constant scaling, no adaptive velocity curve).
- **Important symbols/config:** `TP_MAGIC_SLOWDOWN_FLAT`, `touchpad_accelerator_flat.factor`, `accelerator_set_speed_touchpad_flat()` with clamp `max(0.005, 1 + speed_adjustment)`.
- **Dependencies/integration:** Uses `normalize_for_dpi()`; scroll handler keeps wheel events unaccelerated.
- **Risks/study notes:** “Flat” still applies fixed slowdown multiplier; user expectations of true 1:1 may differ from implementation.

### `sources/input/libinput/src/filter-touchpad-x230.c`
- **Purpose:** Legacy special-case adaptive filter for Lenovo X230 touchpad/trackpoint behavior.
- **Important symbols/config:** `pointer_accelerator_x230`, X230-specific constants (`X230_MAGIC_SLOWDOWN`, `X230_TP_MAGIC_LOW_RES_FACTOR`), custom profile `touchpad_lenovo_x230_accel_profile()`.
- **Dependencies/integration:** Uses tracker history and local Simpson averaging helper; factory `create_pointer_accelerator_filter_lenovo_x230()`.
- **Risks/study notes:** Explicitly marked “DO NOT TOUCH”; brittle behavior tuned to one hardware family and intentionally duplicated logic.

### `sources/input/libinput/src/filter-touchpad.c`
- **Purpose:** Main adaptive touchpad acceleration with slower baseline than mouse and nonlinear speed-setting mapping.
- **Important symbols/config:** `TP_MAGIC_SLOWDOWN`, `speed_factor()` (`pow(s+1,2.38)*0.95+0.05`), profile `touchpad_accel_profile_linear()`, `threshold=130` mm/s default.
- **Dependencies/integration:** Tracker velocity in device units; normalization after applying accel factor; optional timestamp smoothener (`pointer_delta_smoothener_create()`).
- **Risks/study notes:** Multiple stacked scaling factors (`baseline`, speed factor, magic slowdown) can complicate tuning/debugging.

### `sources/input/libinput/src/filter-trackpoint-flat.c`
- **Purpose:** Flat trackpoint filter using only constant multiplier + speed factor curve.
- **Important symbols/config:** `trackpoint_flat_accelerator`, MyCurveFit-generated `speed_factor()`, `multiplier` from quirks/config.
- **Dependencies/integration:** Used by `create_pointer_accelerator_filter_trackpoint_flat()`; wheel scroll events remain unaccelerated.
- **Risks/study notes:** Curve fit is opaque and highly empirical; no velocity-adaptive logic, so feel relies on accurate multiplier.

### `sources/input/libinput/src/filter-trackpoint.c`
- **Purpose:** Adaptive trackpoint acceleration tuned for pressure-based devices.
- **Important symbols/config:** `trackpoint_accel_profile()` logistic-like curve, per-device `multiplier`, `speed_factor()` mapping, tracker smoothing.
- **Dependencies/integration:** Uses `trackers_feed/velocity`; factory `create_pointer_accelerator_filter_trackpoint()` sets smoothener (10ms).
- **Risks/study notes:** Depends on quirks-provided multiplier since physical max deltas are device-specific/unreliable.

### `sources/input/libinput/src/filter.c`
- **Purpose:** Core dispatch and shared acceleration math/tracker implementation for all motion filters.
- **Important symbols/config:** `filter_dispatch*`, `trackers_*`, `MOTION_TIMEOUT` (1000ms), `MAX_VELOCITY_DIFF`, `calculate_acceleration_simpsons()`.
- **Dependencies/integration:** Called by device-specific filter modules via `motion_filter_interface`; centralizes lifetime/restart/speed and velocity estimation.
- **Risks/study notes:** Tracker heuristics (direction gating, timeout behavior, velocity diff limits) directly shape perceived pointer smoothness and latency.

### `sources/input/libinput/src/filter.h`
- **Purpose:** Public filter API declarations and factory/profile entrypoints.
- **Important symbols/config:** `filter_dispatch`, `filter_dispatch_constant`, `filter_dispatch_scroll`, `enum filter_scroll_type`, constructors for each device/profile type.
- **Dependencies/integration:** Shared by libinput internals using motion filters; references `libinput_config_accel_profile` and config structs.
- **Risks/study notes:** API stability matters; comments document normalization contract (output in 1000-DPI-equivalent coordinates).

### `sources/input/libinput/src/libinput-feature.h`
- **Purpose:** Enumerates toggleable internal features handled by plugin system.
- **Important symbols/config:** `enum libinput_feature` includes button/wheel debouncing and touchpad feature flags.
- **Dependencies/integration:** Used by plugins and plugin system notifications (`feature_disabled` hooks).
- **Risks/study notes:** Enum ordering/values form implicit contract across plugin codepaths.

### `sources/input/libinput/src/libinput-git-version.h.in`
- **Purpose:** Build-time template exposing git/VCS version string.
- **Important symbols/config:** `#define LIBINPUT_GIT_VERSION "@VCS_TAG@"`.
- **Dependencies/integration:** Filled by build system; consumed for version reporting/logging.
- **Risks/study notes:** Accuracy depends on build tooling substituting `@VCS_TAG@` correctly.

### `sources/input/libinput/src/libinput-log.h`
- **Purpose:** Logging interface and convenience macros (including ratelimited variants).
- **Important symbols/config:** `log_debug/info/error`, `log_bug_*`, `log_msg[_ratelimit|_va]`, `log_is_logged()`.
- **Dependencies/integration:** Used pervasively by core and plugins; depends on `util-ratelimit.h` and `libinput` log priority enums.
- **Risks/study notes:** Correct printf attributes prevent format bugs; ratelimiting is critical to avoid log spam from noisy hardware issues.

### `sources/input/libinput/src/libinput-plugin-button-debounce.c`
- **Purpose:** Plugin state machine for pointer button contact bounce/spurious-release mitigation.
- **Important symbols/config:** Complex `enum debounce_state/event`, dual timers (`25ms` bounce, `12ms` spurious), `debounce_notify_button()` frame rewriting.
- **Dependencies/integration:** Integrates with plugin framework (`device_added`, `evdev_frame`, timers, feature disable), evdev frame mutation, udev/quirks filtering.
- **Risks/study notes:** High state complexity and many edge transitions; correctness depends on strict event ordering and timer interactions.

### `sources/input/libinput/src/libinput-plugin-button-debounce.h`
- **Purpose:** Declaration for button debounce plugin registration.
- **Important symbols/config:** `libinput_debounce_plugin(struct libinput *)`.
- **Dependencies/integration:** Called by plugin/bootstrap code to install plugin.
- **Risks/study notes:** Minimal header; lifecycle/behavior entirely in `.c`.

### `sources/input/libinput/src/libinput-plugin-lua.c`
- **Purpose:** Lua sandbox plugin runtime enabling scripted device/frame manipulation.
- **Important symbols/config:** `LIBINPUT_PLUGIN_VERSION=1`, Lua metatables (`LibinputPlugin`, `EvdevDevice`), signal connection APIs, timer APIs, sandboxed `_ENV`, 1s execution timeout via Lua hook.
- **Dependencies/integration:** Binds libinput plugin callbacks to Lua; can inspect/modify evdev capabilities, absinfo, frames, and disable features.
- **Risks/study notes:** Security/perf sensitive: sandbox escape surface, script timeouts, frame mutation correctness, lifetime of `EvdevDevice` userdata after removal.

### `sources/input/libinput/src/libinput-plugin-lua.h`
- **Purpose:** Constructor declaration for loading Lua plugin from filesystem path.
- **Important symbols/config:** `libinput_lua_plugin_new_from_path(libinput, path)`.
- **Dependencies/integration:** Used by plugin loader/autoload mechanisms.
- **Risks/study notes:** Header is thin; error handling and sandbox setup live in implementation.

### `sources/input/libinput/src/libinput-plugin-mouse-wheel-lowres.c`
- **Purpose:** Emulates high-resolution wheel events for devices that only expose low-resolution wheel axes.
- **Important symbols/config:** On `REL_WHEEL/HWHEEL`, append corresponding `*_HI_RES` event with `value * 120`; filters duplicate real hi-res events when quirks re-enable axes.
- **Dependencies/integration:** Plugin hooks into `device_new` and `evdev_frame`; uses evdev frame rewrite and usage subscription.
- **Risks/study notes:** Assumes 120 units per detent convention; mixed real/emulated streams can be tricky on quirked devices.

### `sources/input/libinput/src/libinput-plugin-mouse-wheel-lowres.h`
- **Purpose:** Registration declaration for low-res wheel emulation plugin.
- **Important symbols/config:** `libinput_mouse_plugin_wheel_lowres()`.
- **Dependencies/integration:** Bootstrap/include plumbing.
- **Risks/study notes:** No local logic.

### `sources/input/libinput/src/libinput-plugin-mouse-wheel.c`
- **Purpose:** Wheel debouncing/accumulation plugin for high-resolution scroll streams and direction-change handling.
- **Important symbols/config:** State machine (`NONE`, `ACCUMULATING_SCROLL`, `SCROLLING`), thresholds `ACC_V120_TRIGGER_THRESHOLD`/`ACC_V120_THRESHOLD`, timeout `500ms`, strategy enum (`MAYBE/ACCUMULATE/ALWAYS_ACCUMULATE`).
- **Dependencies/integration:** Device/frame callbacks, timer, ratelimited kernel-warning logs, feature disable path (`LIBINPUT_FEATURE_WHEEL_DEBOUNCING`).
- **Risks/study notes:** Heuristic strategy switching based on observed hi-res values can affect feel; direction/timeout interactions can drop or delay small deltas.

### `sources/input/libinput/src/libinput-plugin-mouse-wheel.h`
- **Purpose:** Registration declaration for wheel debouncing plugin.
- **Important symbols/config:** `libinput_mouse_plugin_wheel()`.
- **Dependencies/integration:** Used by plugin initialization.
- **Risks/study notes:** No implementation details here.

### `sources/input/libinput/src/libinput-plugin-mtdev.c`
- **Purpose:** Plugin wrapper to transform type-A multitouch streams into slot-based type-B semantics via `mtdev`.
- **Important symbols/config:** `mtdev_needed()` check (`ABS_MT_POSITION_X/Y` without `ABS_MT_SLOT`), frame conversion through `mtdev_put_event/get_event`, synthesized slot/tracking abs capabilities.
- **Dependencies/integration:** Hooks device/frame lifecycle, mutates libevdev capabilities, owns per-device `mtdev` context.
- **Risks/study notes:** Transitional compatibility layer; potential mismatch if mtdev emits unexpected multi-frame output (noted as unlikely but guarded).

### `sources/input/libinput/src/libinput-plugin-mtdev.h`
- **Purpose:** Registration declaration for mtdev compatibility plugin.
- **Important symbols/config:** `libinput_mtdev_plugin()`.
- **Dependencies/integration:** Included by plugin bootstrap.
- **Risks/study notes:** None beyond implementation dependency on external `mtdev`.

### `sources/input/libinput/src/libinput-plugin-private.h`
- **Purpose:** Internal plugin callback notification API between core and plugin objects.
- **Important symbols/config:** `libinput_plugin_run`, `notify_device_new/added/ignored/removed`.
- **Dependencies/integration:** Used inside plugin subsystem, not public API.
- **Risks/study notes:** Ordering guarantees between these notifications are critical for plugin correctness.

### `sources/input/libinput/src/libinput-plugin-system.h`
- **Purpose:** Defines plugin-system manager state and notification fan-out API.
- **Important symbols/config:** `struct libinput_plugin_system` (`directories`, `autoload`, plugin lists, `next_plugin_index`), notify methods for device lifecycle, tool config, frame, feature disable.
- **Dependencies/integration:** Central orchestrator for all plugin modules.
- **Risks/study notes:** Lifecycle ordering and plugin removal handling (`removed_plugins`) are key to avoiding use-after-free paths.

### `sources/input/libinput/src/libinput-plugin-tablet-double-tool.c`
- **Purpose:** Works around broken tablets reporting pen and eraser tools simultaneously.
- **Important symbols/config:** Tool filter bitmask and synthetic frame generation (`double_tool_plugin_filter_frame()`), bias toward eraser behavior, auto-unregister when device appears sane.
- **Dependencies/integration:** Tablet-capability plugin with evdev frame rewriting and selective usage subscription.
- **Risks/study notes:** Event synthesis/discard logic is subtle; wrong ordering can cause incorrect proximity transitions.

### `sources/input/libinput/src/libinput-plugin-tablet-double-tool.h`
- **Purpose:** Registration declaration for tablet double-tool workaround plugin.
- **Important symbols/config:** `libinput_tablet_plugin_double_tool()`.
- **Dependencies/integration:** Plugin bootstrap inclusion.
- **Risks/study notes:** No logic in header.

### `sources/input/libinput/src/libinput-plugin-tablet-eraser-button.c`
- **Purpose:** Converts pen/eraser proximity transitions into configurable eraser-button semantics for problematic hardware/user modes.
- **Important symbols/config:** Timer-based FSM (`ERASER_BUTTON_*` states/events), `ERASER_BUTTON_DELAY` (30ms, 150ms in tests), injected prox/button frames via `eraser_button_insert_frame()`.
- **Dependencies/integration:** Tablet tool config callback (`tool_configured`) pulls mode/button from `libinput_tablet_tool_config_*`; evdev frame rewrite + timer.
- **Risks/study notes:** Complex dual-tool sequencing with delayed decisions; incorrect state paths may generate duplicate/missing prox/button events.

### `sources/input/libinput/src/libinput-plugin-tablet-eraser-button.h`
- **Purpose:** Registration declaration for eraser-button plugin.
- **Important symbols/config:** `libinput_tablet_plugin_eraser_button()`.
- **Dependencies/integration:** Bootstrap usage.
- **Risks/study notes:** Header only.

### `sources/input/libinput/src/libinput-plugin-tablet-forced-tool.c`
- **Purpose:** Forces `BTN_TOOL_PEN` proximity for tablets that emit axis movement without reporting pen tool state.
- **Important symbols/config:** Tracks `tool_state`, injects pen prox-in on axis-only activity, prepends pen prox-out when other tool enters; unloads after repeated valid native pen prox-out events.
- **Dependencies/integration:** Tablet frame plugin; relies on evdev usage parsing and frame augmentation.
- **Risks/study notes:** Heuristic “axis implies in-proximity” may misclassify uncommon streams; self-disable logic mitigates long-term interference.

### `sources/input/libinput/src/libinput-plugin-tablet-forced-tool.h`
- **Purpose:** Registration declaration for forced-tool plugin.
- **Important symbols/config:** `libinput_tablet_plugin_forced_tool()`.
- **Dependencies/integration:** Used by plugin initialization path.
- **Risks/study notes:** None in header.

### `sources/input/libinput/src/libinput-plugin-tablet-proximity-timer.c`
- **Purpose:** Timer-based forced proximity-out workaround for tablets that never send pen prox-out.
- **Important symbols/config:** `FORCED_PROXOUT_TIMEOUT` (50ms, 150ms in tests), per-device timer, tracks `last_event_time` and stylus button state to defer forced prox-out while buttons held.
- **Dependencies/integration:** Tablet frame plugin; injects synthetic `BTN_TOOL_PEN 0`/`1` transitions and self-unloads if real prox-out observed.
- **Risks/study notes:** Timeout tuning is hardware-sensitive; too short causes false prox-outs, too long leaves stuck in-prox behavior.

### `sources/input/libinput/src/libinput-plugin-tablet-proximity-timer.h`
- **Purpose:** Registration declaration for tablet proximity-timer workaround plugin.
- **Important symbols/config:** `libinput_tablet_plugin_proximity_timer()`.
- **Dependencies/integration:** Plugin bootstrap integration point.
- **Risks/study notes:** No implementation in header.

