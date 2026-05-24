# Research: sources/base-system/networkmanager/src/core/nm-firewalld-manager.h

Source group: `group-003939-824b3d4bda34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/nm-dbus-manager.c`
- **Purpose:** Central D-Bus runtime for the daemon: owns system bus connection, ObjectManager endpoint, object registration/unregistration, property/method dispatch, caller identity lookup, and private peer D-Bus servers.
- **Important symbols/config:** `OBJECT_MANAGER_SERVER_BASE_PATH` (`/org/freedesktop`), `NMDBusManagerPrivate`, `RegistrationData` (per-interface object registration + property cache), `CallerInfo` cache (UID/PID, 1s TTL, max ~5 entries), `PRIVATE_CONNECTION_NEW`/`...DISCONNECTED` signals, shutdown gate `priv->shutting_down`.
- **Dependencies:** GLib/GIO D-Bus (`GDBusConnection`, `GDBusServer`, `GDBusObjectManagerServer`), NM D-Bus metadata helpers (`nm_dbus_utils_*`), `NMAuthSubject`, c-list utilities.
- **Integration role:** Backbone used by all `NMDBusObject` subclasses to export APIs and emit `InterfacesAdded/Removed` + `PropertiesChanged`; also provides caller identity and auth-subject construction for policy checks.
- **Risks:** synchronous bus round-trips for UID/PID (`GetConnectionUnixUser/ProcessID`) can block; private-server auth hardcodes root-only (`uid == 0`); property cache consistency depends on timely notify/thaw ordering; shutdown behavior intentionally rejects most methods.
- **Study notes:** Trace lifecycle `setup -> request_name_sync -> start -> stop -> dispose`; study async property-set path via `set_property_handler`; inspect `export_version_id` checks in callers for stale async operations.

## FILE: `sources/base-system/networkmanager/src/core/nm-dbus-manager.h`
- **Purpose:** Public/internal interface for `NMDBusManager` singleton and D-Bus object/export helpers.
- **Important symbols/config:** `NMDBusManagerSetPropertyHandler`, `NM_MAIN_DBUS_CONNECTION_GET`, object export hooks (`_nm_dbus_manager_obj_export/unexport/notify/emit_signal`), caller info/auth helpers, private server registration API.
- **Dependencies:** `nm-dbus-utils.h` types, GLib D-Bus types, `NMAuthSubject`.
- **Integration role:** Contract consumed across core modules for bus startup, method auth checks, and D-Bus object plumbing.
- **Risks:** Mixed public/internal APIs in one header; misuse of underscored helpers outside intended object lifecycle can desync registration state.
- **Study notes:** Pair with `nm-dbus-object.h` to understand strict cooperation boundaries.

## FILE: `sources/base-system/networkmanager/src/core/nm-dbus-object.c`
- **Purpose:** Abstract base class for D-Bus-exported daemon objects; handles export path creation, export/unexport lifecycle, signal emission, and batched property-change forwarding.
- **Important symbols/config:** `NMDBusObject` type, `EXPORTED_CHANGED` signal, `_create_export_path()` using class `export_path` templates and optional counters, `dispatch_properties_changed()` forwarding to manager.
- **Dependencies:** `NMDBusManager` for actual bus registration and signal emission, GLib object lifecycle hooks.
- **Integration role:** Base for concrete exported types (devices, DHCP configs, settings objects) to get consistent path/version/lifecycle semantics.
- **Risks:** Unexport emits local `exported-changed` before actual D-Bus unregister (intentional ordering); async consumers must handle `is_unexporting` and `export_version_id` to avoid stale references.
- **Study notes:** Understand why overriding `notify()` is discouraged (can break batched `PropertiesChanged` behavior).

