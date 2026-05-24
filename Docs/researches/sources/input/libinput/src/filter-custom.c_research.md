# Research: sources/input/libinput/src/filter-custom.c

Source group: `group-022668-700439747aad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/src/evdev-tablet.c`
- **Purpose**: Full tablet-tool event pipeline for evdev tablets: decode raw `EV_ABS/EV_KEY/EV_REL/EV_MSC`, maintain tool/button/proximity/contact state, normalize axes, and emit libinput tablet events (`proximity`, `tip`, `axis`, `button`).
- **Important symbols/configuration**:
  - Status bitfield (`TABLET_*`) drives a strict state machine.
  - `tablet_dispatch` runtime fields: `changed_axes`, `axes`, history smoothing buffer, `tool_state`, `current_tool`, area mapping, rotation, touch arbitration.
  - Pressure handling: per-tool thresholds/range config, quirked thresholds, dynamic pressure-offset heuristics.
  - Optional libwacom path (`HAVE_LIBWACOM`) for tool capability/button mapping and reversibility traits.
- **Dependencies**:
  - `evdev-tablet.h` mappings/types.
  - Core evdev/libinput helpers (`evdev_transform_absolute`, `filter_dispatch`, notify functions, quirks, plugin system callbacks).
  - `libevdev` axis/button capability and current-value APIs.
- **Integration role**:
  - Instantiated by `evdev_tablet_create()`, selected from `evdev_configure_device()` in `evdev.c`.
  - Cooperates with paired touch/touchpad devices via arbitration callbacks and left-handed propagation.
  - Publishes tool config updates through plugin notifications.
- **Risks/complexity hotspots**:
  - High statefulness: many interdependent flags (`ENTERING/LEAVING_*`, `OUTSIDE_AREA`, `OUT_OF_RANGE`), easy to regress ordering.
  - Contact/proximity edge handling is subtle (e.g., suppressing axis on prox-out, forced button releases).
  - Pressure offset heuristic has multiple phases and device-dependent behavior; hard to reason about without traces.
  - Smoothing/history and delta logic depend on correct reset timing across tip transitions.
- **Study notes**:
  - Read `tablet_flush()` first (main frame commit path), then `tablet_send_events()`.
  - Trace lifecycle: tool detection -> proximity in -> tip/axis/button -> proximity out.
  - Compare with `evdev-totem.c` for a simpler tablet-like dispatcher.

## `sources/input/libinput/src/evdev-tablet.h`
- **Purpose**: Tablet dispatch data model and helper conversions between evdev usages and libinput tablet concepts.
- **Important symbols/configuration**:
  - `TABLET_HISTORY_LENGTH`, `enum tablet_status`.
  - `struct tablet_dispatch` layout (state, axes, history, area, arbitration, rotation).
  - Conversion helpers: `evdev_usage_to_axis()`, `axis_to_evcode()`, `tablet_tool_to_evcode()`, `tablet_tool_type_to_string()`.
- **Dependencies**:
  - Includes `evdev.h`; shares common evdev device/dispatch infrastructure.
- **Integration role**:
  - Private contract used heavily by `evdev-tablet.c`.
  - Encodes assumptions about bit-array sizing for axis capability/change tracking.
- **Risks**:
  - `axis_to_evcode()`/tool mapping `abort()` on unexpected enums; callers must sanitize inputs.
  - Struct shape tightly coupled to implementation; changes can silently break state invariants.
- **Study notes**:
  - Keep this header open while reading `evdev-tablet.c`; most behavior is direct manipulation of this struct.

## `sources/input/libinput/src/evdev-totem.c`
- **Purpose**: Dispatcher for dial/totem devices (Dell Canvas-style), modeled as tablet tool type `TOTEM` with MT slot tracking.
- **Important symbols/configuration**:
  - Slot state machine: `SLOT_STATE_BEGIN/UPDATE/END/NONE`.
  - `totem_slot` stores per-contact axes + changed bits + last point.
  - One-button model (`BTN_0`) and axis caps: `X/Y/ROTATION_Z/SIZE_MAJOR/SIZE_MINOR`.
  - Touch arbitration with paired touch device (`ARBITRATION_IGNORE_RECT` around totem area).
- **Dependencies**:
  - evdev dispatch framework, libevdev MT slot APIs, pointer filter pipeline (`filter_dispatch`).
- **Integration role**:
  - Created by `evdev_configure_device()` when model quirk `QUIRK_MODEL_DELL_CANVAS_TOTEM` is set.
  - Shares libinput tool list and tablet notify APIs with tablet subsystem.
- **Risks**:
  - MT semantics are simplified (“one real totem” assumption); multi-slot/button behavior may be underspecified.
  - Touch arbitration rectangle is hardcoded heuristic size.
  - Suspend path emits synthetic tip/proximity/button cleanup; ordering-sensitive.
