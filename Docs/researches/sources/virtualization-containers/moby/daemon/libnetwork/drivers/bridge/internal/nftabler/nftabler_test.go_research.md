# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/nftabler_test.go

Source group: `group-032531-9606fe788afc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cleaner.go`
- **Purpose:** Startup/transition cleanup for nftables state previously created by this bridge firewaller implementation.
- **Important symbols/config:**
  - `Cleanup(ctx, config firewaller.Config)`: gates cleanup by `config.IPv4` / `config.IPv6`.
  - `tryCleanup(...)`: shells out to `nft delete table <family> docker-bridges`.
  - `SetFirewallCleaner(...)`: injects legacy cleaner used elsewhere in migration paths.
- **Dependencies:** `os/exec` (`nft` CLI), `containerd/log`, internal `firewaller` config, internal `nftables.Family`.
- **Integration role:** Defensive preflight so daemon can switch firewall backends without stale table collisions.
- **Risks:** Relies on external `nft` binary and stderr text shape; cleanup failures are informational only, so stale rules may persist silently if root cause is non-trivial.
- **Study notes:** Contrast this “table-level hard delete” with normal in-process incremental removal (`Modifier.Reverse` in `network.go`).

### `endpoint.go`
- **Purpose:** Add/remove endpoint-scoped filtering, mainly direct-access drops for unpublished container IP access.
- **Important symbols/config:**
  - `AddEndpoint`/`DelEndpoint` delegate to `modEndpoint`.
  - `modEndpoint`: per-family transaction (`n.fw.table4` / `n.fw.table6`) with create/delete toggling.
  - `filterDirectAccess(...)`: inserts raw prerouting drop unless `Internal`, `Unprotected`, `Routed`, or daemon `AllowDirectRouting`.
- **Dependencies:** `net/netip`, `strings`, `firewaller.NetworkConfigFam`, internal nftables modifier/rule model.
- **Integration role:** Endpoint lifecycle hook layering per-endpoint raw-chain protections on top of network-level policy.
- **Risks:** Rule construction depends on trusted interface list formatting; malformed/empty interface sets could affect match semantics if upstream validation is weak.
- **Study notes:** Raw-chain filtering is pre-NAT and complements forward-chain publish checks in `port.go`/`network.go`.

### `link.go`
- **Purpose:** Implements legacy container linking allow-rules (IPv4 forward-path exceptions).
- **Important symbols/config:**
  - `AddLink` validates parent/child IPs, then writes accept rules.
  - `DelLink` best-effort deletes and logs warnings on failure.
  - `updateLegacyLinkRules`: creates bidirectional accept entries for `parent->child dport` and `child->parent sport`.
- **Dependencies:** `types.TransportPort`, `strconv`, `netip`, `containerd/log`, nftables modifier.
- **Integration role:** Compatibility path for older link semantics inside bridge forward ingress chain.
- **Risks:** No rule coalescing/set use yet (explicit TODO), so many links/ports can inflate rule count and update cost.
- **Study notes:** This path is IPv4-centric (`table4` only) and intentionally mirrors iptables behavior minus interface checks.

### `network.go`
- **Purpose:** Network-level chain/vmap/rule provisioning and teardown for a single bridge network.
- **Important symbols/config:**
  - `network` struct holds `config`, `fw`, and reversible modifiers (`remover4/6`).
  - `NewNetwork`: optional legacy cleaner call, per-family `configure`.
  - `configure`: builds per-network forward/NAT chains, jump vmap elements, ICC policy, internal-network isolation, optional `AcceptFwMark`, routed ICMP allowances, SNAT/masquerade/hairpin behavior.
  - `DelNetworkLevelRules`: applies reversed modifier to remove created objects.
  - `nftFwMark`: parses mark/mask and emits nft expression.
- **Dependencies:** `firewaller` configs, internal `nftables` object model, OTEL (`otel.Tracer`), logging.
- **Integration role:** Core compiler from bridge network config into nftables graph; endpoint/ports/link logic assumes these chains exist.
- **Risks:** Policy behavior is highly combinatorial (`Internal`, `ICC`, `Routed`, `Unprotected`, `Masquerade`, `Hairpin`, `HostIP`); regressions can hide in specific flag combinations.
- **Study notes:** Teardown robustness comes from `tm.Reverse()` snapshot, not from rediscovery of live state.

