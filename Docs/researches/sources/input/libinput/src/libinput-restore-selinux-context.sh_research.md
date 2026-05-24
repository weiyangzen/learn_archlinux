# Research: sources/input/libinput/src/libinput-restore-selinux-context.sh

Source group: `group-022670-1a32f065fbe3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libinput/src/libinput-plugin.c`
- **Purpose**: Implements libinput’s plugin runtime: plugin lifecycle, registration/unregistration, internal+Lua loading, evdev frame routing, and plugin timers.
- **Important symbols/config**:
  - `struct libinput_plugin`, `struct libinput_plugin_timer`, `struct plugin_queued_event`.
  - `libinput_plugin_system_load_plugins()`, `libinput_plugin_system_autoload()`.
  - Frame APIs: `append/prepend/inject`, `plugin_system_notify_evdev_frame()`.
  - Build flags: `HAVE_LUA`, `HAVE_MTDEV`, `HAVE_PLUGINS`, `AUTOLOAD_PLUGINS`, `EVENT_DEBUGGING`.
  - Hard limit check: `plugin->index >= 32` logs bug.
- **Dependencies**: `evdev_frame`, `evdev_mask`, bitmask helpers, timer subsystem, plugin-specific internal modules (tablet/mouse/debounce/dispatch), optional Lua loader and file listing.
- **Integration role**: Central event-transform pipeline. Every evdev frame is replayed breadth-first through plugin chain; plugins can mutate, drop, prepend/append frames, or inject immediate frames.
- **Risks**:
  - Calling queue APIs outside frame/timer context is treated as plugin bug and force-unregisters plugin.
  - Injection can recurse and reorder events across plugins.
  - Plugin index limit is only logged, not enforced hard-stop.
  - Complex queue semantics + unregister-during-iteration require careful invariants.
- **Study notes**: Understand `plugin_system_notify_evdev_frame()` first (queue evolution per plugin), then timer path (`plugin_timer_func`) because it re-enters frame pipeline starting *after* sender plugin.

## FILE: `sources/input/libinput/src/libinput-plugin.h`
- **Purpose**: Public plugin API contract and callback interface docs.
- **Important symbols/config**:
  - `struct libinput_plugin_interface` lifecycle/device/frame/tool/feature callbacks.
  - Logging macros `plugin_log_*`.
  - Event APIs: `append`, `prepend`, `inject` with detailed ordering semantics.
  - Timer API: `libinput_plugin_timer_*`.
- **Dependencies**: forward-declared libinput/evdev types; `libevdev`, `libudev`, time utilities.
- **Integration role**: Defines how external/internal plugins integrate with libinput core safely.
- **Risks**:
  - `inject` is powerful but easy to misuse (recursion and cross-plugin behavioral interference).
  - API assumes caller respects callback-context restrictions.
- **Study notes**: The comment blocks are effectively behavioral spec; use them as authoritative ordering semantics when debugging plugin interactions.

## FILE: `sources/input/libinput/src/libinput-private-config.c`
- **Purpose**: Implements hold-gesture configuration wrappers.
- **Important symbols/config**:
  - `libinput_device_config_gesture_hold_is_available()`
  - `libinput_device_config_gesture_set/get/get_default_hold_enabled()`
- **Dependencies**: `libinput-private.h` device capability checks + per-device gesture config vtable.
- **Integration role**: Bridges public config calls to backend/device-specific handlers with validation/fallback.
- **Risks**: Availability depends on both gesture capability and `get_hold_default()`; unsupported devices return success when disabling, which callers must understand.
- **Study notes**: Pattern matches other config wrappers in `libinput.c` (validate, availability gate, delegate).

## FILE: `sources/input/libinput/src/libinput-private-config.h`
- **Purpose**: Declares internal/public-facing hold-gesture config enum and APIs.
- **Important symbols/config**:
  - `enum libinput_config_hold_state` (`DISABLED`, `ENABLED`)
  - Hold gesture config function declarations + docs.
- **Dependencies**: `libinput.h`, config status enums.
- **Integration role**: Header-level contract consumed by config implementation and broader internal headers.
- **Risks**: Comment typo in enum docs (“enabled … currently disabled”) may confuse readers.
- **Study notes**: Serves as focused extension to broader config API without adding unrelated knobs.

## FILE: `sources/input/libinput/src/libinput-private.h`
- **Purpose**: Core internal header defining libinput’s private data model, config vtables, event-notify prototypes, and geometry helpers.
- **Important symbols/config**:
  - Core structs: `libinput`, `libinput_device`, `libinput_seat`, `libinput_tablet_tool`, `libinput_device_group`.
  - Config vtable structs (`tap`, `scroll`, `accel`, `gesture`, tablet tool configs, etc.).
  - Plugin integration fields on device: `plugin_frame_callbacks`, `disabled_features`, `inject_evdev_frame`.
  - Inline math/direction helpers and newtype wrappers.
