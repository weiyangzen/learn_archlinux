# Research: sources/base-system/iwd/wired/net.connman.ead.service

Source group: `group-003473-0a508e4a993f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/wired/dbus.c`
- **Purpose:** Owns daemon lifecycle around ELL main loop + D-Bus connection, including startup readiness, name acquisition, disconnect handling, and signal-driven shutdown.
- **Important symbols/config:** Global `dbus`; `dbus_app_run()` entrypoint; `dbus_shutdown()` guarded by static `terminated`; `request_name_callback()` acquires service name and enables ObjectManager at `/`; `dbus_app_shutdown_complete()` ends main loop.
- **Dependencies:** ELL (`l_main_*`, `l_dbus_*`, logging), POSIX signals.
- **Integration role:** Used by `main.c` via `dbus_app` callbacks (`ready`, `shutdown`) to sequence module/device init and teardown.
- **Risks:** Singleton/global state (non-reentrant); static `terminated` persists for process lifetime; if `l_main_init()` succeeds but D-Bus init fails, teardown path is minimal; ObjectManager registration failure is non-fatal (reduced introspection consistency).

### `sources/base-system/iwd/wired/dbus.h`
- **Purpose:** Public D-Bus app wrapper API for ead.
- **Important symbols/config:** `EAD_BASE_PATH` (`/net/connman/ead`), `struct dbus_app` (`bus`, `name`, `ready`, `shutdown`), `dbus_app_run()`, `dbus_app_get()`.
- **Dependencies:** Forward declarations from ELL D-Bus types.
- **Integration role:** Shared contract between daemon core (`main.c`) and D-Bus/device modules (`ethdev.c`).
- **Risks:** Minimal API surface; assumes one global app instance.

### `sources/base-system/iwd/wired/ead-dbus.conf`
- **Purpose:** System bus policy file granting controlled access to `net.connman.ead`.
- **Important symbols/config:** Root can own/send; `wheel` and `netdev` can send to destination; default policy explicitly denies send to `net.connman.ead`.
- **Dependencies:** D-Bus system bus policy mechanism.
- **Integration role:** Required deployment-time permission model for method/property access.
- **Risks:** Group-based access (`wheel`, `netdev`) may be broad depending on host user/group practices.

### `sources/base-system/iwd/wired/ead.rst`
- **Purpose:** Manpage source for `ead(8)`.
- **Important symbols/config:** Documents daemon intent and basic CLI (`--version`, `--help`).
- **Dependencies:** Documentation toolchain (reStructuredText/man build).
- **Integration role:** Operator-facing docs linked by systemd unit.
- **Risks:** Very minimal; does not document interface filters, debug behavior, or credential file expectations.

### `sources/base-system/iwd/wired/ead.service.in`
- **Purpose:** systemd unit template for daemon runtime.
- **Important symbols/config:** `Type=dbus`, `BusName=net.connman.ead`, `ExecStart=@libexecdir@/ead`; hardening (`NoNewPrivileges`, `ProtectSystem=strict`, etc.); capabilities `CAP_NET_ADMIN CAP_NET_RAW`; `StateDirectory=ead`.
- **Dependencies:** systemd, D-Bus activation semantics.
- **Integration role:** Primary service manager definition; ties daemon lifetime to bus-name ownership.
- **Risks:** Tight hardening can break behavior if future features need broader FS/device access; capability set is security-sensitive.

### `sources/base-system/iwd/wired/ethdev.c`
- **Purpose:** Core wired-auth engine: tracks Ethernet links, exposes adapter objects on D-Bus, runs EAPoL over PF_PACKET, and drives EAP sessions.
- **Important symbols/config:**  
  - D-Bus: `ADAPTER_INTERFACE` (`net.connman.ead.Adapter`), object path base `EAD_BASE_PATH "/adapter"`, properties (`Name`, `Address`, `Active`, `Connected`, `Authenticated`).  
  - Runtime structs: `ethdev` (per-interface state), `eapol` (per-peer EAP state).  
  - Networking: RTNL subscription (`RTNLGRP_LINK`), PF_PACKET socket + BPF filter for EtherType `0x888e`, multicast PAE group `01:80:c2:00:00:03`, `eapol_start` frame.  
  - Filtering: interface whitelist/blacklist via `fnmatch`.