- **Study notes**:
  - Start with `totem_process_event()` and `totem_handle_slot_state()`.
  - Compare begin/update/end emissions to tablet event ordering for consistency checks.

## `sources/input/libinput/src/evdev.c`
- **Purpose**: Core evdev device lifecycle and dispatch router: open/probe/tag device, apply quirks, select specialized dispatcher, process frames, and manage suspend/resume/remove.
- **Important symbols/configuration**:
  - Udev tag parsing (`EVDEV_UDEV_TAG_*`) and model flags.
  - `evdev_configure_device()` dispatch selection flow (tablet, tablet-pad, totem, touchpad, pointer, keyboard, switch, fallback).
  - Shared config hooks: send-events, calibration, left-handed, natural scroll, button scroll, accel profiles/speed/custom.
  - Event ingestion loop with SYN_DROPPED recovery and frame batching.
- **Dependencies**:
  - `libevdev`, `udev`, quirks DB, motion filters, plugin hooks, all per-device dispatchers.
- **Integration role**:
  - Central orchestrator for all input classes; everything else plugs into this file’s routing and lifecycle hooks.
  - Supplies common helpers reused by tablet/totem (`transform`, accel init, arbitration notifications, logging).
- **Risks**:
  - Tag/quirk misclassification can route device to wrong dispatcher or reject valid hardware.
  - Error paths are dense; resource/lifecycle correctness depends on careful sequencing.
  - Runtime behavior depends heavily on external udev/quirk metadata quality.
- **Study notes**:
  - Follow flow: `evdev_device_create()` -> `evdev_pre_configure_model_quirks()` -> `evdev_configure_device()` -> dispatch `.process`.
  - For bug triage, confirm udev tags and quirks first.

## `sources/input/libinput/src/evdev.h`
- **Purpose**: Core evdev private API: device struct, dispatch interface contract, tags/capability enums, common helpers, and logging macros.
- **Important symbols/configuration**:
  - `struct evdev_device` (shared runtime state for scroll, accel, left-handed, calibration, timers).
  - `struct evdev_dispatch_interface` (pluggable behavior surface used by tablet/totem/touchpad/etc.).
  - Arbitration enum (`ARBITRATION_*`), model/tag enums, scroll/button/middlebutton states.
  - Inline utilities for coord conversions, hysteresis, range warnings, and logging.
- **Dependencies**:
  - Pulls in filter, frame, quirks, timer, libinput-private types.
- **Integration role**:
  - ABI-like internal contract between `evdev.c` core and all dispatch backends.
- **Risks**:
  - Large shared mutable struct increases coupling across subsystems.
  - Many inline helpers assume absinfo availability; misuse can trigger abort/bug logs.
- **Study notes**:
  - Treat as schema: read this before any dispatcher file to understand field ownership.

## `sources/input/libinput/src/filter-custom.c`
- **Purpose**: User-defined acceleration profile engine supporting fallback/motion/scroll curves via point arrays and linear interpolation/extrapolation.
- **Important symbols/configuration**:
  - `custom_accel_function`: `step`, `points[]`, timing state for speed estimation.
  - Validation against `LIBINPUT_ACCEL_*` limits.
  - `custom_accelerator` holds three optional curves; motion/scroll fall back to fallback curve if unset.
  - `set_accel_config` atomically swaps curve sets after validation.
- **Dependencies**:
  - `filter-private.h`/`filter.h`, libinput accel config structures, math/time helpers.
- **Integration role**:
  - Used when profile type is `LIBINPUT_CONFIG_ACCEL_PROFILE_CUSTOM` (selected through common accel config path in `evdev.c`).
- **Risks**:
  - Profile computes `accel_factor = speed_out / speed_in`; zero-speed handling relies on upstream caller behavior.
  - Curve quality is caller-controlled; extreme but valid curves can create unstable pointer feel.
- **Study notes**:
  - Understand speed estimation comments; this file’s key value is robust low-speed timing normalization.

## `sources/input/libinput/src/filter-flat.c`
- **Purpose**: Flat acceleration filter: constant scaling factor independent of speed.
- **Important symbols/configuration**:
  - `pointer_accelerator_flat.factor` from speed adjustment (`1 + adjustment`, clamped to `>=0.005`).
  - Wheel scroll path intentionally unaccelerated; non-wheel constant/flat paths use same factor.
  - Interface type `LIBINPUT_CONFIG_ACCEL_PROFILE_FLAT`.
- **Dependencies**:
  - Shared motion filter interface and normalized coordinate types.
- **Integration role**:
  - One of the selectable accel profiles managed by evdev pointer accel config.
- **Risks**:
  - Very high factors can skip pixels and degrade precision; behavior is intentional but user-visible.
- **Study notes**:
  - Useful baseline when comparing adaptive/custom behavior; minimal logic, clear semantics.