## FILE: `sources/base-system/networkmanager/src/core/nm-dbus-object.h`
- **Purpose:** Defines `NMDBusObject` data contract and class metadata needed for export.
- **Important symbols/config:** `NMDBusExportPath`, macros `NM_DBUS_EXPORT_PATH_STATIC/NUMBERED`, `_NMDBusObjectInternal` (`path`, manager backpointer, registration lists, `export_version_id`, `is_unexporting`), class fields `interface_infos`, `export_on_construction`.
- **Dependencies:** c-list, D-Bus metadata types from `nm-dbus-utils.h`.
- **Integration role:** Shared ABI between object layer and manager layer; many modules depend on inline helpers like `nm_dbus_object_get_path[_still_exported]()`.
- **Risks:** Internal struct layout assumptions are relied on by manager hashing/lookup; changing offsets can break hidden coupling.
- **Study notes:** Follow comments around sibling class path counters to avoid duplicate path generation bugs.

## FILE: `sources/base-system/networkmanager/src/core/nm-dbus-utils.c`
- **Purpose:** Utility layer for D-Bus metadata lookup, property-to-variant conversion, path list/value helpers, and tracked object-path notification helper (`NMDBusTrackObjPath`).
- **Important symbols/config:** lookup helpers (`nm_dbus_utils_interface_info_lookup_*`), `nm_dbus_utils_get_property`, path marshaling helpers, `NMDBusTrackObjPath` init/set/get/deinit logic tied to `exported-changed`.
- **Dependencies:** GLib GObject/GVariant, `nm-dbus-object` path semantics.
- **Integration role:** Shared by manager/object code and object implementations to map GObject properties into D-Bus payloads consistently.
- **Risks:** Relies on property name/signature correctness; wrong signature or stale object export state can produce assertions or invalid paths.
- **Study notes:** `nm_dbus_track_obj_path_set()` is key for propagating reference-path updates safely during export/unexport transitions.

## FILE: `sources/base-system/networkmanager/src/core/nm-dbus-utils.h`
- **Purpose:** Declarative macros/types for extended D-Bus interface metadata (properties/methods/annotations) plus utility API declarations.
- **Important symbols/config:** `NMDBusPropertyInfoExtended` (readable/readwrite variants with permission/audit fields), `NMDBusMethodInfoExtended` (`handle`, `allow_during_shutdown`), interface list and annotation macros.
- **Dependencies:** GLib D-Bus introspection structs.
- **Integration role:** Compile-time schema definition mechanism used by concrete D-Bus objects and manager dispatch.
- **Risks:** Macro-heavy API is powerful but brittle; incorrect static definitions silently affect runtime dispatch/auth logic.
- **Study notes:** Read macro expansions once with preprocessor output when debugging metadata issues.

## FILE: `sources/base-system/networkmanager/src/core/nm-dcb.c`
- **Purpose:** Configures/cleans Data Center Bridging and FCoE via helper tools (`dcbtool`, `fcoeadm`).
- **Important symbols/config:** `do_helper()` command builder, `_dcb_enable/_dcb_setup/_dcb_cleanup`, `_fcoe_setup/_fcoe_cleanup`, command macros `SET_FLAGS`/`SET_APP`, `run_helper()` using `g_spawn_sync`.
- **Dependencies:** `NMSettingDcb` getters, platform link/carrier APIs for cleanup timing, helper binary discovery.
- **Integration role:** Applies low-level NIC DCB policy during connection activation/teardown.
- **Risks:** External command dependency/version behavior differences (noted lldpad quirks); partial failures can leave mixed hardware state; synchronous spawning blocks caller thread.
- **Study notes:** Cleanup path intentionally tolerates some failures; inspect carrier wait rationale before changing timing.

## FILE: `sources/base-system/networkmanager/src/core/nm-dcb.h`
- **Purpose:** Public/testable API for DCB/FCoE operations.
- **Important symbols/config:** top-level `nm_dcb_enable/setup/cleanup`, test hook `DcbFunc`, helper selector constants `DCBTOOL`/`FCOEADM`.
- **Dependencies:** `nm-setting-dcb.h`.
- **Integration role:** Allows production path via internal helper runner and unit tests via injected runner.
- **Risks:** Exposed internal helpers (`_dcb_*`, `_fcoe_*`) can be misused if called out of intended sequence.
- **Study notes:** Good seam for mocking helper command behavior in tests.