### `nftabler.go`
- **Purpose:** Top-level nftabler backend initialization and table bootstrap for bridge networking.
- **Important symbols/config:**
  - Constants define table/chains/vmaps/rule-group ordering (`docker-bridges`, `nat-prerouting-and-output`, etc.).
  - `Nftabler` holds global config and per-family table handles.
  - `NewNftabler` initializes selected families; `Close` closes table resources.
  - `init(...)` creates base chains and jump vmaps for forward, postrouting, prerouting/output NAT, raw prerouting; includes hairpin and WSL2 logic.
- **Dependencies:** `firewaller.Config`, internal `nftables` API, `containerd/log`.
- **Integration role:** Global substrate setup; network/port/endpoint code only adds per-network/per-endpoint rules into this scaffold.
- **Risks:** IPv6 init failure is downgraded to warning (daemon continues), which may surprise operators expecting strict dual-stack enforcement.
- **Study notes:** Design favors vmap dispatch to reduce per-packet traversal through unrelated network rules.

### `nftabler_test.go`
- **Purpose:** Golden-file validation across broad config matrix for resulting nft table state after add/remove lifecycle.
- **Important symbols/config:**
  - `TestNftabler`: iterates boolean bitmask (`ipv4`, `ipv6`, `hairpin`, `internal`, `icc`, `masq`, `snat`, `bindLocalhost`, `wsl2Mirrored`) plus `gwmode`.
  - `testNftabler`: exercises `NewNftabler -> NewNetwork -> AddEndpoint -> AddPorts -> DelPorts -> DelEndpoint -> DelNetworkLevelRules`.
  - `checkResults`: `nft list table` output compared to golden fixtures.
- **Dependencies:** gotest tools (`assert`, `golden`, `icmd`), `netnsutils`, internal firewaller/nftables/types.
- **Integration role:** Regression safety net for rule synthesis and cleanup behavior across policy combinations.
- **Risks:** Golden tests can mask semantic issues if fixtures are updated without careful review; some result-file sharing intentionally collapses dimensions.
- **Study notes:** Comments explain non-parallel execution tradeoff and WSL2-specific fixture branching.

### `port.go`
- **Purpose:** Add/remove per-port publish rules: forwarding accepts, DNAT, hairpin masquerade, loopback safety filtering.
- **Important symbols/config:**
  - `modPorts`: no-op for `Internal`; optionally invokes cleaner before add.
  - `splitByContainerFam`: separates bindings by container IP family.
  - `setPerPortRules`: orchestrates forwarding/DNAT/hairpin/loopback rule updates in one transaction.
  - `setPerPortForwarding`: ingress allow rules with `IgnoreExist`.
  - `setPerPortDNAT`: rules in shared `natChain`, skips NAT-impossible family mismatches.
  - `setPerPortHairpinMasq`: container-to-own-published-port support when hairpin enabled.
  - `filterPortMappedOnLoopback`: drops non-loopback ingress to loopback-bound published ports; WSL2 exception support.
- **Dependencies:** `types.PortBinding`, `net`, `strconv`, logging, internal nftables.
- **Integration role:** Port publishing implementation layered on top of network-scoped chains from `network.go` and base NAT chain from `nftabler.go`.
- **Risks:** Duplicate-rule strategy avoids refcounting but can increase churn and depends on symmetric add/remove call patterns.
- **Study notes:** Cross-family bindings rely on docker-proxy path rather than nft NAT.

### `wsl2.go`
- **Purpose:** Adds targeted RETURN rule for WSL2 mirrored-mode loopback traffic to prevent broken direct DNAT to containers.
- **Important symbols/config:**
  - `mirroredWSL2Workaround(tm)`: inserts `iifname "loopback0" ip daddr 127.0.0.0/8 ... return` into `natChain`.
- **Dependencies:** internal nftables modifier/rule model.
- **Integration role:** Conditional augmentation invoked from `init(...)` only for IPv4 when `!Hairpin && WSL2Mirrored`.
- **Risks:** Assumes interface naming (`loopback0`) and mirrored-mode behavior specifics; platform changes could invalidate heuristic.
- **Study notes:** Detailed comment documents packet-path difference between nat `OUTPUT` vs `PREROUTING`, which is the core rationale.

