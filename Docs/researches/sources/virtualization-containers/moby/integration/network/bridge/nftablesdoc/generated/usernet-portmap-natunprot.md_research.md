# Research: sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/usernet-portmap-natunprot.md

Source group: `group-032736-c4a7edbb1dd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/new-daemon.md`
- **Purpose:** Baseline nftables state after daemon startup, before custom user networks; establishes default `docker0` behavior.
- **Important symbols/config:** Tables `ip docker-bridges`/`ip6 docker-bridges`; base chains `filter-FORWARD`, `nat-PREROUTING`, `nat-OUTPUT`, `nat-POSTROUTING`, `raw-PREROUTING`; verdict maps `*-jumps`; per-bridge chains `filter-forward-{in,out}__docker0`, `nat-postrouting-{in,out}__docker0`.
- **Dependencies:** nftables hook model, `ct state established,related`, `fib daddr type local`, bridge iface naming (`docker0`), kernel forwarding sysctls (`net.ipv4.ip_forward` and IPv6 forwarding files).
- **Integration role:** Canonical “fresh daemon” reference used to reason about subsequent diffs when networks/ports/options are added.
- **Risks:** Forward-policy behavior depends on whether dockerd had to enable forwarding; misunderstanding this can cause false assumptions about packet acceptance. Default drop for unpublished ports is enforced in per-network chain, not only chain policy.
- **Study notes:** Core pattern is map-driven dispatch from base chains to per-network chains; this scales by adding map entries instead of appending large shared chains.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/usernet-internal.md`
- **Purpose:** Documents rules for `--internal` user-defined bridges, contrasting ICC-enabled vs ICC-disabled behavior.
- **Important symbols/config:** Per-network ingress guard `iifname != "<bridge>" drop "INTERNAL NETWORK INGRESS"`; egress guard `oifname != "<bridge>" drop "INTERNAL NETWORK EGRESS"`; no rules in `nat-postrouting-out__bridge*`.
- **Dependencies:** `--internal` network mode, ICC option (`com.docker.network.bridge.enable_icc`), same base-chain + verdict-map framework as baseline.
- **Integration role:** Shows how internal isolation is implemented without NAT egress, and how ICC toggles only intra-network allowance.
- **Risks:** The example command for `bridgeNoICC` appears inconsistent with outcome (`enable_icc=true` in snippet but chain drops ICC); treat generated chain behavior as authoritative.
- **Study notes:** Internal mode enforces isolation via filter rules, not by deleting core chain infrastructure.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/usernet-portmap-lo.md`
- **Purpose:** Port publish on loopback host address (`127.0.0.1:8080:80`) for a user-defined bridge.
- **Important symbols/config:** DNAT rule keyed to `ip daddr 127.0.0.1 tcp dport 8080`; extra raw rule `iifname != "lo" ... drop "DROP REMOTE LOOPBACK"`; usual direct-access drop to container IP remains.
- **Dependencies:** Loopback semantics, nftables raw prerouting enforcement, port mapping DNAT path.
- **Integration role:** Captures hardening specific to loopback-published services to prevent remote reachability.
- **Risks:** If the remote-loopback drop rule regresses, loopback-published ports may become externally reachable through non-local ingress paths.
- **Study notes:** This variant differs mainly by adding a second raw guard; rest of network NAT/filter model stays aligned with normal port mapping.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/usernet-portmap-natunprot.md`
- **Purpose:** Behavior for `gateway_mode_ipv4=nat-unprotected` with published ports.
- **Important symbols/config:** `filter-forward-in__bridge1` ends with `accept "UNPROTECTED"` (no per-port allowlist needed); `raw-PREROUTING` lacks `DROP DIRECT ACCESS`; DNAT/masquerade still present.
- **Dependencies:** Gateway mode option `nat-unprotected`, optional userland proxy state, baseline NAT chains.
- **Integration role:** Defines “open inbound” NAT mode where direct container IP access is intentionally allowed.
- **Risks:** Larger attack surface versus default NAT mode; operators may mistakenly expect unpublished-port filtering equivalent to protected NAT mode.
- **Study notes:** “Unprotected” changes filter/raw protection posture, not the existence of DNAT/masquerade plumbing.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/usernet-portmap-noicc.md`
- **Purpose:** Port-mapped user network with ICC explicitly disabled.
- **Important symbols/config:** In `filter-forward-in__bridge1`, same-bridge traffic is dropped (`iifname "bridge1" drop "ICC"`), but published port rule `ip daddr ... tcp dport 80 accept` remains.
- **Dependencies:** ICC toggle (`com.docker.network.bridge.enable_icc=false`), standard DNAT + direct-access-drop rules.
- **Integration role:** Separates east-west container isolation from north-south published-port access.
- **Risks:** Easy to misread as “fully isolated”; published service remains reachable through host mapping despite intra-bridge deny.
- **Study notes:** ICC switch affects intra-network source handling only; published-port accept path is independent.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/usernet-portmap-noproxy.md`
- **Purpose:** Port mapping when dockerd runs with `--userland-proxy=false`.
- **Important symbols/config:** `nat-OUTPUT` jump widened (includes loopback-local destinations); DNAT rule no longer scoped by ingress interface; `nat-postrouting-in__*` adds `MASQUERADE FROM HOST`; bridge with published port adds `MASQ TO OWN PORT`.
- **Dependencies:** Userland proxy disabled, nftables handling of local-origin traffic hairpin paths.
- **Integration role:** Shows kernel/NAT-only replacement for proxy-mediated flows, including cross-network and host-to-host-published-port cases.
- **Risks:** Broader DNAT match can unintentionally affect traffic that proxy mode would have handled differently; hairpin/self-connect behavior is fragile without masquerade helpers.
- **Study notes:** This file is key for understanding why extra postrouting masquerade rules exist only in no-proxy mode.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/usernet-portmap-routed.md`
- **Purpose:** Port mapping on `gateway_mode_ipv4=routed` network.
- **Important symbols/config:** No DNAT rule in `nat-prerouting-and-output`; no direct-access drop in raw prerouting; no masquerade in `nat-postrouting-out__bridge1`; explicit ICMP allow in ingress chain.
- **Dependencies:** Routed gateway mode, no userland proxy for mapped ports per note, L3 reachability to container subnet.
- **Integration role:** Documents non-NAT exposure model where published-port filtering is in forward path, not NAT translation.
- **Risks:** Direct container reachability increases reliance on upstream routing/firewall correctness; lack of NAT may surprise environments expecting source masking.
- **Study notes:** Routed mode keeps per-port filter accept but removes NAT transformations and anti-direct-access guard.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/generated/usernet-portmap.md`
- **Purpose:** Primary reference for standard user-defined bridge with one published port in default NAT gateway mode.
- **Important symbols/config:** Adds `bridge1` entries to all verdict maps; DNAT `tcp dport 8080 -> 192.0.2.2:80`; raw drop for direct container-IP ingress from non-bridge interface; per-network ingress allowlist includes published port then default drop.
- **Dependencies:** Bridge driver options (`bridge.name`, subnet/gateway), nftables NAT+filter hooks, conntrack.
- **Integration role:** Baseline “normal port publish” case that other variants (`-lo`, `-noproxy`, `-routed`, `-natunprot`, `-noicc`) diff against.
- **Risks:** Security model depends on both DNAT and raw direct-access drop; removing either changes exposure semantics significantly.
- **Study notes:** The architecture is compositional: shared base chains + per-network chains + small option-driven rule deltas.

