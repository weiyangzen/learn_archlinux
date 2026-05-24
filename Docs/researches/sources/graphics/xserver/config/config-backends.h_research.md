# Research: sources/graphics/xserver/config/config-backends.h

Source group: `group-022337-fa5863c9179f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/config/10-quirks.conf`
- **Purpose:** Runtime `InputClass`/`OutputClass` quirks for known-broken hardware detection cases.
- **Important configuration:**  
  `Option "Ignore" "on"` for ThinkPad HDAPS accelerometer;  
  `IgnoreAbsoluteAxes/IgnoreRelativeAxes "off"` for Xen virtual pointer;  
  `TypeName` overrides for trackball and Mionix Naos 5000;  
  Apple DRM `OutputClass` forcing `Driver "modesetting"` and `PrimaryGPU "true"`.
- **Dependencies:** Xorg config parser; matching depends on device `MatchProduct`/`MatchDriver`.
- **Integration role:** Installed into `xorg.conf.d` (see `meson.build`) so these policies apply without custom user config.
- **Risks:** Match strings are brittle; wrong/over-broad matches can misclassify devices or change GPU priority unexpectedly.
- **Study notes:** This file captures historical bug workarounds; good entry point for understanding practical hardware-policy layer.

## `sources/graphics/xserver/config/config-backends.h`
- **Purpose:** Shared backend interface for config subsystems (udev/HAL/wscons + optional udev KMS probing).
- **Important symbols/config:** `remove_devices`, `device_is_duplicate`; conditional init/fini declarations under `CONFIG_UDEV`, `CONFIG_HAL`, `CONFIG_WSCONS`; `config_udev_odev_probe` behind `CONFIG_UDEV_KMS`.
- **Dependencies:** `input.h`, `list.h`, build-time feature macros from `dix-config.h`.
- **Integration role:** Central contract used by `config.c` and backend implementations.
- **Risks:** Macro-gated API means build variants can silently exclude expected functions.
- **Study notes:** Read with `meson.build` to map compile flags to active backend code paths.

## `sources/graphics/xserver/config/config.c`
- **Purpose:** Backend-agnostic orchestration and shared helpers for device lifecycle and output-device attribute handling.
- **Important symbols/config:** `config_pre_init/init/fini`, `config_odev_probe`, `remove_devices`, `device_is_duplicate`, `config_odev_allocate_attributes`, `config_odev_free_attributes`.
- **Dependencies:** Backend hooks from `config-backends.h`, input core (`inputInfo`, `DeleteInputDeviceRequest`), logind FD release (`systemd_logind_release_fd`).
- **Integration role:** Called by server startup/shutdown and hotplug flows; enforces duplicate suppression and clean device removal.
- **Risks:** Removal iterates live/off device lists; correctness depends on lock/event sequencing (`input_lock` + `ProcessInputEvents`).
- **Study notes:** `config_info` string is the key identity token linking add/remove/dedup across all backends.

## `sources/graphics/xserver/config/dbus-api`
- **Purpose:** Text spec for D-Bus configuration API v2 focused on input hotplug operations.
- **Important configuration:** Bus name/object path format `org.x.config.displayN` and `/org/x/config/N`; methods `version`, `add`, `remove`, `listDevices`; return semantics using signed status/device IDs.
- **Dependencies:** D-Bus transport and X error code conventions (`X.h` values encoded as negatives).
- **Integration role:** Defines external control surface expected by D-Bus config components.
- **Risks:** Legacy/underspecified edge behavior (e.g., malformed options, authorization expectations) is only partially documented.
- **Study notes:** Useful as protocol contract; verify implementation parity elsewhere before relying on all behaviors.

## `sources/graphics/xserver/config/dbus-core.c`
- **Purpose:** Generic D-Bus system-bus connection manager with reconnect logic and hook callbacks.
- **Important symbols/config:** `RECONNECT_DELAY`, `bus_info`, `connect_to_bus`, `message_filter` (handles `Disconnected`), `reconnect_timer`, `dbus_core_add_hook/remove_hook`.
- **Dependencies:** `libdbus`, X server FD notification (`SetNotifyFd`/`RemoveNotifyFd`), timers (`TimerSet`/`TimerFree`).
- **Integration role:** Shared substrate used by higher-level modules (e.g., HAL backend) to receive connect/disconnect events.
- **Risks:** Hook behavior assumes callbacks are safe during reconnect churn; potential ordering sensitivity during teardown/reinit.
- **Study notes:** Core pattern is “single connection + hook list + retry timer”; understand this before analyzing HAL D-Bus handling.

## `sources/graphics/xserver/config/dbus-core.h`
- **Purpose:** Public header for D-Bus core hook API, conditionally enabled by `NEED_DBUS`.
- **Important symbols/config:** `dbus_core_hook` struct, connect/disconnect hook typedefs, init/fini/add/remove declarations; no-op macros when D-Bus disabled.
- **Dependencies:** `libdbus` types only when `NEED_DBUS` is set.
- **Integration role:** Compile-time abstraction allowing callers to compile even without D-Bus support.
- **Risks:** No-op macro form (`#define dbus_core_init()`) can hide missing runtime behavior if callers assume real initialization happened.
- **Study notes:** Check build definitions (`build_dbus`) to know whether this API is active or stubbed.

