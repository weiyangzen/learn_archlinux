# Research: sources/virtualization-containers/libvirt/src/network/libvirt-routed-out.policy

Source group: `group-029618-c84943345e65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver.c`
- **Purpose:** Main libvirt network driver implementation for bridge-based virtual networking: lifecycle (define/start/stop/destroy), dnsmasq orchestration, firewall reload hooks, port allocation, QoS/bandwidth, metadata, and API wiring.
- **Important symbols/config:**
  - Global state: `static virNetworkDriverState *network_driver`, `networkGetDriver()`.
  - DNS namespace extension: `networkDnsmasqXMLNamespace` (`dnsmasq:options` parse/format).
  - Lifecycle: `networkStateInitialize/Reload/Cleanup`, `networkStartNetwork`, `networkShutdownNetwork`.
  - dnsmasq config/build: `networkDnsmasqConfContents`, `networkStartDhcpDaemon`, `networkRefreshDhcpDaemon`, `networkRestartDhcpDaemon`.
  - Validation: `networkValidate`, bridge name allocator (`networkBridgeNameValidate`, `networkFindUnusedBridgeName`).
  - Port plumbing: `networkAllocatePort`, `networkNotifyPort`, `networkReleasePort`.
  - QoS: `networkCheckBandwidth`, `networkPlugBandwidth*`, `networkUnplugBandwidth`, class ID bitmap.
  - DHCP lease read limit: `VIR_NETWORK_DHCP_LEASE_FILE_SIZE_MAX` (32 MiB).
- **Dependencies:** Heavy use of libvirt internals (`virnetworkobj`, `virdnsmasq`, `virnetdev*`, `virfirewall`, ACL helpers, hooks, JSON, systemd-resolved, pidfiles, buffers, events) plus platform hooks from `bridge_driver_platform.h`.
- **Integration role:** Implements `virNetworkDriver`, `virHypervisorDriver`, `virStateDriver`, then registers via `networkRegister()`. Serves as the operational core used by `virtnetworkd`/libvirtd network module.
- **Risks/hotspots:**
  - Complex state transitions across persistent/live/transient defs and restart recovery.
  - Partial-failure rollback paths (bridge/firewall/dnsmasq/bandwidth) are intricate.
  - Global/shared mutable state (`network_driver`, mutex-protected bridge-name generation).
  - Security-sensitive behavior around DNS/DHCP/firewall hooks and external scripts.
- **Study notes:** Trace end-to-end flows: `networkCreateXMLFlags -> networkStartNetwork -> networkStartNetworkVirtual`; runtime updates in `networkUpdate`; port attach/detach + bandwidth class handling; restart reconciliation in `networkUpdateState`.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver.h`
- **Purpose:** Public header exposing only `networkRegister()`.
- **Important symbols/config:** `int networkRegister(void);`
- **Dependencies:** None beyond consumer including this header.
- **Integration role:** Entry point for registering the bridge network driver.
- **Risks:** Minimal; thin declaration layer.
- **Study notes:** Real API surface is intentionally small; internals are in private headers and C files.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver_bsd.c`
- **Purpose:** FreeBSD/BSD platform implementation for firewall/route-collision hooks used by core driver.
- **Important symbols/config:** `networkPreReloadFirewallRules`, `networkPostReloadFirewallRules` (no-op), `networkCheckRouteCollision` (always 0), `networkAddFirewallRules`, `networkRemoveFirewallRules`.
- **Dependencies:** `network_pf.h` and PF backend (`pfAddFirewallRules`, `pfRemoveFirewallRules`).
- **Integration role:** Selected by platform dispatcher for `__FreeBSD__`.
- **Risks:** Route collision checks are disabled (`return 0`), so collisions are not detected here; firewalld zone requests hard-fail on BSD.
- **Study notes:** Compare behavior parity against Linux implementation; BSD path is intentionally simpler.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver_conf.c`
- **Purpose:** Driver configuration/state object creation and firewall backend selection logic.
- **Important symbols/config:**
  - Config class init: `virNetworkConfigOnceInit`, `VIR_ONCE_GLOBAL_INIT`.
  - Backend probing: `virNetworkLoadDriverConfig()` parses `network.conf` (`firewall_backend`), auto-selects from `FIREWALL_BACKENDS`.
  - Paths setup in `virNetworkDriverConfigNew()` differ for privileged vs unprivileged mode.
  - dnsmasq capability access/refresh: `networkGetDnsmasqCaps`, `networkDnsmasqCapsRefresh`.
- **Dependencies:** `virConf`, `virFindFileInPath`, firewall backend enums/macros (`IPTABLES`, `NFT`, `PFCTL`), object locking/refcounting.
- **Integration role:** Supplies immutable runtime paths/backend choice consumed by `bridge_driver.c`.
- **Risks:** Startup failure if requested backend binary missing; backend choice is host/toolchain dependent.
- **Study notes:** Backend selection precedence and privileged/unprivileged path layout are key for operational debugging.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver_conf.h`
- **Purpose:** Defines core structs shared by bridge driver components.
- **Important symbols/config:**
  - `virNetworkDriverConfig`: config paths + `virFirewallBackend`.
  - `virNetworkDriverState`: global driver state (lock, inhibitor, privileged mode, config, lockFD, networks list, dnsmasq caps, event state, xml options).
  - Accessors: `virNetworkDriverConfigNew/GetConfig`, `networkGetDnsmasqCaps`, `networkDnsmasqCapsRefresh`.