## FILE: `sources/base-system/networkmanager/src/core/nm-default-daemon.h`
- **Purpose:** Shared daemon-side “default include” that sets compilation mode and imports core type/error/log headers.
- **Important symbols/config:** `NETWORKMANAGER_COMPILATION` set to daemon mode; includes `nm-version.h`, core types, errors, logging.
- **Dependencies:** libnm/glib auxiliary default include and NM core headers.
- **Integration role:** Standardizes compile-time environment across core daemon source files.
- **Risks:** Any macro/config change here has broad cross-module impact.
- **Study notes:** Treat as foundational include policy, not feature logic.

## FILE: `sources/base-system/networkmanager/src/core/nm-dhcp-config.c`
- **Purpose:** D-Bus-exported DHCP lease/options object model for IPv4 and IPv6.
- **Important symbols/config:** abstract `NMDhcpConfig` holding `NML3ConfigData` + cached `options` variant; concrete `NMDhcp4Config`/`NMDhcp6Config` with numbered export paths and `Options` D-Bus property.
- **Dependencies:** `NMDBusObject` base, L3 config/lease APIs, variant conversion helpers.
- **Integration role:** Supplies DHCP option data to D-Bus clients and to dispatcher payload construction.
- **Risks:** Option cache update compares full `GVariant`; frequent churn could produce repeated property notifications; lifetime correctness depends on sealed/refcounted `NML3ConfigData`.
- **Study notes:** `_l3cd_to_options()` and `nm_dhcp_config_set_lease()` are key update points.

## FILE: `sources/base-system/networkmanager/src/core/nm-dhcp-config.h`
- **Purpose:** API for constructing/querying DHCP config objects.
- **Important symbols/config:** property names `NM_DHCP_CONFIG_OPTIONS`/`...L3CD`, constructor by address family, getters for option map and keyed option.
- **Dependencies:** `NML3ConfigData`, `NMUtilsNamedValue`.
- **Integration role:** Used by device/core logic to expose DHCP state consistently.
- **Risks:** Caller must pass correct family and valid `NML3ConfigData` ownership expectations.
- **Study notes:** Focus on read-only consumer contract; mutation is via `set_lease()`.

## FILE: `sources/base-system/networkmanager/src/core/nm-dispatcher.c`
- **Purpose:** Client-side orchestrator for invoking `NetworkManager-dispatcher` D-Bus actions, building rich context payloads, handling async/sync flows, and parsing script results.
- **Important symbols/config:** `CALL_TIMEOUT` 10min, `NMDispatcherCallId`, action tables (`Action2` preferred with `Action` fallback), global request table `gl.requests`, per-action payload builder with connection/device/IP/DHCP/VPN data.
- **Dependencies:** D-Bus helpers, device/act-request/settings/connection/L3/DHCP modules, connectivity state.
- **Integration role:** Bridge from state transitions in core daemon to external dispatcher scripts and device-handler hooks.
- **Risks:** Long synchronous calls can stall; global mutable state (`gl`) is process-wide; partial compatibility handling with old dispatcher versions adds branching complexity.
- **Study notes:** Study `build_call_parameters()` schema and `dispatcher_results_process()` for compatibility and error semantics.

