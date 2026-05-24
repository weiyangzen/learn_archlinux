# Research: sources/base-system/networkmanager/src/core/devices/team/nm-team-factory.c

Source group: `group-003954-695f332dccaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/devices/team/meson.build`
- **Purpose**: Builds and installs the Team device plugin module (`nm-device-plugin-team`) for NetworkManager core.
- **Important symbols/config**:
  - `shared_module('nm-device-plugin-team', ...)` with sources:
    - `nm-device-team.c`
    - `nm-team-factory.c`
  - Dependencies: `core_plugin_dep`, `jansson_dep`, `libteamdctl_dep`.
  - Linker controls: `ldflags_linker_script_devices`, `linker_script_devices`.
  - Installed to `nm_plugindir`.
  - Registered via `core_plugins += libnm_device_plugin_team`.
  - Export/symbol test: `check-local-devices-team`.
- **Dependencies/integration**:
  - Integrates as a dynamically loaded core device plugin.
  - Requires JSON handling (`jansson`) and teamd control library (`libteamdctl`).
- **Risks**:
  - Missing `libteamdctl`/`jansson` breaks build or runtime feature availability.
  - Export check implies strict symbol visibility; linker script regressions can break plugin load.
- **Study notes**:
  - This file is the wiring point proving Team support is modular, not baked directly into monolithic core objects.

---

### `sources/base-system/networkmanager/src/core/devices/team/nm-device-team.c`
- **Purpose**: Implements `NMDeviceTeam`, a controller-type software device that manages Linux team interfaces and coordinates with `teamd`.
- **Important symbols/config**:
  - Private state: `NMDeviceTeamPrivate` (`tdc`, `teamd_pid`, timeout/watch IDs, `port_configs`, `stage1_state`, `config`).
  - Activation/control flow:
    - `act_stage1_prepare()` decides whether to reuse existing teamd, kill/restart, or postpone.
    - `teamd_start()`, `teamd_kill()`, `teamd_cleanup()`, `teamd_ready()`, `teamd_gone()`.
  - teamdctl interactions:
    - `_tdc_connect_new()`, `ensure_teamd_connection()`
    - `teamd_read_config()`
    - port config push/get via `teamdctl_port_config_*`.
  - Port operations:
    - `attach_port()` and `detach_port()` manipulate kernel links plus teamd JSON port config.
  - Device realization:
    - `create_and_realize()` uses `nm_platform_link_team_add`.
  - D-Bus/exported property:
    - `NM_DEVICE_TEAM_CONFIG` exposed via interface info (`Config`).
- **Dependencies**:
  - GLib/GObject lifecycle and async primitives (`g_timeout_add_seconds`, child watch, file monitor, bus watch).
  - `libteamdctl` for control plane.
  - `jansson` for JSON mutation (injecting cloned MAC `hwaddr`).
  - NM internals: activation stages, platform link APIs, DBus manager, settings (`NMSettingTeam`, `NMSettingTeamPort`).
- **Integration role**:
  - Core runtime logic for Team devices in NM’s device state machine.
  - Bridges three planes:
    1. NM connection/settings model
    2. Kernel team link attach/release
    3. userspace `teamd` process/control channel
- **Risks**:
  - **Concurrency/state complexity**: multiple watchers/timeouts (`teamd_timeout`, child watch, DBus/usock events) can race; correctness relies on guard flags (`kill_in_progress`, `stage1_state`).
  - **External daemon dependence**: startup/respawn failure causes activation failure (`NM_DEVICE_STATE_REASON_TEAMD_CONTROL_FAILED`).
  - **Config drift edge cases**: mismatch handling may kill existing teamd; if pid ownership/visibility is unclear, behavior can be disruptive.
  - **Port config sanitation is minimal**: only newline replacement before raw push.
- **Study notes**:
  - Key design pattern: optimistic reuse of external/assumed teamd, but strict failure behavior during active activation windows.
  - Watch how `constructed()` chooses DBus watch vs socket monitor depending on system DBus availability.

---

### `sources/base-system/networkmanager/src/core/devices/team/nm-device-team.h`
- **Purpose**: Public/internal header declaring Team device GObject type and constructor.
- **Important symbols/config**:
  - Type macros: `NM_TYPE_DEVICE_TEAM`, cast/check helpers.
  - Property key: `NM_DEVICE_TEAM_CONFIG` (`"config"`).
  - API:
    - `GType nm_device_team_get_type(void);`
    - `NMDevice *nm_device_team_new(const char *iface);`
- **Dependencies/integration**:
  - Extends base `NMDevice` (`devices/nm-device.h`).
  - Used by factory and plugin code to instantiate Team devices.
- **Risks**:
  - Standard GObject macro/header surface; low direct risk.
  - Property string contract (`"config"`) must stay aligned with DBus/property definitions in `.c`.
- **Study notes**:
  - Minimal interface confirms most behavior is intentionally encapsulated in implementation and factory registration.

---

### `sources/base-system/networkmanager/src/core/devices/team/nm-team-factory.c`
- **Purpose**: Implements plugin factory that declares Team support and creates `NMDeviceTeam` instances.
- **Important symbols/config**:
  - `NM_DEVICE_FACTORY_DECLARE_TYPES(...)` advertises:
    - link type: `NM_LINK_TYPE_TEAM`
    - setting type: `NM_SETTING_TEAM_SETTING_NAME`
  - Plugin entrypoint:
    - `G_MODULE_EXPORT NMDeviceFactory *nm_device_factory_create(...)`
    - sets manager capability: `nm_manager_set_capability(..., NM_CAPABILITY_TEAM)`.
  - `create_device(...)` returns `nm_device_team_new(iface)`.
- **Dependencies**:
  - NM factory framework (`nm-device-factory.h`), manager capability system, platform link typing.
  - GLib module export (`gmodule.h`) for dynamic plugin loading.
- **Integration role**:
  - Registration/discovery layer connecting the built plugin to NM’s device factory architecture.
  - Ensures Team capability is advertised only when this plugin is loaded.
- **Risks**:
  - If factory declaration types drift from `NMDeviceTeam` behavior, device matching/creation can silently fail.
  - Capability flag is set at factory creation time; plugin load problems can hide Team support entirely.
- **Study notes**:
  - This file is thin by design; most runtime logic lives in `nm-device-team.c`, while this handles type/capability plumbing.