- **Dependencies:** Internal libvirt types (`virnetworkobj`, `virdnsmasq`, `virfirewall`, events, inhibitor).
- **Integration role:** Contract between lifecycle/config/platform code.
- **Risks:** Correct lock/ref semantics are critical to avoid races or stale pointers.
- **Study notes:** Treat comments about lock/ref ownership as invariants when reading call sites.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver_linux.c`
- **Purpose:** Linux-specific firewall and route-collision implementation for bridge driver.
- **Important symbols/config:**
  - Chain init state: `chainInitDone`, `errInitV4/errInitV6`, guarded by `chainInitLock`.
  - Global chain setup: `networkSetupPrivateChains`, backend-specific setup helper.
  - Reload hooks: `networkPreReloadFirewallRules`, `networkPostReloadFirewallRules`.
  - Route collision check via `/proc/net/route`: `networkCheckRouteCollision`.
  - Firewall apply/remove: `networkAddFirewallRules`, `networkRemoveFirewallRules`.
  - firewalld integration for zones/policies (`libvirt`, `libvirt-routed`, `libvirt-routed-out` checks).
- **Dependencies:** iptables/nftables modules, firewalld DBus helpers, virFirewall abstractions.
- **Integration role:** Enforces host networking and packet-filter policy for managed networks on Linux.
- **Risks:** Complex interactions with firewalld backend/zones; route parsing from `/proc` is heuristic and IPv4-centric.
- **Study notes:** Understand fallback behavior when firewall metadata missing (old-style iptables removal path).

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver_nop.c`
- **Purpose:** Stub platform backend when no supported firewall stack/platform backend exists.
- **Important symbols/config:** no-op pre/post reload, no route collision, `networkAddFirewallRules` only accepts `VIR_FIREWALL_BACKEND_NONE`.
- **Dependencies:** minimal internal error helpers/enums.
- **Integration role:** Safe fallback build target for unsupported platforms.
- **Risks:** Any non-`NONE` backend is runtime error; no protection/collision logic.
- **Study notes:** Useful to understand minimal contract required by `bridge_driver.c`.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver_platform.c`
- **Purpose:** Compile-time platform dispatcher selecting Linux/BSD/NOP implementation by including one C file.
- **Important symbols/config:** `#if defined(__linux__) ... #elif defined(__FreeBSD__) ...`.
- **Dependencies:** platform-specific source files.
- **Integration role:** Provides a unified symbol set to core driver.
- **Risks:** Include-based dispatch can hide platform divergence; build flags determine behavior.
- **Study notes:** When tracing symbol definitions, follow this file first.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver_platform.h`
- **Purpose:** Declares platform hook interface used by core driver.
- **Important symbols/config:** declarations for `networkPre/PostReloadFirewallRules`, `networkCheckRouteCollision`, `networkAdd/RemoveFirewallRules`.
- **Dependencies:** `network_conf.h`, `bridge_driver_conf.h`.
- **Integration role:** Boundary between platform-dependent and platform-independent logic.
- **Risks:** Signature drift would break platform modules; this header is the contract.
- **Study notes:** Use as checklist for any new platform backend.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/bridge_driver_priv.h`
- **Purpose:** Private/test-only declarations for bridge driver internals.
- **Important symbols/config:** guarded include macro; exports dnsmasq config builder and validation test helpers (`networkDnsmasqConfContents`, `networkNeedsDnsmasq`, `networkValidateTests`).
- **Dependencies:** `virdnsmasq.h`, `virnetworkobj.h`.
- **Integration role:** Lets tests (and bridge_driver.c) access internal routines without public API exposure.
- **Risks:** Guard must be respected to avoid accidental external coupling.
- **Study notes:** Good entry for unit-testable logic boundaries.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/default.xml.in`
- **Purpose:** Installed default virtual network definition.
- **Important symbols/config:** network `default`, bridge `virbr0`, DHCP range `192.168.122.2-254` on `192.168.122.0/24`.
- **Dependencies:** Installed by Meson into networks config dir; autostart symlink created at install.
- **Integration role:** Out-of-box NAT-style network for libvirt users.
- **Risks:** Assumes `192.168.122.0/24` is unused locally.
- **Study notes:** Pairs with bridge-name and route-collision logic in runtime code.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/leaseshelper.c`
- **Purpose:** Helper executable invoked by dnsmasq `--dhcp-script` to maintain libvirt custom lease JSON files.
- **Important symbols/config:**
  - Actions enum/string map: `add|old|del|init`.
  - Inputs from argv/env: interface, IAID/client ID, hostname, DUID.
  - Lease file path: `${LOCALSTATEDIR}/lib/libvirt/dnsmasq/<iface>.status`.
  - PID lock: `${RUNSTATEDIR}/leaseshelper.pid` to serialize updates.
