# Research: sources/base-system/power-profiles-daemon/src/org.freedesktop.UPower.PowerProfiles.xml.in

Source group: `group-004362-76d25bc74442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/power-profiles-daemon/src/meson.build`
- **Purpose:** Defines how the daemon, helper library, resources, CLI script, tests, and manpage are built/installed.
- **Important symbols/config:** `deps`, generated `config.h` (`VERSION`, `POLKIT_HAS_AUTOPOINTERS`), generated D-Bus XML/resources, `libppd`, `power-profiles-daemon` executable, `powerprofilesctl`.
- **Dependencies:** GLib/GIO, GIO Unix, GUdev, Polkit GObject, UPower, Meson GNOME helpers, optional `pylint` and `argparse-manpage`.
- **Integration role:** Wires XML introspection files into GResource so runtime D-Bus registration can parse embedded XML.
- **Risks:** Build/runtime coupling to `bus_names` and resource naming is tight; mismatch breaks D-Bus setup at runtime.
- **Study notes:** Track generated artifacts (`config.h`, `*.xml`, enums, gresources) because runtime code depends on exact generated names.

## `sources/base-system/power-profiles-daemon/src/net.hadess.PowerProfiles.xml.in`
- **Purpose:** Legacy D-Bus interface contract for compatibility clients.
- **Important symbols/config:** Methods `HoldProfile`, `ReleaseProfile`; signal `ProfileReleased`; properties like `ActiveProfile`, `Profiles`, `Actions`, `ActiveProfileHolds`, `Version`.
- **Dependencies:** D-Bus introspection schema; placeholders `@dbus_iface@`/`@dbus_path@` filled at build.
- **Integration role:** Loaded from GResource and registered on legacy bus/path by daemon.
- **Risks:** Legacy/modern schema drift can cause client confusion.
- **Study notes:** Compare side-by-side with modern XML to understand compatibility surface.

## `sources/base-system/power-profiles-daemon/src/org.freedesktop.UPower.PowerProfiles.xml.in`
- **Purpose:** Primary modern D-Bus API contract.
- **Important symbols/config:** Adds `SetActionEnabled`, `ActionsInfo`, `BatteryAware` beyond legacy API.
- **Dependencies:** Same D-Bus introspection templating/resource pipeline.
- **Integration role:** Main interface for desktop/OS integration.
- **Risks:** Must stay synchronized with `handle_get_property`, `handle_set_property`, and method dispatch in C code.
- **Study notes:** Treat this as canonical API; legacy interface is compatibility layer.

## `sources/base-system/power-profiles-daemon/src/power-profiles-daemon.c`
- **Purpose:** Main daemon: D-Bus service, profile state machine, driver/action orchestration, policy checks, config persistence, UPower/logind integration.
- **Important symbols/config:** `PpdApp`, `ProfileHold`, `PropertiesMask`, D-Bus constants, driver/action type registry (`objects[]`), profile-hold cookie tracking via bus name watches.
- **Dependencies:** GLib/GObject/GIO D-Bus, Polkit, GUdev-backed drivers/actions, UPower/logind D-Bus, generated resources/XML.
- **Integration role:** Central coordinator that probes drivers/actions, applies profiles, emits property changes, enforces permissions, and exposes two D-Bus interfaces.
- **Risks:** Complex state transitions around holds/restarts; global `ppd_app` coupling; API-shape drift risk (notably modern vs legacy actions payload handling); restart-heavy operations can churn signal/watcher lifecycle.
- **Study notes:** Read in flow order: startup (`main`/`setup_dbus`) → probe/start (`start_profile_drivers`) → D-Bus handlers → power/suspend callbacks → restart/cleanup paths.

## `sources/base-system/power-profiles-daemon/src/power-profiles-daemon.gresource.xml.in`
- **Purpose:** Template for bundling generated D-Bus XML files into GLib resources.
- **Important symbols/config:** `@prefix@`, `@contents@`.
- **Dependencies:** Meson `configure_file` + `gnome.compile_resources`.
- **Integration role:** Enables runtime lookup via `g_resources_lookup_data`.
- **Risks:** Wrong prefix/content breaks introspection loading in `setup_dbus`.
- **Study notes:** Minimal template; correctness comes from Meson substitutions.

