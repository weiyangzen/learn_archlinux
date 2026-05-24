# Research: sources/base-system/networkmanager/src/core/ppp/nm-ppp-manager-call.c

Source group: `group-003975-2889c52dc4a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/ppp/meson.build`
- **Purpose:** Builds two shared modules for PPP support: pppd-side plugin (`nm-pppd-plugin.so`) and NM core-side PPP plugin (`libnm-ppp-plugin.so`).
- **Important symbols/config:** `pppd_plugin_dir`, `nm_plugindir`, linker version script `nm-ppp-plugin.ver`.
- **Dependencies:** `glib_dep`, `pppd_dep`, `libnm_core_public_dep`, plus internal NM libs (`libnm_core_impl`, logging/aux libs).
- **Integration role:** Establishes split architecture: pppd plugin talks D-Bus; NM daemon loads `ppp_ops` from core plugin.
- **Risks/study notes:** Install path correctness is critical; mismatch breaks runtime plugin discovery.

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-manager-call.c`
- **Purpose:** Runtime loader/dispatcher for PPP manager ops via `GModule` (`ppp_ops` vtable).
- **Important symbols/config:** `PPP_PLUGIN_PATH` (`NMPLUGINDIR/libnm-ppp-plugin.so`), atomic `_ppp_ops`, `nm_utils_validate_plugin()`.
- **Dependencies:** GLib atomics/modules, file `stat`, NM manager error domain, `NMPPPOps` ABI.
- **Integration role:** Decouples daemon from concrete PPP implementation; forwards create/start/stop/stop_cancel calls.
- **Risks/study notes:** Plugin load/validation failures map to `NM_MANAGER_ERROR_MISSING_PLUGIN`; module made resident (no unload), so ABI mistakes persist for process lifetime.

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-manager-call.h`
- **Purpose:** Public call-through API for creating/starting/stopping PPP manager instances.
- **Important symbols/config:** `nm_ppp_manager_create/start/stop/stop_cancel`.
- **Dependencies:** `nm-ppp-manager.h` types (`NMPPPManager`, stop handle/callback).
- **Integration role:** Thin interface used by higher-level PPP orchestration (`nm-ppp-mgr.c`).
- **Risks/study notes:** Contract assumes plugin was successfully loaded before operations.

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-manager.c`
- **Purpose:** Concrete PPP manager implementation exported as `ppp_ops`; spawns/controls `pppd`, handles PPP D-Bus interface, converts plugin-reported config into NM L3 config.
- **Important symbols/config:** `NM_PPPD_PLUGIN`, D-Bus methods (`NeedSecrets`, `SetIp4Config`, `SetIp6Config`, `SetState`, `SetIfindex`), signals (`state-changed`, `ifindex-set`, `new-config`, `stats`), `pppd` cmdline builder.
- **Dependencies:** GLib/GObject/GDBus, NM platform/L3 config APIs, Linux PPP/ioctl headers, `nm-pppd-plugin.h` config keys.
- **Integration role:** Central bridge between pppd plugin callbacks and NM activation flow; exports `const NMPPPOps ppp_ops`.
- **Risks/study notes:**  
  - Secret flow intentionally reduced to username/password only (simpler ABI, less metadata).  
  - IPv4/IPv6 arrival order is loose; comments note API/state model limitations.  
  - Stats use `guint` (possible truncation vs large counters).  
  - Timeout path marked as legacy/technical debt (`FIXME` around NMPppMgr transition).

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-manager.h`
- **Purpose:** Minimal type/signal contract for `NMPPPManager`.
- **Important symbols/config:** property `parent-iface`; signal names; opaque stop handle and callback signature.
- **Dependencies:** GObject-based manager implementation.
- **Integration role:** Shared interface between loader wrapper, manager implementation, and callers.
- **Risks/study notes:** Opaque types keep ABI surface small but push semantics into `.c` behavior/docs.

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-mgr.c`
- **Purpose:** Higher-level PPP state machine wrapper around `NMPPPManager` for device activation logic.
- **Important symbols/config:** `NMPppMgrState` transitions, callbacks (`STATE_CHANGED`, `STATS_CHANGED`), connect timeout, cached IPv4/IPv6 config.
- **Dependencies:** `nm-ppp-manager-call`, NM netns/platform/device utilities, `NMActRequest`.
- **Integration role:** Consumes low-level manager signals, normalizes into structured callback data for upper layers.
- **Risks/study notes:**  
  - Known ambiguity: may declare success after IPv4 even if IPv6 might still arrive (explicitly documented).  
  - In `_ppp_signal_ifindex_set`, emitted reason text/reason on success path appears inconsistent (reuses failure wording).  
  - Lifetime uses pointer-offset userdata trick; safe only while object layout assumptions hold.

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-mgr.h`
- **Purpose:** Public API/state definitions for the higher-level PPP manager.
- **Important symbols/config:** state enum (including final failed states), callback payload (`NMPppMgrCallbackData`), config struct (`NMPppMgrConfig`).
- **Dependencies:** `nm-l3cfg.h`, NM types (`NMNetns`, `NMActRequest`, `NMDeviceStateReason`).
- **Integration role:** Contract for callers that want PPP lifecycle + IP/stats updates without direct D-Bus/plugin details.
- **Risks/study notes:** `NM_IS_PPP_MGR` is assert-style macro (not runtime type system); misuse in non-assert builds can be harder to detect.

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-plugin-api.h`
- **Purpose:** ABI for exported PPP ops table (`NMPPPOps`) loaded dynamically.
- **Important symbols/config:** function pointers `create/start/stop/stop_cancel`.
- **Dependencies:** `nm-ppp-manager.h` types and NM request/cancellable types.
- **Integration role:** Stable-ish plugin boundary between daemon loader and core PPP implementation module.
- **Risks/study notes:** ABI drift between loader and plugin would fail at symbol/use time; only runtime validated.

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-plugin.ver`
- **Purpose:** Linker version script limiting exported symbols.
- **Important symbols/config:** exports only `ppp_ops`, hides all others (`local: *;`).
- **Dependencies:** linker `--version-script`.
- **Integration role:** Enforces narrow plugin ABI surface.
- **Risks/study notes:** Renaming/removing `ppp_ops` breaks loader immediately.

