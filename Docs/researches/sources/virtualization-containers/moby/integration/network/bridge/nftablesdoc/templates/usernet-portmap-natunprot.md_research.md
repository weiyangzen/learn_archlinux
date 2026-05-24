# Research: sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/usernet-portmap-natunprot.md

Source group: `group-032737-4ea703737bd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/new-daemon.md`
- **Purpose:** Documents baseline nftables state when `dockerd` starts and creates default bridge (`docker0`) rules.
- **Important symbols/config:** `ip docker-bridges`, `ip6 docker-bridges`, base chains `filter-FORWARD` and `nat-POSTROUTING`, per-network chains like `filter-forward-in__docker0`, verdict maps keyed by interface names, forwarding sysctls for IPv4/IPv6.
- **Dependencies:** Go-template inserts (`{{index . "Ruleset4"}}`, per-chain snippets); behavior depends on kernel forwarding sysctls and conntrack.
- **Integration role:** Serves as the baseline scenario that other templates (“portmap”, “internal”, routed/nat variants) implicitly diff against.
- **Risks:** Policy behavior depends on daemon-managed sysctls; misunderstanding base-chain `accept` vs later chain drops can cause wrong security assumptions.
- **Study notes:** Track packet path as: base chain → verdict map jump → per-network chain verdict; note distinction between “accepted in this base chain” and global packet fate.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/swarm-portmap.md`
- **Purpose:** Placeholder for Swarm published-port nftables docs.
- **Important symbols/config:** `docker service create -p 8080:80 busybox top`; explicit TODO says rules not migrated from iptables.
- **Dependencies:** Swarm networking behavior and future nftables migration work.
- **Integration role:** Marks known documentation gap in the template set.
- **Risks:** Readers may assume coverage exists; currently no nftables rule details for Swarm.
- **Study notes:** Treat as incomplete; cross-check Swarm behavior in iptables-era docs/code until migration lands.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/usernet-internal.md`
- **Purpose:** Explains rule differences for `--internal` user-defined bridge networks, with ICC on/off comparison.
- **Important symbols/config:** `--internal`, bridge names `bridgeICC` / `bridgeNoICC`, `filter-forward-in__*` drop external-origin traffic, `nat-postrouting-out__*` has no masquerade.
- **Dependencies:** References baseline `[0]: usernet-portmap.md`; template inserts full table and selected chains.
- **Integration role:** Captures “internal network” constraints relative to external-access baseline.
- **Risks:** Security semantics hinge on ICC and internal mode; command snippet text may be internally inconsistent (NoICC section should be verified against `enable_icc` value shown).
- **Study notes:** Focus on two deltas only: ingress filtering tightens; egress NAT removal confirms no external routing intent.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/usernet-portmap-lo.md`
- **Purpose:** Documents loopback-bound published port behavior on user-defined bridge.
- **Important symbols/config:** `-p 127.0.0.1:8080:80`; extra `raw-PREROUTING` rule drops remote traffic to loopback-mapped host port.
- **Dependencies:** Baseline link `[0]: usernet-portmap.md`; template chain dump for `raw-PREROUTING`.
- **Integration role:** Special-case hardening variant of normal port publishing.
- **Risks:** Easy to miss that loopback binding introduces explicit anti-remote filter logic beyond normal DNAT rules.
- **Study notes:** Compare only `raw-PREROUTING` against baseline; that is the key behavioral difference.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/usernet-portmap-natunprot.md`
- **Purpose:** Describes `gateway_mode_ipv4=nat-unprotected` with published port.
- **Important symbols/config:** Network option `com.docker.network.bridge.gateway_mode_ipv4=nat-unprotected`; `filter-forward-in__bridge1` accepts any port; no `DROP DIRECT ACCESS` in `raw-PREROUTING`; DNAT/masquerade still present.
- **Dependencies:** Baseline `[1]: usernet-portmap.md`; behavior also mentions userland proxy state.
- **Integration role:** Shows relaxed filtering variant while keeping NAT translation machinery.
- **Risks:** Explicitly increases exposure (direct external access); broad accept rule can surprise operators expecting per-port restriction.
- **Study notes:** Separate concerns: access control is relaxed, but address translation still occurs.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/usernet-portmap-noicc.md`
- **Purpose:** Port publishing on user-defined bridge with ICC disabled.
- **Important symbols/config:** `com.docker.network.bridge.enable_icc=false`; in `filter-forward-in__bridge1`, same-network-origin packets are dropped instead of accepted.
- **Dependencies:** Baseline `[0]: usernet-portmap.md`; template focuses on one chain delta.
- **Integration role:** Isolates ICC toggle effect without changing broader portmap/NAT model.
- **Risks:** East-west container traffic may break unexpectedly if users only validate north-south published-port access.
- **Study notes:** Minimal diff template; verify intra-network traffic expectations first.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/usernet-portmap-noproxy.md`
- **Purpose:** Published-port behavior when daemon runs with `--userland-proxy=false`.
- **Important symbols/config:** `dockerd --userland-proxy=false`; `nat-OUTPUT` jump includes loopback cases; `nat-prerouting-and-output` DNAT rule broader in source scope; extra `nat-postrouting-in__*` masquerade for local/self-hairpin flows.
- **Dependencies:** Baseline `[0]: usernet-portmap.md`; relies on nftables-only handling normally covered by userland proxy.
- **Integration role:** Documents kernel-rule compensations when proxy process is absent.
- **Risks:** Hairpin/loopback behavior is subtle; incorrect assumptions can produce connectivity regressions across networks.
- **Study notes:** Read this as “proxy removal shifts complexity into NAT chains,” especially OUTPUT and postrouting-in rules.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/usernet-portmap-routed.md`
- **Purpose:** Published port on `gateway_mode_ipv4=routed` network.
- **Important symbols/config:** `com.docker.network.bridge.gateway_mode_ipv4=routed`; no `DROP DIRECT ACCESS` in `raw-PREROUTING`; `filter-forward-in__bridge1` allows ICMP; no masquerade in relevant NAT chains; proxy not started.
- **Dependencies:** Baseline `[1]: usernet-portmap.md`; chain excerpts for raw/filter/nat deltas.
- **Integration role:** Contrasts routed mode against default NAT mode.
- **Risks:** Direct reachability increases external exposure; missing masquerade changes return-path expectations in upstream routing.
- **Study notes:** Key mental model: routed mode prioritizes routability over host-NAT isolation.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/templates/usernet-portmap.md`
- **Purpose:** Canonical “user-defined bridge + published port” scenario; primary comparison baseline for many variant templates.
- **Important symbols/config:** `docker network create ... bridge1`, `docker run ... -p 8080:80`; `filter-forward-in__bridge1` per-port open rule; `raw-PREROUTING` direct-access drop for default `nat` gateway mode; `nat-prerouting-and-output` DNAT 8080→80.
- **Dependencies:** Template data keys (`Ruleset4`, chain snippets), default gateway mode semantics.
- **Integration role:** Core reference case linked by most other templates (`[0]/[1]`).
- **Risks:** Readers may overgeneralize this default NAT behavior to routed/nat-unprotected/internal/no-proxy variants.
- **Study notes:** Use this file as the anchor diff target when studying all other `usernet-portmap-*` templates.

