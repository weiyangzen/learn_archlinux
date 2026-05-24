# Research: sources/input/libinput/src/libinput.sym

Source group: `group-022671-4baa3e3f5556`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/src/libinput.h`

- **Purpose**: Public C API surface for libinput. It defines opaque handle types, event/config enums, and the full callable interface for context lifecycle, event dispatch, device/seat/group access, tablet/pad/switch handling, and runtime configuration.
- **Important symbols/configuration**:
  - Core opaque structs: `libinput`, `libinput_device`, `libinput_event`, `libinput_seat`, `libinput_device_group`, `libinput_tablet_tool`, `libinput_tablet_pad_mode_group`.
  - Event model: `enum libinput_event_type` plus typed accessors (`libinput_event_get_pointer_event`, `..._keyboard_...`, `..._touch_...`, `..._gesture_...`, `..._tablet_...`, `..._switch_...`).
  - Lifecycle model: many objects are refcounted, but **events are explicitly transient/non-refcounted** and must be destroyed with `libinput_event_destroy()`.
  - Config APIs grouped by feature families: tap/click/scroll/accel/rotation/left-handed/send-events/DWT/DWTP/calibration/area, plus advanced tablet tool options (pressure range, eraser-button behavior).
  - Version evolution markers are embedded via many `@since` tags and deprecation notes (`LIBINPUT_ATTRIBUTE_DEPRECATED`, deprecated axis-source flow, legacy scroll APIs).
  - Plugin system entry points (`libinput_plugin_system_*`) indicate runtime extension loading flow and ordering semantics for plugin paths.
- **Dependencies**:
  - System/lib headers: `<libudev.h>`, `<stdarg.h>`, `<stdint.h>`, `<stdlib.h>`.
  - Linux input ecosystem assumptions in docs (button/key codes from `linux/input-event-codes.h`, bus/vendor/product IDs, udev properties).
- **Integration role**:
  - This is the contract consumers compile against; implementation files and downstream compositors/toolkits must conform to these signatures and semantic notes.
  - Provides both udev-managed and path-managed context creation flows (`libinput_udev_create_context` vs `libinput_path_create_context`), making it the integration seam between OS device discovery and user-space input policy.
- **Risks**:
  - Mismanaging object lifetime (especially transient events and non-refcounted returned pointers) can cause use-after-free bugs.
  - Mixed old/new scroll API usage is explicitly unsafe (`POINTER_AXIS` vs `POINTER_SCROLL_*`).
  - Documented refcount caveat in `libinput_unref()` warns related objects may become invalid when context reaches zero.
  - Many calls are “application bug” outside expected event types; callers need strict event-type gating before accessor calls.
- **Study notes**:
  - Best read by domain: base/context → event typing → device/seat/group → config clusters.
  - Track migration paths using `@since` + deprecation text to understand preferred modern API usage.
  - Pay special attention to “neutral state may delay applying config” notes when reasoning about runtime behavior.

## `sources/input/libinput/src/libinput.sym`

- **Purpose**: ELF symbol version script defining exported libinput ABI and symbol-version history.
- **Important symbols/configuration**:
  - Baseline block `LIBINPUT_0.12.0` exports initial public API set and sets `local: *;` to hide everything else.
  - Incremental version nodes (`LIBINPUT_0.14.0` … `LIBINPUT_1.31`) add new exported functions and inherit prior versions (e.g., `} LIBINPUT_1.30;`).
  - Explicitly ties feature rollout to ABI versions (gestures, tablet APIs, DWT/DWTP timeouts, plugin system, custom accel, eraser-button config, etc.).
- **Dependencies**:
  - Depends on function declarations/implementations matching names in `libinput.h`/source objects.
  - Consumed by linker/build system to produce versioned shared library exports.
- **Integration role**:
  - Enforces ABI stability for downstream binaries: old apps keep linking against older symbol versions while new APIs are appended in new version nodes.
  - Acts as authoritative export allowlist; missing entry means API may exist in headers but not be linkable from shared lib.
- **Risks**:
  - Header/symbol script drift can break consumers (declared API not exported, or exported without declaration/docs).
  - Wrong version-node placement can create compatibility regressions for distro upgrades.
  - Alphabetical-order comment indicates maintainability convention; violating it increases review error risk.
- **Study notes**:
  - Cross-check each `@since` addition in `libinput.h` against the corresponding `LIBINPUT_*` block here.
  - Use this file as ABI changelog when auditing binary compatibility across libinput releases.