- **Dependencies:** ELL (dbus/netlink/io/queue/settings), Linux rtnetlink + packet socket APIs, internal `src/eap.h`, `wired/network.h`, `wired/dbus.h`.
- **Integration role:** Initialized from `main.c` after modules; depends on `network_lookup_security("default")` for EAP settings; emits live D-Bus adapter state.
- **Risks:**  
  - Uses `"default"` network profile hardcoded for EAP creds (limited per-interface/per-network flexibility).  
  - Session map keyed by source MAC may allow growth under adversarial traffic.  
  - `strcpy(dev->ifname, ifname)` and `sprintf` patterns rely on kernel-format assumptions (not length-checked here).  
  - `read_devtype_from_uevent()` logic skips interfaces with any `DEVTYPE`, which may exclude some expected devices depending on sysfs conventions.  
  - Membership/open/close error paths can leave partial visibility (device skipped if multicast join fails).
- **Study notes:** Control flow is event-driven: RTNL link changes create/remove devices; `lower_up` transition triggers EAPOL-Start or session flush; EAP completion toggles `Authenticated` D-Bus property.

### `sources/base-system/iwd/wired/ethdev.h`
- **Purpose:** Public init/exit surface for Ethernet device subsystem.
- **Important symbols/config:** `ethdev_init(whitelist, blacklist)`, `ethdev_exit()`.
- **Dependencies:** None beyond common headers.
- **Integration role:** Called from daemon startup/shutdown callbacks.
- **Risks:** No exposed status/error detail beyond boolean init result.

### `sources/base-system/iwd/wired/main.c`
- **Purpose:** Daemon entrypoint, CLI parsing, logging/debug setup, and orchestration of D-Bus lifecycle callbacks.
- **Important symbols/config:** `main_opts` (`interfaces`, `nointerfaces`), `dbus_ready()` (`iwd_modules_init` then `ethdev_init`), `dbus_shutdown()` (`ethdev_exit`, `iwd_modules_exit`), `dbus_app` config (`L_DBUS_SYSTEM_BUS`, name `net.connman.ead`).
- **Dependencies:** ELL logging/debug + D-Bus wrapper, module framework, EAP module linkage, ethdev/network subsystems.
- **Integration role:** Wires together modules and device subsystem under `dbus_app_run()`.
- **Risks:** `ethdev_init()` return value is ignored in `dbus_ready()`; daemon may continue even if device subsystem failed.

### `sources/base-system/iwd/wired/net.connman.ead.service`
- **Purpose:** D-Bus service activation descriptor.
- **Important symbols/config:** `Name=net.connman.ead`, `SystemdService=ead.service`, `Exec=/bin/false` to force systemd-managed activation.
- **Dependencies:** D-Bus daemon + systemd integration.
- **Integration role:** Bridges bus activation request to the systemd unit.
- **Risks:** Misalignment with installed unit name/path would break activation.

### `sources/base-system/iwd/wired/network.c`
- **Purpose:** Manages available wired credential profiles from storage (`*.8021x`) and provides settings lookup.
- **Important symbols/config:** `STORAGEFILE_SUFFIX ".8021x"`; storage root from `STATE_DIRECTORY` or `WIRED_STORAGEDIR`; directory watch callbacks for create/remove/modify; `network_lookup_security()` loads settings file each call.
- **Dependencies:** ELL settings/queue/dir-watch/string utilities, POSIX dir/stat, module framework macros (`IWD_MODULE`, depends on `eap`).
- **Integration role:** Loaded as module during startup; consumed by `ethdev.c` to fetch EAP settings.
- **Risks:**  
  - In-memory `network_list` is mostly bookkeeping; lookup path for auth does not require presence in list.  
  - `network_reload()` currently no-op beyond existence check.  
  - Only first path from colon-separated `STATE_DIRECTORY` is used.  
  - Uses `dirent->d_type` filtering, which may be unreliable on some filesystems.
- **Study notes:** Actual credential parse happens lazily in `network_lookup_security`; watch/list logic appears preparatory for richer management but currently lightweight.

### `sources/base-system/iwd/wired/network.h`
- **Purpose:** Exposes security settings lookup API.
- **Important symbols/config:** `network_lookup_security(const char *network)`.
- **Dependencies:** Forward declaration of `struct l_settings`.
- **Integration role:** Called by EAP session setup in `ethdev.c`.
- **Risks:** Caller must handle `NULL` on missing/invalid settings; no richer error reason is surfaced.