### `sources/base-system/networkmanager/src/core/ppp/nm-ppp-status.h`
- **Purpose:** Shared PPP status enum aligned with pppd phase constants; PPPoE plugin-name compatibility macro.
- **Important symbols/config:** `NMPPPStatus`, internal states (`INTERN_*`), `NM_PPPOE_PLUGIN_NAME` gated by `NM_PPP_VERSION_2_5_OR_NEWER`.
- **Dependencies:** compile-time PPP version macro from compat layer.
- **Integration role:** Common status language across pppd plugin, manager, and state wrapper.
- **Risks/study notes:** Numeric mapping must stay synchronized with pppd headers; compatibility macro affects runtime plugin argument correctness.

### `sources/base-system/networkmanager/src/core/ppp/nm-pppd-compat.c`
- **Purpose:** Compatibility shim for pppd 2.4 vs 2.5+ API differences.
- **Important symbols/config:** `PPP_VERSION_2_5_OR_NEWER` detection, wrapper getters/setters, hook setters, notifier registration abstraction.
- **Dependencies:** pppd internal headers/symbols, `dlopen/dlsym` for optional IPv6 notifier symbols in older builds.
- **Integration role:** Allows one NM pppd plugin implementation to compile/run across pppd API variants.
- **Risks/study notes:** Uses many global pppd internals; compatibility depends on upstream symbol stability. Dynamic lookup for IPv6 notifiers can silently disable IPv6 notifications if absent.

### `sources/base-system/networkmanager/src/core/ppp/nm-pppd-compat.h`
- **Purpose:** Header contract for compatibility shim APIs and translated structs/enums.
- **Important symbols/config:** max credential sizes, IPCP/IPV6CP option structs, notifier enum, hook/notify function signatures.
- **Dependencies:** glib and network types (`guint64`, `in_addr_t`).
- **Integration role:** Consumed by `nm-pppd-plugin.c` to avoid direct version-specific pppd code.
- **Risks/study notes:** Size constants and struct assumptions must match pppd constraints (guarded in `.c` via static asserts).

### `sources/base-system/networkmanager/src/core/ppp/nm-pppd-plugin.c`
- **Purpose:** pppd-loaded plugin entrypoint (`plugin_init`) that bridges pppd events/auth to NetworkManager over system D-Bus.
- **Important symbols/config:** phase hooks, IP-up/IPv6-up handlers, `NeedSecrets` sync D-Bus call, `SetState/SetIfindex/SetIp4Config/SetIp6Config`.
- **Dependencies:** GLib/GDBus, pppd compat shim, NM D-Bus constants, libc net-if helpers.
- **Integration role:** In-pppd side agent that reports link/config state and fetches credentials from NM.
- **Risks/study notes:**  
  - Uses synchronous D-Bus for secrets and `SetIfindex`; can block pppd path if bus/NM is slow.  
  - Credentials handled as plain strings in-memory and copied into fixed-size buffers (truncated by `g_strlcpy` if oversized).  
  - Relies on `ipparam` carrying NM object path correctly from pppd args.

### `sources/base-system/networkmanager/src/core/ppp/nm-pppd-plugin.h`
- **Purpose:** Shared D-Bus interface and PPP config-key string constants.
- **Important symbols/config:** `NM_DBUS_INTERFACE_PPP`, IPv4/IPv6 config dict keys (`address`, `gateway`, `our-iid`, etc.).
- **Dependencies:** Consumed by both manager and plugin implementations.
- **Integration role:** Defines wire-format key names for `a{sv}` payload exchange.
- **Risks/study notes:** Key-name drift between sender (`nm-pppd-plugin.c`) and receiver (`nm-ppp-manager.c`) would silently drop config fields.