- **Dependencies:** `virlease` and `virjson` utilities, pidfile and file rewrite helpers.
- **Integration role:** Bridge between dnsmasq events and `networkGetDHCPLeases()` consumption in driver.
- **Risks:** Concurrency/data integrity of lease file; reliance on env vars from dnsmasq; IPv6 edge case when MAC missing.
- **Study notes:** Follow `virLeaseReadCustomLeaseFile` + JSON rewrite behavior for troubleshooting stale/invalid lease data.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/libvirt-routed-in.policy`
- **Purpose:** firewalld policy XML for ingress to routed libvirt zone.
- **Important symbols/config:** target `ACCEPT`, ingress `ANY`, egress `libvirt-routed`.
- **Dependencies:** firewalld policy support and installation path.
- **Integration role:** Supports routed network zone model referenced by Linux backend.
- **Risks:** Policy presence/version mismatch can break routed mode setup.
- **Study notes:** Used together with `libvirt-routed-out.policy` and routed zone.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/libvirt-routed-out.policy`
- **Purpose:** firewalld policy for routed VM traffic from `libvirt-routed` to `ANY`.
- **Important symbols/config:** target `ACCEPT`, ingress `libvirt-routed`, egress `ANY`.
- **Dependencies:** firewalld policy engine.
- **Integration role:** Required for routed forwarding behavior on firewalld-managed hosts.
- **Risks:** Missing policy causes Linux backend zone/policy validation failure path.
- **Study notes:** Explicitly checked in routed-mode zone assignment logic.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/libvirt-routed.zone`
- **Purpose:** firewalld zone definition for routed libvirt networks.
- **Important symbols/config:** zone short name `libvirt-routed`; descriptive intent.
- **Dependencies:** firewalld zone installation.
- **Integration role:** Interface zone assigned for `forward='route'` networks when available.
- **Risks:** Absent zone triggers startup errors in strict validation path.
- **Study notes:** Complements routed policies and Linux `networkAddFirewallRules`.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/libvirt-to-host.policy`
- **Purpose:** firewalld policy restricting VM-to-host traffic while allowing selected services.
- **Important symbols/config:** target `REJECT`; ingress `libvirt-routed` to egress `HOST`; allows icmp, dhcp/dhcpv6, dns, ssh, tftp.
- **Dependencies:** firewalld policy support.
- **Integration role:** Hardens host exposure for routed libvirt zone.
- **Risks:** Service list is security/usability tradeoff; local admins may need adjustments.
- **Study notes:** Important when diagnosing host reachability from guests.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/libvirt.zone`
- **Purpose:** Default firewalld zone for libvirt-managed bridge interfaces.
- **Important symbols/config:** target `ACCEPT`, low-priority reject rule, explicit allowed protocols/services.
- **Dependencies:** firewalld zones.
- **Integration role:** Preferred default zone in Linux backend for most non-open forward modes.
- **Risks:** Zone missing/misinstalled is treated as configuration error.
- **Study notes:** Understand this zone before debugging guest-host filtering behavior.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/libvirtd_network.aug`
- **Purpose:** Augeas lens for `/etc/libvirt/network.conf`.
- **Important symbols/config:** parses `firewall_backend` string entry, comments, empty lines, generic scalar/array helpers.
- **Dependencies:** Augeas transform framework (`Util.stdexcl`).
- **Integration role:** Enables structured config editing/testing.
- **Risks:** Lens/schema drift if config keys evolve.
- **Study notes:** Current effective key surface is intentionally small (`firewall_backend`).

---

### FILE: `sources/virtualization-containers/libvirt/src/network/meson.build`
- **Purpose:** Build/install wiring for network driver, helper binary, configs, daemon module, and firewalld assets.
- **Important symbols/config:**
  - Core sources include bridge driver + firewall backend implementations.
  - FreeBSD adds `network_pf.c`.
  - Builds `virt_driver_network_impl` static lib, `virtnetworkd` daemon module, `libvirt_leaseshelper`.
  - Config generation from `network.conf.in`.
  - Installs default network XML and autostart symlink.
  - Conditionally installs firewalld zone/policy files (`WITH_FIREWALLD_ZONE`).
- **Dependencies:** Meson options/features (`WITH_NETWORK`, firewall backend priority list).
- **Integration role:** Defines what ships, where, and under which feature gates.
- **Risks:** Feature-flag mismatches can produce runtime missing assets/backends.
- **Study notes:** Check generated `network.conf` and install dirs when reproducing environment-specific bugs.

---

### FILE: `sources/virtualization-containers/libvirt/src/network/network.conf.in`
- **Purpose:** Template for network driver config documentation/defaults.
- **Important symbols/config:** `firewall_backend` option and backend auto-priority list placeholders (`@FIREWALL_BACKEND_PRIORITY@`, `@FIREWALL_BACKEND@`).
- **Dependencies:** Meson substitution and runtime parser in `bridge_driver_conf.c`.
- **Integration role:** User-facing control over firewall backend selection.
- **Risks:** Explicitly forcing unavailable backend causes driver startup failure.
- **Study notes:** Behavior on backend switch is restart-time migration of firewall rules, not live immediate flip.

