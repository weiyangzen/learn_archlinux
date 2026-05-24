# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/iptabler/testdata/TestIptabler/hairpin=false,internal=false,icc=false,masq=false,snat=false,gwm=nat-unprotected,bindlh=false,wsl2mirrored=true__iptables.golden

Source group: `group-032529-ea00b0a1fe13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/.../TestIptabler/.gitattributes`
- **Purpose:** Marks all `*.golden` fixtures as generated for GitHub linguist.
- **Key config:** `*.golden linguist-generated=true`.
- **Integration role:** Keeps massive golden snapshots from dominating language stats/diffs.
- **Risk:** Manual edits to golden files are easy to miss in review because they are treated as generated.
- **Study note:** Treat this directory as snapshot output from rule-rendering tests, not hand-authored firewall policy.

## `sources/.../TestIptabler/cleaned,*__.golden` (the 6 `cleaned,...` files shown)
- **Purpose:** Baseline “cleaned” expected tables before per-feature rule expansion.
- **Important symbols:** Base chains + Docker chains (`DOCKER`, `DOCKER-BRIDGE`, `DOCKER-CT`, `DOCKER-FORWARD`, `DOCKER-INTERNAL`) and jump wiring.
- **Behavior toggles visible:**
  - `hairpin=false` keeps `OUTPUT ! -d loopback` style exclusions.
  - `hairpin=true` allows broader local-output interception.
  - `wsl2mirrored=true` adds loopback-interface carve-out (`loopback0`).
- **Dependencies:** `addrtype`, `conntrack`, table ordering `raw/filter/nat`.
- **Risk:** Early-chain order regressions (PREROUTING/OUTPUT hooks) will break many downstream matrix cases.
- **Study note:** These are sanity anchors for chain creation/jump graph, independent of most policy flags.

## `sources/.../TestIptabler/hairpin=false,internal=false,...__.golden` (large matrix group)
- **Purpose:** Validate non-internal bridge behavior across `icc`, `masq`, `snat`, `gwm`, `bindlh`, `wsl2mirrored`, IPv4/IPv6.
- **Important config encoded in filename:**
  - `icc` controls intra-bridge FORWARD permissiveness (`-i br-dummy -j ACCEPT` vs drop path).
  - `masq=true` adds `POSTROUTING ... MASQUERADE`.
  - `snat=true` replaces/augments with explicit `SNAT --to-source ...`.
  - `gwm=nat|nat-unprotected|routed` changes ingress protection posture:
    - `nat`: stricter container-destination guard/drop rules.
    - `nat-unprotected`: more permissive `DOCKER ! -i br-dummy -o br-dummy -j ACCEPT`.
    - `routed`: adds ICMP/ICMPv6 accept to preserve routed diagnostics.
  - `bindlh=true` adds localhost bind-protection rules (`127.0.0.1` / `::1` path constraints).
  - `wsl2mirrored=true` introduces `loopback0` exceptions.
- **Integration role:** This is the primary regression net for bridge firewall synthesis.
- **Dependencies:** Kernel matches/modules (`addrtype`, `conntrack`, `tcp`, `icmp`, `ipv6-icmp`), bridge iface `br-dummy`, test subnets `192.168.0.0/24`, `fd49:...::/64`.
- **Risk:** Small rule-order changes can silently widen exposure (especially `nat-unprotected`, `bindlh`, and localhost DNAT cases).
- **Study note:** Compare files by filename flags first; diff noise is high but deterministic by those toggles.

## `sources/.../TestIptabler/hairpin=false,internal=true,...__.golden` (internal-network group)
- **Purpose:** Validate internal bridge isolation mode.
- **Important symbols:** `DOCKER-INTERNAL` chain enforces source/destination subnet confinement.
- **Behavior:** No external publish DNAT path; focus is isolation drops and forwarding policy.
- **ICC effect:** `icc=false` keeps intra-bridge restriction; `icc=true` allows intra-bridge forwarding while still enforcing internal-subnet boundaries.
- **Risk:** Misordered `DOCKER-INTERNAL` jumps could allow egress/ingress leakage outside internal CIDR.
- **Study note:** Internal mode is mostly a filter-table policy problem, not NAT publishing.

## `sources/.../TestIptabler/hairpin=true,internal=false,...__.golden` (large hairpin matrix group)
- **Purpose:** Validate hairpin NAT/reflection behavior for published ports.
- **Hairpin signatures in rules:**
  - Broad local OUTPUT interception (`-A OUTPUT -m addrtype --dst-type LOCAL -j DOCKER`).
  - Self-DNAT + loopback traffic rewrite.
  - Extra POSTROUTING for local-source and self-to-self flows (`... -s <containerIP> -d <containerIP> ... -j MASQUERADE`).
- **With `masq/snat`:**
  - `masq=true`: adds subnet MASQUERADE on egress.
  - `snat=true`: explicit SNAT source IPs for deterministic source rewriting.
- **With `bindlh=true`:** localhost bind hardening + constrained localhost DNAT path.
- **With `gwm` changes:** same protected/unprotected/routed policy differences as non-hairpin, but with added reflection NAT complexity.
- **Risk:** Highest-risk matrix slice; regressions can break host->published-port->same-bridge-container paths or leak localhost bindings.
- **Study note:** For debugging, start from a paired `hairpin=false` file with same flags and inspect NAT-table delta.

## Cross-cutting dependencies and integration notes
- **Upstream under test:** bridge driver iptabler/firewaller rendering logic in Moby libnetwork.
- **Snapshot format:** `iptables-save`/`ip6tables-save` style; table and rule order are test-significant.
- **Core integration role:** These files are golden expectations for unit/integration tests; changing them implies deliberate policy change.
- **Primary risks across all files:**
  - Rule-order sensitivity.
  - IPv4/IPv6 drift (policy mismatch between stacks).
  - WSL2 mirrored-loopback regressions.
  - Over-permissive `nat-unprotected` behavior if accidentally applied elsewhere.
- **Study strategy:** Analyze by filename dimensions (`hairpin/internal/icc/masq/snat/gwm/bindlh/wsl2mirrored`) before line-by-line diff; each dimension maps to predictable rule families.