## `sources/graphics/xserver/config/fdi2iclass.py`
- **Purpose:** Conversion tool from HAL FDI matching/options to Xorg `InputClass` snippets.
- **Important symbols/config:** `match_table`, `cap_match_table`, `parse_match`, `parse_options`, `parse_all_matches`, `print_section`.
- **Dependencies:** Python `xml.dom.minidom`; script uses Python 2 style (`print` statements, `has_key`).
- **Integration role:** Migration/maintenance utility for translating legacy HAL policy into modern xorg.conf.d style rules.
- **Risks:** Python 2 compatibility issue in modern environments; conversion logic is heuristic and may drop unsupported keys.
- **Study notes:** Good reference for semantic mapping between HAL property schema and `InputClass` fields.

## `sources/graphics/xserver/config/hal.c`
- **Purpose:** HAL-based dynamic input backend over D-Bus, including startup detection and property-to-option translation.
- **Important symbols/config:** `device_added/removed`, `connect_and_register`, `ownerchanged_handler`, `listen_for_startup`, `hook`; `LIBHAL_PROP_KEY` and `LIBHAL_XKB_PROP_KEY`; special `xkb_options` merge precedence.
- **Dependencies:** `libhal`, `libdbus`, input hotplug APIs (`NewInputDeviceRequest`, `remove_devices`), dbus-core hook framework.
- **Integration role:** Optional backend selected when `CONFIG_HAL`; discovers existing HAL input devices and tracks add/remove events.
- **Risks:** Legacy stack with complex property parsing and many allocations; sensitive to HAL availability and D-Bus state transitions.
- **Study notes:** Key behavior is property normalization (especially XKB), dedup via `config_info = "hal:<udi>"`, and resilient reconnect/startup handling.

## `sources/graphics/xserver/config/meson.build`
- **Purpose:** Build composition for config subsystem sources and dependencies.
- **Important configuration:** Adds `dbus-core.c`, `hal.c`, `udev.c`, `wscons.c` conditionally via `build_*`/host checks; installs `10-quirks.conf` only when `build_xorg`; builds `libxserver_config` static lib.
- **Dependencies:** Meson options and dep objects (`dbus_dep`, `hal_dep`, `udev_dep`, `common_dep`).
- **Integration role:** Decides which backend code exists in a given binary and whether default quirks ship.
- **Risks:** Feature matrix complexity can produce behavior differences across platforms/build flags.
- **Study notes:** This file is the authoritative map from configuration options to compiled backend surface.

## `sources/graphics/xserver/config/udev.c`
- **Purpose:** Primary modern backend for udev-based input hotplug; optionally handles DRM/GPU output-device probing.
- **Important symbols/config:** `config_udev_pre_init/init/fini`, `device_added/removed`, `check_seat`, socket handler; `ID_INPUT*`/`xkb*` property mapping; `CONFIG_UDEV_KMS` path (`config_udev_odev_probe`, fallback bus-id logic).
- **Dependencies:** `libudev`, X input hotplug core, seat globals (`SeatId`, `ServerIsNotSeat0`), logind VT re-entry, optional DRM platform probing APIs.
- **Integration role:** Enumerates existing devices at startup, subscribes to udev monitor events, maintains input/GPU device lifecycle.
- **Risks:** Property parsing assumes udev conventions; seat filtering mistakes can hide devices; change events trigger remove+add churn.
- **Study notes:** `config_info = "udev:<syspath>"` is the dedup/remove key; GPU path is distinct and only active with `CONFIG_UDEV_KMS`.

## `sources/graphics/xserver/config/wscons.c`
- **Purpose:** BSD wscons backend for keyboard/pointer discovery without udev/HAL.
- **Important symbols/config:** `wscons_add_keyboard`, `wscons_add_pointers`, encoding/variant/option/model lookup tables (`kbdenc`, `kbdvar`, `kbdopt`, `kbdmodel`), fixed device paths.
- **Dependencies:** wscons ioctls (`WSKBDIO_*`, `WSMOUSEIO_GTYPE`), input hotplug APIs.
- **Integration role:** Fallback platform backend (NetBSD/OpenBSD build path) that creates devices and injects inferred XKB settings.
- **Risks:** Hardcoded device scan scope (e.g., `wsmouse0..3`), limited device typing, and minimal teardown behavior.
- **Study notes:** Simpler than udev/HAL; useful for understanding baseline backend contract (`NewInputDeviceRequest` + `config_info` tagging).

## `sources/graphics/xserver/config/x11-input.fdi`
- **Purpose:** Legacy HAL policy file setting default input drivers/options through HAL properties.
- **Important configuration:** Mouse and keyboard capability matches; Linux overrides to `evdev`; SunOS stream module/protocol settings; default XKB rules/model/layout/variant keys.
- **Dependencies:** HAL matching/property engine and `hal.c` parser logic for `input.x11_*` / `input.xkb.*`.
- **Integration role:** Data policy consumed by HAL backend to determine driver selection and option defaults.
- **Risks:** HAL-era config is deprecated in modern stacks; stale defaults can conflict with newer driver expectations.
- **Study notes:** Pairs directly with `fdi2iclass.py` (migration path) and `hal.c` (runtime consumption behavior).

