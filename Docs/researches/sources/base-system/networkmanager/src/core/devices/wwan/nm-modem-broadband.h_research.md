# Research: sources/base-system/networkmanager/src/core/devices/wwan/nm-modem-broadband.h

Source group: `group-003960-083f2bee37b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/libnm-wwan.ver`
- Purpose: ELF version script controlling exported symbols for `libnm-wwan`.
- Important symbols/configuration: exports only selected `nm_modem_*` and `nm_modem_manager_*` APIs; `local: *;` hides everything else.
- Dependencies: linker support for `--version-script`; build system passes this script during link.
- Integration role: enforces WWAN plugin ABI boundary and prevents accidental symbol leakage.
- Risks: export list drift can silently break downstream modules/plugins if a needed symbol is omitted or renamed.
- Study notes: pair this file with `meson.build` export checks (`check-wwan`) to understand ABI enforcement workflow.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/meson.build`
- Purpose: build orchestration for WWAN core library and device plugin.
- Important symbols/configuration: builds `libnm_wwan` (shared library) and `nm-device-plugin-wwan` (shared module); optional `nm-modem-ofono.c` via `enable_ofono`; version-script linking; export tests.
- Dependencies: `core_plugin_dep`, `libsystemd_dep`, `mm_glib_dep`, optional oFono source, linker scripts (`libnm-wwan.ver`, `linker_script_devices`).
- Integration role: wires WWAN pieces into `core_plugins`, installs into `nm_plugindir`, and runs symbol-export validation and unit tests.
- Risks: `override_options: ['b_lundef=false']` can mask unresolved-symbol issues until runtime; optional oFono path changes build surface.
- Study notes: this file defines the load-time architecture: common modem logic in `libnm-wwan`, device-facing entry in `nm-device-plugin-wwan`.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/nm-device-modem.c`
- Purpose: `NMDeviceModem` implementation bridging generic `NMDevice` activation/state machine with backend `NMModem`.
- Important symbols/configuration: stage handlers (`act_stage1_prepare`, `act_stage2_config`, `act_stage3_ip_config`), availability/enabled checks, async deactivate path, DBus properties (`ModemCapabilities`, `CurrentCapabilities`, `DeviceId`, `OperatorCode`, `Apn`), rfkill type `NM_RFKILL_TYPE_WWAN`.
- Dependencies: `NMModem` API, `NMDevice` core hooks, L3 config objects, sysctl IPv6 controls, activation scheduling, autoconnect-block reasons.
- Integration role: receives modem signals (prepare/auth/new-config/state/removed), updates device state, and triggers IP configuration progression.
- Risks: async race handling is complex (stage pending/completed checks, signal timing); wrong state transitions can produce false failures or stuck activation.
- Study notes: activation is split across modem callbacks and device scheduler; track `stage1_state`/`stage2_state` transitions first when debugging.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/nm-device-modem.h`
- Purpose: public header for `NMDeviceModem` type and constructor.
- Important symbols/configuration: type macros, property-name constants (`modem`, `modem-capabilities`, `current-capabilities`, `device-id`, `operator-code`, `apn`), `nm_device_modem_new(NMModem*)`.
- Dependencies: `devices/nm-device.h`, `nm-modem.h`.
- Integration role: exposes modem device object to WWAN factory/plugin code.
- Risks: property string constants are part of internal API contract; mismatches would break property wiring.
- Study notes: thin interface; real behavior lives in `nm-device-modem.c`.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/nm-modem-broadband.c`
- Purpose: `NMModemBroadband` backend using ModemManager (`libmm-glib`) for 3GPP/3GPP2 modem control, connection setup, and IP config extraction.
- Important symbols/configuration: connect state machine (`ConnectStep`), APN auto-discovery (`nm_service_providers_find_gsm_apn`), SIM PIN flow, initial EPS bearer config (version-gated), modem enable/disable via MM, stage3 IP config builder for IPv4/IPv6.
- Dependencies: ModemManager D-Bus interfaces (`MMObject`, `MMModem`, `MMModemSimple`, `MMModem3gpp`, `MMSim`, `MMBearer*`), NM core connection/settings/IP APIs.
- Integration role: concrete `NMModemClass` implementation used by `NMDeviceModem` and created by `NMModemManager`.
- Risks: high async complexity (multi-step retries, cancellation, callback ordering); capability/version conditionals can diverge behavior across MM versions; IP method/family mapping must stay aligned with MM enums.
- Study notes: debug order is `modem_act_stage1_prepare` -> `connect_context_step` -> `connect_ready` -> `stage3_ip_config_start`; many failures are translated through `translate_mm_error`.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/nm-modem-broadband.h`
- Purpose: type declaration and constructor for ModemManager-backed modem object.
- Important symbols/configuration: GObject type macros; `nm_modem_broadband_new(GObject *object, GError **error)`.
- Dependencies: `nm-modem.h` plus runtime expectation of `MMObject`.
- Integration role: used by modem manager when MM object appears.
- Risks: constructor requires valid MM modem object with primary port; callers must pre-validate.
- Study notes: intentionally minimal; lifecycle/behavior implemented in `.c`.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/nm-modem-manager.c`
- Purpose: singleton manager tracking modem backends from ModemManager (and optional oFono), exposing add/remove and service-owner state.
- Important symbols/configuration: `nm_modem_manager_get()`, `nm_modem_manager_get_modems()`, `MODEM_ADDED` signal, name-owner refcount proxy API, MM poke/relaunch logic (`MODEM_POKE_INTERVAL`), optional `WITH_OFONO` path.
- Dependencies: system bus (`g_bus_get`), `MMManager` object manager, `systemd` boot detection (`sd_booted()`), optional oFono D-Bus proxy, hash table of active modems.
- Integration role: source-of-truth modem inventory for higher WWAN device factory logic.
- Risks: lifecycle timing around name-owner changes, relaunch scheduling, and cancellables can cause stale state if mishandled; two backend paths (MM/oFono) increase edge cases.
- Study notes: read as two layers: MM object-manager tracking, then lightweight name-owner proxy tracking for external observers.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/nm-modem-manager.h`
- Purpose: public interface for modem manager singleton and constants for MM D-Bus service.
- Important symbols/configuration: DBus constants (`org.freedesktop.ModemManager1` service/path/interface), `NM_MODEM_MANAGER_MODEM_ADDED`, name-owner APIs, modem list getter.
- Dependencies: `nm-modem.h`.
- Integration role: stable entrypoint for other core components needing modem discovery/status.
- Risks: DBus constant mismatch would break discovery globally.
- Study notes: combines lifecycle API and observer API (name-owner ref/unref/get) in one header.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/nm-modem-ofono.c`
- Purpose: `NMModem` implementation for oFono-based stacks (legacy/optional backend).
- Important symbols/configuration: oFono DBus proxy graph (Modem, SimManager, ConnectionManager, ConnectionContext), deterministic UUID generation from IMSI+context path, generated GSM connection management in `NMSettings`, deferred activation timeout while searching signal.
- Dependencies: oFono DBus interfaces/signals, NM settings subsystem, L3 config builder for IPv4 static settings.
- Integration role: alternative backend created by `NMModemManager` when `WITH_OFONO`; integrates with same `NMDeviceModem` activation framework.
- Risks: heavy reliance on custom oFono properties/signals and variant parsing; generated connection lifecycle can conflict with user-edited profiles; many async proxies/cancellables and context tracking paths.
- Study notes: key flow is context discovery -> generated connection mapping -> activation via `SetProperty("Active")` -> parse `Settings` -> emit prepare/new-config signals.

### FILE: `sources/base-system/networkmanager/src/core/devices/wwan/nm-modem-ofono.h`
- Purpose: type declaration and protocol constants for oFono modem backend.
- Important symbols/configuration: oFono service/interface constants, `OFONO_ERROR_IN_PROGRESS`, constructor `nm_modem_ofono_new(const char *path)`.
- Dependencies: `nm-modem.h`; runtime oFono presence.
- Integration role: shared constants keep `.c` DBus calls/signals consistent and enable manager-side construction.
- Risks: interface string drift against actual oFono API would break backend discovery/operation.
- Study notes: this header is the backend contract surface; operational behavior is entirely in `nm-modem-ofono.c`.

