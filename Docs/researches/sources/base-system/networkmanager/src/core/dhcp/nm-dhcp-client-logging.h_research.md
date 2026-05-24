# Research: sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-client-logging.h

Source group: `group-003963-cbcf50e274e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/dhcp/README.next.md`
- **Purpose:** Design note for evolving `NMDhcpClient` into a higher-level, self-retrying state machine so `NMDevice` owns less DHCP control logic.
- **Important symbols/config:** `nm_dhcp_manager_start_ip[46]()`, `nm_dhcp_client_stop()`, `NM_DHCP_CLIENT_NOTIFY_TYPE_NO_LEASE_TIMEOUT`, `nm_dhcp_client_can_accept()/accept()/decline()`, `needed_prefixes`, `ipv4.dhcp-timeout`, `ipv4.required-timeout`, `may-fail`.
- **Dependencies:** Depends conceptually on `NMDevice` timing/activation policy and backend-specific accept/decline behavior (dhclient/nettools/internal).
- **Integration role:** Sets the target contract for device/DHCP interaction: client retries internally, emits simplified state/timeout notifications, device decides teardown policy.
- **Risks:** Notes semantic ambiguity between “no lease, good” vs “no lease, bad”; keeping retries forever can mask hard failures unless device timeout policy is clear.
- **Study notes:** Treat this as forward-looking intent; compare current `nm-dhcp-client.c` behavior to identify gaps.

## `sources/base-system/networkmanager/src/core/dhcp/meson.build`
- **Purpose:** Builds and installs `nm-dhcp-helper`; optionally enters DHCP test subdir.
- **Important symbols/config:** target `nm-dhcp-helper`, install dir `nm_libexecdir`, `enable_tests`.
- **Dependencies:** `glib_dep`, shared include dirs, linker-script args.
- **Integration role:** Produces helper binary used by external DHCP clients’ scripts to report events back to NetworkManager.
- **Risks:** If helper build/install path mismatches runtime expectation (`nm_dhcp_helper_path`), DHCP script callbacks fail.
- **Study notes:** Cross-check with `nm-dhcp-manager.c` default helper path and packaging overrides.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-client-logging.h`
- **Purpose:** DHCP-client-specific logging macros with domain auto-selection (`DHCP4`/`DHCP6`).
- **Important symbols/config:** `_nm_dhcp_client_get_domain()`, `_NMLOG`, `_NMLOG2`, `_NMLOG_PREFIX_NAME`.
- **Dependencies:** `nm_dhcp_client_get_addr_family()/get_iface()`, NM logging core.
- **Integration role:** Standardizes per-interface/per-family log formatting for all DHCP backend/client code.
- **Risks:** Macro assumes `self` symbol in scope for `_NMLOG`; misuse can compile-break or log with wrong domain.
- **Study notes:** Performance shortcut intentionally pre-checks `LOGD_DHCP`; comments acknowledge possible extra work in false-positive path.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-client.c`
- **Purpose:** Core abstract DHCP client runtime: lease state tracking, notify emission, timers, ACD/DAD coordination, child-process watch, event ingestion.
- **Important symbols/config:**
  - State/notify: `_nm_dhcp_client_notify()`, `NM_DHCP_CLIENT_NOTIFY_TYPE_*`, `l3cd_next/l3cd_curr`.
  - Timers: no-lease timeout, previous-lease timeout, IPv6-only restart timer.
  - Safety checks: IPv4 ACD pipeline (`_acd_check_lease`, reglist grace window), IPv6 LL/DAD wait flow.
  - Process/control: `nm_dhcp_client_start/stop`, `watch_child`, `handle_event`.
- **Dependencies:** `NML3Cfg`/`NML3ConfigData`, platform address state, DHCP option/lease utilities, GLib main loop/signals, D-Bus invocation handling.
- **Integration role:** Central adapter between backend plugins (dhclient/dhcpcd/internal/etc.), L3 config engine, and device activation logic.
- **Risks:**
  - Complex async state machine (ACD + commit + DAD + helper callbacks) is regression-prone.
  - Strong reliance on ordering of signals/idle callbacks.
  - Silent recovery paths may delay surfacing backend failures.