## `sources/base-system/power-profiles-daemon/src/power-profiles-daemon.h`
- **Purpose:** Small shared header for daemon globals/constants.
- **Important symbols/config:** `NUM_PROFILES` and `restart_profile_drivers_for_default_app()`.
- **Dependencies:** `ppd-profile.h`.
- **Integration role:** Lets helper components (e.g., fake driver, action config path) request daemon-wide driver restart.
- **Risks:** Global restart entrypoint increases cross-component coupling.
- **Study notes:** Keep callsites audited because restart is disruptive.

## `sources/base-system/power-profiles-daemon/src/powerprofilesctl`
- **Purpose:** Python CLI client for querying/changing daemon state over system D-Bus.
- **Important symbols/config:** D-Bus constants (`PP_NAME`, `PP_PATH`, `PP_IFACE`), subcommands (`list`, `set`, `launch`, `configure-action`, `configure-battery-aware`, etc.), `@VERSION@` substitution.
- **Dependencies:** PyGObject (`Gio`, `GLib`), system D-Bus, optional `shtab` for completions.
- **Integration role:** User/admin-facing control surface matching daemon API.
- **Risks:** Argument logic around `--enable/--disable` is strict and easy to misuse; `set` choices depend on live daemon availability; debug print in `configure-action` may be noisy.
- **Study notes:** `launch` is important: holds profile for child process lifetime and forwards signals.

## `sources/base-system/power-profiles-daemon/src/ppd-action-amdgpu-dpm.c`
- **Purpose:** Action to adjust AMDGPU DPM performance level (`low`/`auto`) based on active profile.
- **Important symbols/config:** `DPM_SYSFS_NAME`, action metadata (`amdgpu_dpm`, opt-in), `last_profile`, udev DRM scan + uevent handling.
- **Dependencies:** GUdev, sysfs writes via `ppd_utils_write_sysfs`, CPU vendor check helper.
- **Integration role:** Optional per-component optimization invoked on profile changes and hotplug.
- **Risks:** Probe gates on CPU vendor (`AuthenticAMD`), so AMD GPU on non-AMD CPU may be skipped.
- **Study notes:** Ignores devices in `"manual"` mode intentionally to avoid overriding explicit user settings.

## `sources/base-system/power-profiles-daemon/src/ppd-action-amdgpu-dpm.h`
- **Purpose:** Type declaration for AMDGPU DPM action.
- **Important symbols/config:** `PPD_TYPE_ACTION_AMDGPU_DPM`, final type macro.
- **Dependencies:** `ppd-action.h`.
- **Integration role:** Enables registration/construction in daemon object table.
- **Risks:** None beyond ABI consistency.
- **Study notes:** Standard GObject final-type header.

## `sources/base-system/power-profiles-daemon/src/ppd-action-amdgpu-panel-power.c`
- **Purpose:** Action controlling AMD panel power-saving level from profile + battery context.
- **Important symbols/config:** `PANEL_POWER_SYSFS_NAME`, `last_profile`, `on_battery`, `battery_level`, tiered target logic.
- **Dependencies:** GUdev DRM connector enumeration, sysfs writes, daemon-delivered power/battery callbacks.
- **Integration role:** Dynamic display power tuning action, sensitive to both profile and battery telemetry.
- **Risks:** Acts only when battery state is valid; selects first matching connector path behavior; threshold logic is policy-heavy and hardware-specific.
- **Study notes:** Cross-check with daemon `BatteryAware` and UPower monitoring behavior.

## `sources/base-system/power-profiles-daemon/src/ppd-action-amdgpu-panel-power.h`
- **Purpose:** Type declaration for panel-power action.
- **Important symbols/config:** `PPD_TYPE_ACTION_AMDGPU_PANEL_POWER`.
- **Dependencies:** `ppd-action.h`.
- **Integration role:** Action type exposure for compile-time/runtime registration.
- **Risks:** None significant.
- **Study notes:** Standard final-type declaration.

## `sources/base-system/power-profiles-daemon/src/ppd-action-trickle-charge.c`
- **Purpose:** Action mapping profile to charger mode (`Trickle`/`Standard`/`Fast`) on power-supply devices.
- **Important symbols/config:** `CHARGE_TYPE_SYSFS_NAME`, internal `PpdChargeType`, action metadata (`trickle_charge`, opt-out by default).
- **Dependencies:** GUdev power_supply subsystem, sysfs writes.
- **Integration role:** Per-device charging policy adjustment on profile changes and hotplug.
- **Risks:** Skips `Custom`/`Adaptive` current modes to avoid clobbering OEM behavior; failures are mostly silent in helper path.
- **Study notes:** Good example of conservative action behavior to avoid user-visible breakage.

