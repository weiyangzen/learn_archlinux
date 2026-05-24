# Research: sources/virtualization-containers/libvirt/src/network/virtnetworkd.service.extra.in

Source group: `group-029619-3c1119745404`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/network/network_iptables.c`

- Purpose: Legacy/compat firewall backend for libvirt virtual networks using `iptables`/`ip6tables`; creates private chains, installs per-network rules, and can generate rollback commands.
- Important symbols/config:
  - Chain names: `LIBVIRT_INP`, `LIBVIRT_OUT`, `LIBVIRT_FWI`, `LIBVIRT_FWO`, `LIBVIRT_FWX`, `LIBVIRT_PRT`.
  - `iptablesSetupPrivateChains()` ensures chain existence and parent jump links in `filter`, `nat`, `mangle`.
  - Top-level APIs: `iptablesAddFirewallRules()`, `iptablesRemoveFirewallRules()`.
  - Rule builders for forward allow/reject/cross, NAT masquerade/SNAT, non-masquerade exemptions, DHCP checksum fix (`CHECKSUM --checksum-fill` in `mangle`).
- Dependencies:
  - `virfirewall` transaction engine (`virFirewallAddCmd*`, rollback/new-from-rollback).
  - `network_conf` objects (`virNetworkDef`, `virNetworkIPDef`, forward mode, NAT port/address ranges).
  - `virfirewalld` sync (`virFirewallDSynchronize`) to avoid firewalld race.
- Integration role:
  - Used by network driver when firewall backend is iptables.
  - Encodes forward-mode semantics (`NAT`, `ROUTE`, IPv6 NAT toggle via `def->forward.natIPv6`).
  - Maintains rule ordering intentionally (insert reverse order to achieve desired NAT precedence).
- Risks:
  - Rule ordering is correctness-critical (especially masquerade and exemptions).
  - Mutates `def->forward.port` defaults (`1024-65535`) in-place when zeroed.
  - `iptablesRemoveFirewallRules()` is compatibility cleanup for “pre-10.4.0 style” rules; newer flows should prefer stored rollback (`fwRemoval`).
  - Backend-specific features may vary (checksum target support; errors are partially tolerated in checksum transaction).
- Study notes:
  - Compare with nftables backend for one-to-one policy mapping.
  - Track where `fwRemoval` is serialized/restored (`NetworkObj::fwRemoval` mention in comments).

## `sources/virtualization-containers/libvirt/src/network/network_iptables.h`

- Purpose: Public interface for iptables network firewall helper.
- Important symbols/config:
  - `iptablesAddFirewallRules(virNetworkDef*, virFirewall **fwRemoval)`
  - `iptablesRemoveFirewallRules(virNetworkDef*)`
  - `iptablesSetupPrivateChains(virFirewallLayer)`
- Dependencies: `virfirewall.h`, `network_conf.h`.
- Integration role: Called by network driver/backend selection layer.
- Risks: API implies dual removal strategy (direct remove vs rollback object); callers must use consistently.
- Study notes: Find caller dispatch logic to see when this header is active versus nftables/pf.

## `sources/virtualization-containers/libvirt/src/network/network_nftables.c`

- Purpose: nftables backend implementing equivalent virtual-network firewall policy with libvirt-private nft table/chains.
- Important symbols/config:
  - Private table: `libvirt_network` (`VIR_NFTABLES_PRIVATE_TABLE`) to avoid iptables-compat table conflicts.
  - Chains: `forward`, `guest_input`, `guest_output`, `guest_cross`, `guest_nat`.
  - `nftablesSetupPrivateChains()` parses `nft list table ...` output and adds missing table/chains/jumps.
  - Top-level API: `nftablesAddFirewallRules()`; includes TC checksum workaround (`nftablesAddUdpChecksumFixWithTC()`).
  - `VIR_NFTABLES_INCLUDE_HOST_RULES` gated code keeps input/output examples mostly disabled.
- Dependencies:
  - `virfirewall` with backend `VIR_FIREWALL_BACKEND_NFTABLES`.
  - `vircommand`/TC layer through firewall abstraction and `virNetDevBandWidthAddTxFilterParentQdisc`.
  - `network_conf` definitions for per-IP and forward-mode decisions.
- Integration role:
  - Modern backend paralleling iptables logic: general forward guards, NAT/routing rules, multicast/broadcast exemptions, port-range NAT hardening.
  - Uses rollback transactions for deferred removal via `fwRemoval`.
- Risks:
  - Parsing CLI output in `nftablesPrivateChainCreate()` is format-sensitive.
  - Same in-place port-range default mutation as iptables path.
  - TC checksum fix is Linux/network-stack specific; operational dependency beyond nft itself.
  - In provided snippet there is no explicit `nftablesRemoveFirewallRules()` API; lifecycle appears rollback-driven.
- Study notes:
  - Verify where/if explicit removal exists elsewhere or intentionally omitted.
  - Audit behavioral parity against iptables backend (especially IPv6 NAT decision branches).

## `sources/virtualization-containers/libvirt/src/network/network_nftables.h`

- Purpose: Public interface for nftables helper.
- Important symbols/config:
  - `nftablesAddFirewallRules(virNetworkDef*, virFirewall **fwRemoval)`
  - `nftablesSetupPrivateChains(virFirewallLayer)`
- Dependencies: `virfirewall.h`, `network_conf.h`.
- Integration role: Entry points for backend selection when firewall backend is nftables.
- Risks: No direct remove API in header, so callers must persist/use rollback state correctly.
- Study notes: Trace backend dispatcher and status XML handling for `fwRemoval`.

## `sources/virtualization-containers/libvirt/src/network/network_pf.c`

- Purpose: FreeBSD `pf` backend for libvirt virtual network firewalling (newer codepath, 2025 copyright).
- Important symbols/config:
  - Anchor model: per-network anchor `libvirt/$network_name`; assumes root `nat-anchor "libvirt*"` and `anchor "libvirt*"` already in `/etc/pf.conf`.
  - `findDefaultRouteInterface()` discovers default egress interface via `sysctl` route dump when forward iface unset.
  - Main APIs: `pfAddFirewallRules()`, `pfRemoveFirewallRules()`.
  - NAT rule generation via `pfAddNatFirewallRules()`; uses `<natdst>` table exclusions for local multicast/broadcast and same-subnet traffic.
- Dependencies:
  - FreeBSD headers (`net/route.h`, `net/if_dl.h`, etc.) and `pfctl` command (`PFCTL` macro).
  - libvirt command helpers (`virCommand*`), network defs, socket formatting helpers.
- Integration role:
  - Backend alternative to iptables/nftables on pf-capable systems.
  - Writes full anchor rule set via `pfctl -a libvirt/<name> -f -`; flushes anchor first (`-F all`) best-effort.
- Risks:
  - IPv4-only NAT support; IPv6 NAT explicitly unsupported.
  - Routing mode is stubbed (`TODO: routing rules`) but function returns success currently.
  - Requires host pf base config anchors; misconfiguration outside libvirt breaks behavior.
  - Port-range default mutation similar to other backends.
- Study notes:
  - Validate `PFCTL` definition/source and platform gating in build files.
  - Confirm how libvirt reports/handles partial pf feature coverage (route mode TODO).

## `sources/virtualization-containers/libvirt/src/network/network_pf.h`

- Purpose: Public interface for pf backend helper.
- Important symbols/config:
  - `pfAddFirewallRules(virNetworkDef*)`
  - `pfRemoveFirewallRules(virNetworkDef*)`
- Dependencies: `network_conf.h`.
- Integration role: Called when firewall backend selection chooses PF.
- Risks: API shape differs from iptables/nftables (no `fwRemoval` object), implying immediate imperative removal only.
- Study notes: Check backend abstraction layer for this API asymmetry handling.

## `sources/virtualization-containers/libvirt/src/network/test_libvirtd_network.aug.in`

- Purpose: Augeas test fixture template for `libvirtd_network` lens/config parsing.
- Important symbols/config:
  - Injected placeholders: `@CONFIG@`, `@FIREWALL_BACKEND@`.
  - Test asserts parsed node: `{ "firewall_backend" = "@FIREWALL_BACKEND@" }`.
- Dependencies: Augeas test harness and `Libvirtd_network.lns`.
- Integration role: Build-time/config-test validation of network daemon config parsing.
- Risks: Template substitution errors can cause false negatives/positives in parser tests.
- Study notes: Cross-check lens supports newer backend values (`iptables`, `nftables`, `pf`).

## `sources/virtualization-containers/libvirt/src/network/virtnetworkd.init.in`

- Purpose: OpenRC init script template for `virtnetworkd`.
- Important symbols/config:
  - Command: `@sbindir@/virtnetworkd -d ${VIRTNETWORKD_OPTS}`.
  - PID file: `@runstatedir@/virtnetworkd.pid`.
  - `reload()` sends `SIGHUP` for re-exec/reload behavior.
  - Dependencies: `ceph`, `dbus`, `iscsid`, `virtlockd`; starts after `nfs`/`nfsmount`.
- Dependencies: OpenRC `openrc-run`, `start-stop-daemon`, Meson placeholder substitution.
- Integration role: Service management on OpenRC-based hosts.
- Risks:
  - Variable naming inconsistency: `VIRTNETWORKD_TIMEOUT` assigned but `retry` uses `VIRTNETWORKD_TERMTIMEOUT`.
  - `reload()` does not check command exit explicitly beyond OpenRC defaults.
- Study notes: Verify with other libvirt daemon init templates for consistency of timeout variable usage.

## `sources/virtualization-containers/libvirt/src/network/virtnetworkd.service.extra.in`

- Purpose: Systemd fragment merged into base unit.
- Important symbols/config:
  - `[Service] KillMode=process`
- Dependencies: Meson unit-fragment merge pipeline.
- Integration role: Ensures service stop semantics only kill main process, not full cgroup by default.
- Risks: `KillMode=process` can leave child processes alive if daemon mismanages process tree.
- Study notes: Check rationale against libvirt daemon architecture and other daemon units.

## `sources/virtualization-containers/libvirt/src/network/virtnetworkd.socket.extra.in`

- Purpose: Placeholder systemd socket fragment (currently empty except merge comments).
- Important symbols/config: No active directives.
- Dependencies: Meson merge mechanism.
- Integration role: Reserved extension point for socket unit customization.
- Risks: None from current contents; future additions must align with base socket template.
- Study notes: Locate base `virtnetworkd.socket` template to understand effective runtime socket config.