- **Study notes:** Trace end-to-end from `nm_dhcp_client_handle_event()` → `_nm_dhcp_client_notify()` → `l3_cfg_notify_cb()` to understand accepted-vs-pending lease semantics.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-client.h`
- **Purpose:** Public/internal API contract and configuration schema for DHCP client implementations.
- **Important symbols/config:** `NMDhcpClientConfig`, `NMDhcpClientNotifyData`, event/notify enums, `NMDhcpClientClass` virtual methods (`ip4_start`, `ip6_start`, `accept`, `decline`, `stop`).
- **Dependencies:** NM IP settings types, L3 config types, DHCP utility types.
- **Integration role:** Common interface for manager and backend plugins; defines immutable startup config pattern.
- **Risks:** Large config struct with family-specific union fields requires strict caller discipline; wrong field usage can be subtle.
- **Study notes:** Treat `timeout`, `client_id`, hostname flags, and IPv4/IPv6 union members as key behavior drivers when comparing backends.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-dhclient-utils.c`
- **Purpose:** Build merged dhclient config files and handle DUID/client-id escaping/parsing/leasefile persistence.
- **Important symbols/config:** `nm_dhcp_dhclient_create_config()`, `nm_dhcp_dhclient_read_duid()`, `nm_dhcp_dhclient_save_duid()`, request-list merge helpers, MUD URL option writers.
- **Dependencies:** GLib file/string APIs, NM parsing helpers, DHCP hostname/option conventions.
- **Integration role:** Compatibility bridge between NM policy and heterogeneous dhclient config/leasefile formats.
- **Risks:**
  - Parsing legacy free-form config is brittle.
  - Potential parser typo in octal branch of `read_client_id()` (`s[1 + 2]` style indices) merits review.
  - Leasefile rewrite logic may conflict with external tooling expectations.
- **Study notes:** Focus on merge rules: skipped directives, request/also-request reconstruction, and DUID enforcement behavior.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-dhclient-utils.h`
- **Purpose:** Header for dhclient config/DUID utility functions.
- **Important symbols/config:** create-config and DUID escape/unescape/read/save APIs.
- **Dependencies:** DHCP hostname flag enums and GLib `GBytes`.
- **Integration role:** Used by `nm-dhcp-dhclient.c` to externalize config and leasefile handling.
- **Risks:** API assumes caller supplies consistent address family/inputs; no deep type safety.
- **Study notes:** Map each function call site in `nm-dhcp-dhclient.c` to understand lifecycle.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-dhclient.c`
- **Purpose:** `NMDhcpClient` backend using external `dhclient`.
- **Important symbols/config:** factory `_nm_dhcp_client_factory_dhclient`, `dhclient_start()`, per-interface temp config creation, leasefile migration/copy, DUID handling, listener hookup.
- **Dependencies:** `nm-dhcp-listener`, helper script path, dhclient binary, dhclient-utils module.
- **Integration role:** Legacy/deprecated plugin that spawns dhclient and maps helper events into core client state machine.
- **Risks:**
  - External binary behavior variance across distros.
  - Feature gaps vs core config (e.g., DSCP custom value, IPv6-only preferred unsupported).
  - Temp file/pidfile cleanup and upgrade compatibility complexity.