## `sources/base-system/power-profiles-daemon/src/ppd-action-trickle-charge.h`
- **Purpose:** Type declaration for trickle-charge action.
- **Important symbols/config:** `PPD_TYPE_ACTION_TRICKLE_CHARGE`.
- **Dependencies:** `ppd-action.h`.
- **Integration role:** Enables action instantiation by daemon.
- **Risks:** None significant.
- **Study notes:** Pure type boilerplate.

## `sources/base-system/power-profiles-daemon/src/ppd-action.c`
- **Purpose:** Base class implementation for all actions.
- **Important symbols/config:** Private fields (`action_name`, `action_description`, `optin`, `active`), virtual dispatch wrappers (`probe`, `activate_profile`, `power_changed`, `battery_changed`).
- **Dependencies:** GObject, `ppd-enums`.
- **Integration role:** Normalizes action metadata and lifecycle hooks used by daemon.
- **Risks:** No notifications on `active` changes; state is daemon-managed and implicit.
- **Study notes:** Read with `ppd-action.h` and daemon’s action loop for full behavior.

## `sources/base-system/power-profiles-daemon/src/ppd-action.h`
- **Purpose:** Public contract for action subclasses.
- **Important symbols/config:** `PpdActionClass` virtual methods and public helper APIs.
- **Dependencies:** GObject, `ppd-profile.h`.
- **Integration role:** Defines extension points for new actions.
- **Risks:** Subclasses must handle error propagation carefully to avoid daemon-side noisy failures.
- **Study notes:** Minimum practical implementation is `activate_profile`; others are optional hooks.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-amd-pstate.c`
- **Purpose:** AMD CPU driver using `amd_pstate` + EPP/governor/boost/min-freq tuning.
- **Important symbols/config:** `PSTATE_STATUS_PATH`, policy directory scanning, profile→preference mapping (`epp`, governor, CPB, min freq source).
- **Dependencies:** Sysfs read/write helpers, `ppd-utils_get_sysfs_path`, daemon power-change callbacks.
- **Integration role:** Primary AMD CPU backend for profile application and AC/battery adaptation.
- **Risks:** Requires active mode; partial write failures can leave mixed state (attempts rollback but not transactional across all files/devices).
- **Study notes:** Follow `probe_epp` then `apply_pref_to_devices`; this is core for AMD platform behavior.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-amd-pstate.h`
- **Purpose:** Type declaration for AMD pstate driver.
- **Important symbols/config:** `PPD_TYPE_DRIVER_AMD_PSTATE`.
- **Dependencies:** `ppd-driver-cpu.h`.
- **Integration role:** Registers driver type for daemon probe list.
- **Risks:** None significant.
- **Study notes:** Standard final-type declaration.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-cpu.c`
- **Purpose:** Thin intermediate base class for CPU drivers.
- **Important symbols/config:** `PpdDriverCpu` type only.
- **Dependencies:** `ppd-driver-cpu.h`.
- **Integration role:** Type hierarchy separation (CPU vs platform).
- **Risks:** None directly; behavior lives in subclasses.
- **Study notes:** Mostly structural.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-cpu.h`
- **Purpose:** Declares derivable CPU-driver class.
- **Important symbols/config:** `PpdDriverCpuClass` inheriting `PpdDriverClass`.
- **Dependencies:** `ppd-driver.h`.
- **Integration role:** Extension API for CPU-specific drivers.
- **Risks:** None significant.
- **Study notes:** No extra vfuncs; relies on parent contract.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-fake.c`
- **Purpose:** Test/debug platform driver controlled interactively from keyboard.
- **Important symbols/config:** Env gate `POWER_PROFILE_DAEMON_FAKE_DRIVER`, key controls (`d`, `r`, `q/x`), degradation toggle.
- **Dependencies:** TTY/termios, GLib main loop IO watch, daemon restart/quit hooks.
- **Integration role:** Developer/testing aid for event flow and profile/degradation behavior.
- **Risks:** TTY state manipulation requires clean finalize; accidental enablement in interactive env can alter behavior.
- **Study notes:** Useful for manual testing of D-Bus property/signal propagation.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-fake.h`
- **Purpose:** Type declaration for fake driver.
- **Important symbols/config:** `PPD_TYPE_DRIVER_FAKE`.
- **Dependencies:** `ppd-driver-platform.h`.
- **Integration role:** Debug driver registration.
- **Risks:** None beyond intentional test semantics.
- **Study notes:** Standard final-type header.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-intel-pstate.c`
- **Purpose:** Intel CPU driver using Intel pstate EPP/EPB and turbo monitoring.
- **Important symbols/config:** `PSTATE_STATUS_PATH`, `NO_TURBO_PATH`, `TURBO_PCT_PATH`, profile→EPP/EPB mapping, resume reapply hook.
- **Dependencies:** Sysfs helpers, file monitors, daemon power/suspend callbacks.
- **Integration role:** Main Intel CPU backend with degradation reporting when turbo is disabled.
- **Risks:** Mixed EPP/EPB fallback complexity; per-file write failure can partially apply; debug output has minor metric-label typo (`epb` log uses `epp_ret`).
- **Study notes:** Key path is `probe_epp`/`probe_epb` + `apply_pref_to_devices`; monitor logic drives degradation status.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-intel-pstate.h`
- **Purpose:** Type declaration for Intel pstate driver.
- **Important symbols/config:** `PPD_TYPE_DRIVER_INTEL_PSTATE`.
- **Dependencies:** `ppd-driver-cpu.h`.
- **Integration role:** Driver type exposure for probing.
- **Risks:** None significant.
- **Study notes:** Boilerplate.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-placeholder.c`
- **Purpose:** Fallback platform driver exposing only `power-saver` and `balanced`.
- **Important symbols/config:** Driver name `placeholder`, profiles mask excludes `performance`.
- **Dependencies:** `ppd-driver-placeholder.h`.
- **Integration role:** Ensures minimum profile availability when no richer platform backend exists.
- **Risks:** Performance mode unavailable by design.
- **Study notes:** Simple safety net to keep daemon functional.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-placeholder.h`
- **Purpose:** Type declaration for placeholder driver.
- **Important symbols/config:** `PPD_TYPE_DRIVER_PLACEHOLDER`.
- **Dependencies:** `ppd-driver-platform.h`.
- **Integration role:** Fallback driver registration.
- **Risks:** None significant.
- **Study notes:** Boilerplate.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-platform-profile.c`
- **Purpose:** Platform driver binding profiles to kernel `platform_profile` and optional ThinkPad lapmode degradation.
- **Important symbols/config:** ACPI paths (`platform_profile`, `platform_profile_choices`), mapping helpers, probe defer mechanism, monitors for profile/lapmode changes.
- **Dependencies:** GUdev, GIO file monitors, sysfs helpers.
- **Integration role:** Preferred generic platform backend for firmware-level profile integration and external profile-change detection.
- **Risks:** Deferred-probe logic is subtle; profile-choice parsing is platform-dependent; struct parent member type is unconventional (`PpdDriver` field while deriving from platform driver), worth caution in maintenance.
- **Study notes:** Understand two event channels separately: ACPI profile changes and Lenovo lapmode degradation.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-platform-profile.h`
- **Purpose:** Type declaration for platform-profile driver.
- **Important symbols/config:** `PPD_TYPE_DRIVER_PLATFORM_PROFILE`.
- **Dependencies:** `ppd-driver-platform.h`.
- **Integration role:** Enables probing/instantiation.
- **Risks:** None significant.
- **Study notes:** Standard final-type declaration.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-platform.c`
- **Purpose:** Thin intermediate base class for platform drivers.
- **Important symbols/config:** `PpdDriverPlatform` type; docs explain expectations and degradation semantics.
- **Dependencies:** `ppd-driver-platform.h`.
- **Integration role:** Hierarchy anchor for platform-specific implementations.
- **Risks:** None directly.
- **Study notes:** Behavior is in subclasses; this file is structural/documentational.

## `sources/base-system/power-profiles-daemon/src/ppd-driver-platform.h`
- **Purpose:** Declares derivable platform-driver class.
- **Important symbols/config:** `PpdDriverPlatformClass` inheriting `PpdDriverClass`.
- **Dependencies:** `ppd-driver.h`.
- **Integration role:** Extension interface for platform backends.
- **Risks:** None significant.
- **Study notes:** No extra vfuncs beyond base driver contract.

## `sources/base-system/power-profiles-daemon/src/ppd-driver.c`
- **Purpose:** Base class for all profile drivers: properties, signals, and virtual method wrappers.
- **Important symbols/config:** Properties `driver-name`, `profiles`, `performance-degraded`; signals `profile-changed`, `probe-request`; activation reason stringifier.
- **Dependencies:** GObject, `ppd-enums`.
- **Integration role:** Common driver ABI used by daemon to probe/apply/reconcile profile state.
- **Risks:** Property/state correctness is critical; bad subclass behavior propagates directly to D-Bus-visible state.
- **Study notes:** Signal semantics (`profile-changed`, `probe-request`) are key to understanding dynamic re-probe and external profile changes.

## `sources/base-system/power-profiles-daemon/src/ppd-driver.h`
- **Purpose:** Public driver API and subclass contract.
- **Important symbols/config:** `PpdProfileActivationReason`, `PpdDriverClass` vfuncs, helper accessors/emitter declarations.
- **Dependencies:** GObject, `ppd-profile.h`.
- **Integration role:** Defines extension surface for all CPU/platform drivers.
- **Risks:** Subclasses must respect single-flag profile assumptions and error behavior.
- **Study notes:** Activation reason semantics matter for policy differences in drivers.

## `sources/base-system/power-profiles-daemon/src/ppd-enums.c.in`
- **Purpose:** `gnome.mkenums` template generating enum/flags `GType` registration C code.
- **Important symbols/config:** Template blocks for values and `g_enum`/`g_flags` registration.
- **Dependencies:** GLib type system, generated include of source header.
- **Integration role:** Enables runtime enum/flags reflection used by profile string conversion helpers.
- **Risks:** Template/schema mismatch can break generated type registration.
- **Study notes:** Generated output, not hand-edited logic.

## `sources/base-system/power-profiles-daemon/src/ppd-enums.h.in`
- **Purpose:** Header template for generated enum `GType` declarations.
- **Important symbols/config:** `PPD_TYPE_*` macros and `*_get_type()` declarations.
- **Dependencies:** GLib/GObject, `gnome.mkenums`.
- **Integration role:** Shared typed-enum interface for multiple C modules.
- **Risks:** Build-gen mismatch can cause missing symbols.
- **Study notes:** Pairs directly with `ppd-enums.c.in`.

## `sources/base-system/power-profiles-daemon/src/ppd-profile.c`
- **Purpose:** Utility conversions between profile/power enums and string nicknames.
- **Important symbols/config:** `ppd_profile_to_str`, `ppd_profile_from_str`, `ppd_profile_has_single_flag`, `ppd_power_changed_reason_to_str`.
- **Dependencies:** Generated enum `GType`s via `ppd-enums`.
- **Integration role:** Central serialization/deserialization used in D-Bus/property/config paths.
- **Risks:** Invalid strings map to `PPD_PROFILE_UNSET`; callers must validate.
- **Study notes:** Relies on enum nicknames, so enum declaration changes affect public-facing strings.

## `sources/base-system/power-profiles-daemon/src/ppd-profile.h`
- **Purpose:** Core enums and constants for probe/profile/power reason semantics.
- **Important symbols/config:** `PpdProbeResult`, flag enum `PpdProfile`, `PpdPowerChangedReason`, `PPD_PROFILE_ALL`, `PPD_PROFILE_UNSET`.
- **Dependencies:** GLib.
- **Integration role:** Shared canonical types across daemon, drivers, actions, CLI-facing behavior.
- **Risks:** Profile is flags enum; some helpers/callers assume single-bit values.
- **Study notes:** This header is foundational for interpreting nearly every module.

## `sources/base-system/power-profiles-daemon/src/ppd-utils.c`
- **Purpose:** Shared helpers for sysfs path resolution, file writes, monitors, device lookup, and CPU vendor detection.
- **Important symbols/config:** `ppd_utils_get_sysfs_path` (`UMOCKDEV_DIR` support), `ppd_utils_write*`, `ppd_utils_find_device`, `ppd_utils_match_cpu_vendor`.
- **Dependencies:** GLib/GIO, GUdev, libc file APIs.
- **Integration role:** Low-level IO substrate used by most drivers/actions.
- **Risks:** `ppd_utils_write` does not advance the buffer pointer on partial writes, which is usually benign for tiny sysfs writes but is a correctness hazard.
- **Study notes:** For testability, note consistent `UMOCKDEV_DIR` indirection across sysfs/proc paths.

## `sources/base-system/power-profiles-daemon/src/ppd-utils.h`
- **Purpose:** Declarations for shared utility functions.
- **Important symbols/config:** Write helpers, sysfs monitor/device lookup, CPU vendor match API.
- **Dependencies:** GUdev/GIO headers.
- **Integration role:** Common include for driver/action modules.
- **Risks:** API is low-level; callers must enforce path/value validity and error handling.
- **Study notes:** Keep this aligned with `ppd-utils.c` to avoid signature drift.