## FILE: `sources/base-system/networkmanager/src/core/nm-dispatcher.h`
- **Purpose:** Dispatcher action enum and invocation API surface.
- **Important symbols/config:** `NMDispatcherAction` enum, callback typedefs (`NMDispatcherFunc`, `NMDispatcherFuncDH`), async/sync call variants, cancel API.
- **Dependencies:** NM device/connection/connectivity types.
- **Integration role:** Consumed by manager/device activation flows to trigger dispatcher scripts.
- **Risks:** Action type mismatch (device-handler vs regular) is validated at runtime; misuse can fail fast.
- **Study notes:** `NM_DISPATCHER_ACTION_DHCP_CHANGE_X()` macro simplifies IPv4/IPv6 event mapping.

## FILE: `sources/base-system/networkmanager/src/core/nm-firewall-utils.c`
- **Purpose:** Firewall rule programming abstraction for shared networking and WireGuard, supporting nftables and iptables backends (plus MLAG nft rules generation).
- **Important symbols/config:** backend selection cache + config override (`main.firewall-backend`), nft async call machinery (`nm_firewall_nft_call` + timeout/cancel), iptables command builders, shared-NAT/filter constructors, WireGuard mark rules, MLAG nft command generator.
- **Dependencies:** NM config/log/platform helpers, subprocess APIs, IP config types.
- **Integration role:** Applied by higher-level sharing/VPN/bonding logic to enforce packet policy in kernel firewall.
- **Risks:** External tooling dependency and command-construction sensitivity; nft chain/table naming and interface sanitization are security-critical; backend auto-detection defaults to nftables even if tools absent can defer failure to execution time.
- **Study notes:** Compare nft vs iptables semantics (not identical in all details); inspect `_nft_ifname_valid()` and `_iptables_get_name()` for injection/length constraints.

## FILE: `sources/base-system/networkmanager/src/core/nm-firewall-utils.h`
- **Purpose:** Public firewall utility interface and backend enum.
- **Important symbols/config:** `NMFirewallBackend`, `NMFirewallConfig` lifecycle, shared/WireGuard apply APIs, nft async API, MLAG command generator.
- **Dependencies:** GLib async types, IP config types.
- **Integration role:** Entry point for core modules needing firewall programming without backend-specific code.
- **Risks:** Callers of async nft API must always consume finish/error path; sync wrappers may hide failures if ignored.
- **Study notes:** Distinguish configuration object (`NMFirewallConfig`) from direct one-shot nft helper APIs.

## FILE: `sources/base-system/networkmanager/src/core/nm-firewalld-manager.c`
- **Purpose:** Tracks firewalld D-Bus availability/name-owner and performs interface-zone add/change/remove operations with queued startup handling.
- **Important symbols/config:** singleton `NMFirewalldManager`, pending call list (`NMFirewalldManagerCallId`), state-change signal types (`INITIALIZED`, `NAME_OWNER_CHANGED`, `RELOADED`), startup `GetNameOwner` probe, per-call idle “fake success” mode when firewalld not running.
- **Dependencies:** main D-Bus connection from `NMDBusManager`, D-Bus signal subscription helpers, c-list.
- **Integration role:** Decouples NM from firewalld lifecycle; lets networking operations proceed even when firewalld absent while still integrating when available.
- **Risks:** Simulated success when firewalld absent may mask policy drift; pending-call ordering/reentrancy carefully managed but complex; specific remote error strings are treated as non-fatal.
- **Study notes:** Follow transition logic in `name_owner_changed()` to understand when queued D-Bus vs idle completions happen.

## FILE: `sources/base-system/networkmanager/src/core/nm-firewalld-manager.h`
- **Purpose:** API and types for firewalld manager operations and callbacks.
- **Important symbols/config:** `NMFirewalldManagerStateChangedType`, add/change/remove APIs returning cancellable `CallId`, `nm_firewalld_manager_get_running()`.
- **Dependencies:** GLib object/error types.
- **Integration role:** Used by higher-level code to synchronize interface zone membership with firewalld.
- **Risks:** Caller must manage returned call IDs and optional cancellation correctly; “running” reflects name-owner/init state, not deep health.
- **Study notes:** Treat callbacks as completion of request submission outcome, not full firewall policy verification.

