# Research: sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/usernet-portmap-natunprot.md

Source group: `group-032733-d8cf7b112e6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/new-daemon.md`
- **Purpose:** Baseline snapshot of iptables state right after daemon startup (default bridge only), before user networks/services.
- **Important symbols/config:** `DOCKER-USER`, `DOCKER-FORWARD`, `DOCKER-CT`, `DOCKER-BRIDGE`, `DOCKER`, `DOCKER-INTERNAL`; default `DOCKER` rule `! -i docker0 -o docker0 -j DROP`; `nat` has `PREROUTING/OUTPUT -> DOCKER` and `POSTROUTING MASQUERADE` for `172.17.0.0/16`.
- **Dependencies:** Linux iptables (`filter`, `nat`), `conntrack` match, bridge driver setup paths (`setupUserChain`, `setupIPChains`, `setupNonInternalNetworkRules`, `setDefaultForwardRule`), host forwarding sysctls.
- **Integration role:** Reference “ground truth” used to reason about all later deltas (published ports, internal networks, swarm ingress, gateway modes).
- **Risks:** Misreading `FORWARD` displayed policy as authoritative; runtime may flip to `DROP` when daemon enables IP forwarding. Security depends heavily on chain order plus default `DOCKER` drop.
- **Study notes:** Key model is staged pipeline: `FORWARD -> DOCKER-USER -> DOCKER-FORWARD -> (CT/internal/bridge) -> DOCKER`.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/swarm-portmap.md`
- **Purpose:** Documents rule additions for Swarm service port publish (`-p 8080:80`) with ingress networking.
- **Important symbols/config:** New `DOCKER-INGRESS` chain (first jump in `DOCKER-FORWARD`), `docker_gwbridge` bridge rules, `nat` DNAT in `DOCKER-INGRESS` to ingress sandbox IP (`172.18.0.2:8080`), extra MASQUERADE rules.
- **Dependencies:** Swarm mode ingress, `docker_gwbridge`, iptables `addrtype`, `conntrack`, standard bridge chains.
- **Integration role:** Shows how swarm injects ingress path ahead of normal bridge forwarding/NAT behavior.
- **Risks:** First-position ingress jump means policy interactions can be surprising; incorrect `docker_gwbridge` assumptions can expose/blackhole service traffic.
- **Study notes:** Compare with non-swarm `usernet-portmap`: swarm adds both filter and nat ingress chains, not just per-network DOCKER rules.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/usernet-internal.md`
- **Purpose:** Behavior of two `--internal` user bridges, one ICC-allowed and one ICC-blocked.
- **Important symbols/config:** `DOCKER-INTERNAL` subnet-boundary drops (`! -s` / `! -d`), no per-port `DOCKER` accept rules for these internal networks, ICC controlled by `DOCKER-FORWARD` same-bridge `ACCEPT` vs `DROP`.
- **Dependencies:** Bridge options `--internal`, `com.docker.network.bridge.enable_icc`, subnet/gateway config.
- **Integration role:** Encodes “no external routing” semantics at filter layer while preserving explicit same-bridge policy control.
- **Risks:** Option naming/comments can be confusing (ICC intent vs actual generated rule); internal isolation depends on correct subnet matching.
- **Study notes:** Internal mode mainly differs by missing outbound accept/default publish path and added subnet consistency drops in `DOCKER-INTERNAL`.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/usernet-portmap-lo.md`
- **Purpose:** Port publish bound to loopback (`127.0.0.1:8080:80`) on user bridge.
- **Important symbols/config:** Same `filter/nat` as regular NAT mode plus extra `raw PREROUTING` drops: block non-bridge direct-to-container and non-`lo` traffic to `127.0.0.1:8080`.
- **Dependencies:** `filterPortMappedOnLoopback`, iptables `raw` table handling before conntrack/NAT.
- **Integration role:** Hardens localhost-only publish semantics against remote reachability paths.
- **Risks:** Missing/incorrect raw rules can leak “localhost-only” published ports externally.
- **Study notes:** This file’s core delta is in `raw`, not `filter`/`nat`.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/usernet-portmap-natunprot.md`
- **Purpose:** User bridge in `gateway_mode_ipv4=nat-unprotected` with published port.
- **Important symbols/config:** In `DOCKER` chain, network default becomes `ACCEPT` (`! -i bridge1 -o bridge1 -j ACCEPT`) instead of default drop; no per-port forward allow rule needed; NAT table stays like normal NAT mode.
- **Dependencies:** Bridge gateway mode option, `setDefaultForwardRule`, `setPerPortIptables`, userland proxy setting nuances.
- **Integration role:** Demonstrates relaxed forwarding policy while retaining DNAT/MASQUERADE translation path.
- **Risks:** Broad accept materially expands reachable surface versus standard NAT mode.
- **Study notes:** “Unprotected” mainly changes filter default posture, not NAT programming.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/usernet-portmap-noicc.md`
- **Purpose:** Published port on user bridge with ICC disabled.
- **Important symbols/config:** `DOCKER-FORWARD` uses `-i bridge1 -o bridge1 -j DROP` plus `-i bridge1 ! -o bridge1 -j ACCEPT`; published port still allowed by per-port `DOCKER` rule.
- **Dependencies:** `com.docker.network.bridge.enable_icc=false`, `setIcc`, `setupIPTablesInternal`.
- **Integration role:** Separates east-west isolation from north-south published-port behavior.
- **Risks:** Easy to misinterpret as “network fully locked”; outbound/non-self traffic still accepted.
- **Study notes:** Compare against ICC=true baseline: only forwarding semantics for same-bridge flows change.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/usernet-portmap-noproxy.md`
- **Purpose:** Published port with daemon `--userland-proxy=false`.
- **Important symbols/config:** Filter unchanged; nat differs: `OUTPUT -> DOCKER` applies even for loopback, extra LOCAL-source MASQUERADE rules, hairpin/self-connect MASQUERADE (`src=dst=192.0.2.2 dpt 80`), DNAT rule lacks bridge-destination restriction.
- **Dependencies:** Proxy-disabled path (`ProgramChain`, `setupIPTablesInternal`, `setPerPortNAT`), kernel NAT/hairpin behavior.
- **Integration role:** Captures pure-kernel NAT behavior replacing userland proxy mediation.
- **Risks:** Hairpin/loopback path differences can surprise apps and security assumptions.
- **Study notes:** Main deltas are NAT OUTPUT/POSTROUTING behavior, not filter policy.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/usernet-portmap-routed.md`
- **Purpose:** Published port on `gateway_mode_ipv4=routed` network (proxy disabled).
- **Important symbols/config:** `DOCKER` adds per-network ICMP allow (`-o bridge1 -p icmp -j ACCEPT`) plus default drop; NAT omits bridge subnet MASQUERADE and omits port DNAT/skip-DNAT plumbing for this network.
- **Dependencies:** Routed gateway mode, `setICMP`, `setupIPTablesInternal`, port-binding short-circuit in `attemptBindHostPorts`.
- **Integration role:** Illustrates routed mode’s minimal NAT philosophy with filter-based exposure control.
- **Risks:** Published port semantics differ from NAT mode (no DNAT rule); operator expectations can mismatch actual reachability model.
- **Study notes:** Routed mode keeps forwarding gates but removes translation-centric rules.

### `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/generated/usernet-portmap.md`
- **Purpose:** Canonical user-defined bridge + published port (`8080->80`) reference scenario.
- **Important symbols/config:** Per-port `DOCKER` accept to container IP/port inserted before network default drop; network-specific `DOCKER-CT` and `DOCKER-FORWARD` append rules; NAT DNAT `:8080 -> 192.0.2.2:80`; raw `PREROUTING` drop to prevent direct remote container-IP access.
- **Dependencies:** `setPerPortForwarding`, `setDefaultForwardRule`, `filterDirectAccess`, iptables `addrtype/conntrack`.
- **Integration role:** Baseline “NAT mode with publish” comparator for no-proxy, no-ICC, loopback-only, routed, nat-unprotected variants.
- **Risks:** Rule ordering is critical (insert vs append); if default drop placement changes, publish/isolation behavior changes.
- **Study notes:** Treat this file as the anchor diff target for all `usernet-portmap-*` variants.