- **Study notes:** Useful for understanding backward-compatibility obligations and why internal plugin is preferred.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-dhcpcd.c`
- **Purpose:** `NMDhcpClient` backend using `dhcpcd` (IPv4-focused).
- **Important symbols/config:** factory `_nm_dhcp_client_factory_dhcpcd`, `ip4_start()`, `stop()` signal behavior (`SIGTERM`/`SIGALRM`).
- **Dependencies:** `nm-dhcp-listener`, external `dhcpcd` binary.
- **Integration role:** Alternative external backend; launches dhcpcd in “no configure” mode so NM owns interface config.
- **Risks:** Tied to dhcpcd version/features (`--noconfigure` expectation); process model quirks (priv-sep/reparenting) complicate lifecycle handling.
- **Study notes:** Compare to dhclient backend to see differing release/termination semantics.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-helper-api.h`
- **Purpose:** Shared constants for helper/server D-Bus interface and method names.
- **Important symbols/config:** server bus/object/interface/method constants; legacy client iface name.
- **Dependencies:** None beyond consumers.
- **Integration role:** Contract between `nm-dhcp-helper` and `nm-dhcp-listener`.
- **Risks:** Constant mismatch breaks event delivery completely.
- **Study notes:** Keep in sync with listener registration and helper call path.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-helper.c`
- **Purpose:** Small executable invoked by DHCP scripts; forwards DHCP environment to NM over private D-Bus socket.
- **Important symbols/config:** `build_signal_parameters()`, `Notify` method call with retry/backoff, fallback legacy `Event` signal, family-specific exit codes.
- **Dependencies:** GLib D-Bus, environment variables from DHCP clients, helper API constants.
- **Integration role:** Critical bridge from external DHCP script execution context to NM daemon.
- **Risks:**
  - Environment-driven input quality/encoding issues.
  - Timing races handled by retries but still possible under load.
  - Exit code influences DHCP client behavior (e.g., decline paths).
- **Study notes:** Understand why values are sent as byte arrays (`ay`) instead of strings.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-listener.c`
- **Purpose:** Singleton private D-Bus listener for DHCP helper notifications; dispatches to interested DHCP client instances.
- **Important symbols/config:** `_nm_dhcp_manager_factories` order, private socket path `NMRUNDIR/private-dhcp`, signal `NM_DHCP_LISTENER_EVENT`, method dispatch `_method_call_handle()`.
- **Dependencies:** `NMDBusManager` private server, helper API constants, core DHCP client event handler.
- **Integration role:** Entry point for all helper-originated DHCP events and backend factory registry host.
- **Risks:**
  - Event drop/unhandled paths if iface/pid matching fails.
  - Factory ordering impacts default backend selection fallback behavior.
- **Study notes:** Factory list here is consumed by manager; keep this file and manager logic mentally paired.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-listener.h`
- **Purpose:** Public declarations/macros for DHCP listener singleton and event signal.
- **Important symbols/config:** `NM_DHCP_LISTENER_EVENT`, `nm_dhcp_listener_get()`.
- **Dependencies:** GObject type system.
- **Integration role:** Allows backend clients to subscribe to helper-originated event stream.
- **Risks:** Minimal; mostly type/symbol contract.
- **Study notes:** Straightforward companion to listener implementation.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-manager.c`
- **Purpose:** DHCP backend selection and client instance creation/start orchestration.
- **Important symbols/config:** `nm_dhcp_manager_start_client()`, `_client_factory_*` helpers, global `nm_dhcp_helper_path`, config key `main.dhcp`.
- **Dependencies:** NM config system, factory table from listener module, client API.
- **Integration role:** Decides runtime backend plugin, validates config, instantiates family-appropriate `NMDhcpClient`, starts it.
- **Risks:**
  - Backend capability mismatch handled by fallback; behavior differences may surprise users.
  - Plugin chosen only at startup; no dynamic reload.
  - Legacy dhclient compatibility introduces ID/DUID complexity.
- **Study notes:** Read with `nm-dhcp-client.h` to understand startup invariants and required config fields.

## `sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-manager.h`
- **Purpose:** Manager API and exported globals for DHCP subsystem.
- **Important symbols/config:** `nm_dhcp_manager_get()`, `nm_dhcp_manager_start_client()`, `nm_dhcp_helper_path`, factories array declaration.
- **Dependencies:** client and config headers.
- **Integration role:** External entry surface for other core components (notably device activation paths).
- **Risks:** `nm_dhcp_helper_path` mutability is useful for tests but can cause runtime inconsistency if misused.
- **Study notes:** Use as index of subsystem entry points before diving into implementation.