- **Dependencies**: util headers, `linux/input.h`, quirks, plugin system, optional `libwacom`.
- **Integration role**: Internal ABI glue between backends, event dispatch, config layer, plugins, and feature modules.
- **Risks**:
  - High coupling; changing struct fields/signatures can ripple widely.
  - Many function pointers require strict initialization discipline.
- **Study notes**: Treat as map of subsystem boundaries; follow `struct libinput_device_config` and `struct libinput` first for architecture orientation.

## FILE: `sources/input/libinput/src/libinput-restore-selinux-context.sh`
- **Purpose**: Post-install helper to restore SELinux context on installed `.so`.
- **Important symbols/config**:
  - Inputs: `$1` libdir, `$2` full `.so` path; uses `DESTDIR`.
  - Runs only if `restorecon` exists.
- **Dependencies**: shell, `basename`, SELinux `restorecon`.
- **Integration role**: Packaging/install-time correctness hook.
- **Risks**: Silent no-op on systems without `restorecon`; assumes valid absolute arguments.
- **Study notes**: Minimal, side-effect-only script; relevant mainly for distro packaging workflows.

## FILE: `sources/input/libinput/src/libinput-util.h`
- **Purpose**: Umbrella internal utility header + common constants/macros.
- **Important symbols/config**:
  - Vendor/product IDs and default tuning constants (`DEFAULT_MOUSE_DPI`, etc.).
  - Debug trace macros (`trace`, `etrace`).
  - `LIBINPUT_EXPORT`.
  - Cleanup helper macro instantiations (`DEFINE_UNREF_CLEANUP_FUNC`, etc.).
- **Dependencies**: broad `util-*` include set; `libinput.h`.
- **Integration role**: Shared low-level toolkit used across most source files.
- **Risks**: Trace macros depend on ANSI/style macros and are compile-visible globally; `NDEBUG` warning indicates assert reliance.
- **Study notes**: Good entrypoint for understanding project-wide helper conventions (`_unref_`, cleanup attrs, bit utilities).

## FILE: `sources/input/libinput/src/libinput-version.h.in`
- **Purpose**: Template for generated version header.
- **Important symbols/config**:
  - `LIBINPUT_VERSION_MAJOR/MINOR/MICRO`
  - `LIBINPUT_VERSION` string
  - Meson/autotools substitution tokens `@...@`.
- **Dependencies**: build system configure step.
- **Integration role**: Exposes compile-time version metadata to library/users.
- **Risks**: Incorrect substitution or stale generated header causes version mismatch.
- **Study notes**: Pure build artifact template; no runtime logic.

## FILE: `sources/input/libinput/src/libinput-versionsort.h`
- **Purpose**: Provides fallback `strverscmp`/`versionsort` when platform lacks them.
- **Important symbols/config**:
  - `libinput_strverscmp()`
  - Conditional wrappers under `!HAVE_VERSIONSORT` and `TEST_VERSIONSORT`.
- **Dependencies**: `<ctype.h>`, `<dirent.h>`, `config.h`.
- **Integration role**: Normalizes version-like filename sorting behavior across platforms.
- **Risks**: Behavioral differences vs libc-native implementations may affect ordering edge cases.
- **Study notes**: Digit-run comparison logic (leading-zero handling) is the key correctness point.

## FILE: `sources/input/libinput/src/libinput.c`
- **Purpose**: Main libinput core implementation: context lifecycle, fd/epoll dispatch, event object model, logging, notify pathways, and a large share of config API.
- **Important symbols/config**:
  - Event type guard path: `require_event_type` + `check_event_type`.
  - Core structs: `libinput_source`, concrete event payload structs.
  - Lifecycle: `libinput_init`, `libinput_unref`, `libinput_dispatch`.
  - Event queue: dynamic ring buffer in `libinput_post_event` / `libinput_get_event`.
  - Notify producers: `keyboard_notify_*`, `pointer_notify_*`, `touch_*`, `gesture_*`, `tablet_*`, `switch_*`.
  - Config wrappers: tap/drag/scroll/accel/dwt/dwtp/rotation/tablet-tool, etc.
  - Optional paths: quirks loading, `HAVE_LIBWACOM`.
- **Dependencies**: evdev backend, plugin system, timer subsystem, quirks, util libs, udev/libevdev.
- **Integration role**: Central API boundary between backends/plugins/internal dispatch and external libinput consumers.
- **Risks**:
  - Very large monolithic file increases maintenance/regression risk.
  - Event-ring realloc failure logs and may drop events.
  - API misuse often logs bug and returns default values rather than hard fail.
  - Capability/config gating behavior must match callers’ expectations (unsupported vs success-on-disable patterns).
- **Study notes**: For onboarding, read in this order: `libinput_init/unref` -> `libinput_dispatch` -> `post_device_event/libinput_post_event` -> one full notify family (e.g., pointer) -> config wrapper patterns.

