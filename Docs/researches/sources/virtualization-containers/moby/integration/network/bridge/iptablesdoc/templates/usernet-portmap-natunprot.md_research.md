# Research: sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/usernet-portmap-natunprot.md

Source group: `group-032734-5315c0043020`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/new-daemon.md`
- **Purpose:** Baseline template for iptables state right after daemon startup, before extra user networks/services.
- **Important symbols/config:** Go template slots `LFilter4/SFilter4/LNat4/SNat4`; chains `DOCKER-USER`, `DOCKER-FORWARD`, `DOCKER-CT`, `DOCKER-INTERNAL`, `DOCKER-BRIDGE`, `DOCKER`; FORWARD policy behavior tied to IPv4/IPv6 forwarding sysctls.
- **Dependencies:** libnetwork setup paths referenced via `setupUserChain`, `setupIPChains`, `setupNonInternalNetworkRules`, `setDefaultForwardRule`, `setupIPv4Forwarding`, `setupIPv6Forwarding`.
- **Integration role:** Acts as the “root” mental model for later templates; explains startup-installed rules vs per-network/per-port rules added later.
- **Risks:** Readers may wrongly trust FORWARD default policy; doc clarifies Docker’s own DROP rule in `DOCKER` is the real guard for unpublished ports.
- **Study notes:** Rule ordering is central: user hook first (`DOCKER-USER`), Docker routing stages second, per-port accepts before per-network default DROP.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/swarm-portmap.md`
- **Purpose:** Documents iptables deltas for a swarm service with a published port.
- **Important symbols/config:** Adds `DOCKER-INGRESS`; mentions `docker_gwbridge` and ingress path priority (`DOCKER-INGRESS` jump first in `DOCKER-FORWARD`).
- **Dependencies:** Same rendered tables (`LFilter4/SFilter4/LNat4/SNat4`) plus swarm networking behavior.
- **Integration role:** Extends bridge-only model with swarm ingress path, showing how service publishing differs from standalone container mapping.
- **Risks:** Ingress chain precedence can surprise operators expecting normal bridge chain order.
- **Study notes:** Compare this directly against `usernet-portmap.md` to isolate swarm-specific behavior.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/usernet-internal.md`
- **Purpose:** Shows `--internal` user-defined bridge behavior, with/without ICC.
- **Important symbols/config:** No outbound ACCEPT in `DOCKER-FORWARD`; no `DOCKER` per-port rules; `DOCKER-INTERNAL` has subnet-boundary DROP rules; ICC changes bridge self-traffic rule ACCEPT vs DROP.
- **Dependencies:** Cross-reference to `usernet-portmap.md` as external-access baseline.
- **Integration role:** Captures isolation model for internal networks and where enforcement happens (forward/internal chains, not port-mapping flow).
- **Risks:** Potential reader confusion from naming/option mismatch (`bridgeNoICC` example text vs `enable_icc=true`) and probable `bridgeINC` typo in prose.
- **Study notes:** Internal mode enforcement is symmetric on ingress/egress subnet checks, not just “no NAT”.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/usernet-portmap-lo.md`
- **Purpose:** Documents loopback-bound published port behavior on a user-defined bridge.
- **Important symbols/config:** Filter+nat same as normal nat mode; extra raw table (`LRaw4/SRaw4`) rule from `filterPortMappedOnLoopback` drops remote traffic to loopback-mapped host port.
- **Dependencies:** Inherits baseline from `usernet-portmap.md`; function reference for loopback-specific filtering.
- **Integration role:** Clarifies that loopback exposure control is implemented in raw/PREROUTING, not by changing regular portmap NAT/filter structure.
- **Risks:** Easy to miss raw-table enforcement if only inspecting filter/nat dumps.
- **Study notes:** This is a targeted hardening delta, not a full networking-mode variant.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/usernet-portmap-natunprot.md`
- **Purpose:** Explains `gateway_mode_ipv4=nat-unprotected` with published port.
- **Important symbols/config:** `DOCKER` default changes from DROP to ACCEPT (`setDefaultForwardRule`); no per-port ACCEPT rule needed (`setPerPortIptables`); nat table unchanged vs nat mode.
- **Dependencies:** Depends on nat-mode comparison (`usernet-portmap.md`) and bridge driver code paths.
- **Integration role:** Defines relaxed filtering variant where published-port gating is not the primary control path.
- **Risks:** Security posture is weaker; default ACCEPT means broader reachability if host/network policy is permissive.
- **Study notes:** Proxy behavior nuance matters: per-port filter rule may disappear even though userland proxy can still run when enabled.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/usernet-portmap-noicc.md`
- **Purpose:** Shows port-mapped user bridge with inter-container communication disabled.
- **Important symbols/config:** `enable_icc=false`; `DOCKER-FORWARD` replaces simple outbound accept with `setIcc` self-bridge DROP plus separate outbound ACCEPT.
- **Dependencies:** Comparison target is `usernet-portmap.md` (ICC=true/default behavior).
- **Integration role:** Isolates ICC impact while keeping normal port mapping/NAT pipeline.
- **Risks:** Rule-order dependence can cause misreads during troubleshooting if only one of rules 6/7 is noticed.
- **Study notes:** ICC controls east-west on the same bridge; north-south published-port behavior remains present.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/usernet-portmap-noproxy.md`
- **Purpose:** Documents port mapping with `dockerd --userland-proxy=false`.
- **Important symbols/config:** Filter unchanged; nat changes include OUTPUT jump behavior for loopback, extra MASQUERADE rules (hairpin/local source), and DNAT rule without destination-bridge match.
- **Dependencies:** References `ProgramChain`, `setupIPTablesInternal`, `setPerPortNAT`; compares to `usernet-portmap.md`.
- **Integration role:** Captures kernel-NAT-only path when userland proxy is off.
- **Risks:** Hairpin/local-path handling is subtle; unexpected host-loopback reachability patterns are common debugging traps.
- **Study notes:** Same filter with different nat is a key diagnostic pattern for proxy-vs-no-proxy mode.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/usernet-portmap-routed.md`
- **Purpose:** Documents `gateway_mode_ipv4=routed` behavior with a published port.
- **Important symbols/config:** Adds per-network ICMP allow in `DOCKER` (`setICMP`, all ICMP types); nat skips MASQUERADE and DNAT port-mapping path; proxy not started.
- **Dependencies:** Compares against nat mode (`usernet-portmap.md`), plus RFC 4890 rationale note.
- **Integration role:** Represents non-NAT routing model where reachability depends on external routing rather than host NAT translation.
- **Risks:** Allowing all ICMP and removing NAT assumptions can surprise security/network teams; requires correct upstream routing.
- **Study notes:** Distinguish “published port” intent from actual NAT implementation; in routed mode, publish semantics differ materially.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/templates/usernet-portmap.md`
- **Purpose:** Canonical template for user-defined bridge + published port in nat mode.
- **Important symbols/config:** `DOCKER-FORWARD` outgoing rule appended; per-network rules in `DOCKER-CT` and `DOCKER-FORWARD`; per-port ACCEPT inserted at `DOCKER` chain head (`setPerPortForwarding`) before per-network default DROP (`setDefaultForwardRule`); includes raw-table direct-access drop via `filterDirectAccess`.
- **Dependencies:** Core bridge driver setup plus runtime container port publishing path.
- **Integration role:** Primary reference scenario used by many other templates as “nat mode baseline”.
- **Risks:** Chain insertion/append semantics are easy to misinterpret; troubleshooting must account for creation order of multiple bridges.
- **Study notes:** This file is the best anchor for comparing `noicc`, `noproxy`, `nat-unprotected`, `routed`, and loopback variants.

