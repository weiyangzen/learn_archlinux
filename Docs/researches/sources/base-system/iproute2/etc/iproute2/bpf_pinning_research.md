# Research: sources/base-system/iproute2/etc/iproute2/bpf_pinning

Source group: `group-003315-3884730032cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/etc/iproute2/bpf_pinning`
- **Purpose:** Local map of numeric IDs to subpaths under the BPF filesystem mount used for object pinning.
- **Important symbols/config:** Only commented examples (`3 tracing`, `4 foo/bar`, `5 tc/cls1`); no active mappings in this file.
- **Dependencies:** Interacts with `iproute2` BPF-related commands and a mounted bpffs.
- **Integration role:** Provides optional human-friendly indirection for pin locations if entries are enabled.
- **Risks:** Empty/inactive config means defaults must be relied on; enabling wrong paths can break expected pin lookup.
- **Study notes:** Compare with runtime usage in `ip`/`tc` BPF workflows; confirm whether deployment expects custom pin namespaces.

### `sources/base-system/iproute2/etc/iproute2/ematch_map`
- **Purpose:** Name mapping for traffic-control ematch kind IDs.
- **Important symbols/config:** Active mappings like `1 cmp`, `2 nbyte`, `3 u32`, `4 meta`, `7 canid`, `8 ipset`, `9 ipt`.
- **Dependencies:** Used by `tc` classifier/ematch parsing and display.
- **Integration role:** Converts numeric kernel/ematch IDs into readable tokens in CLI config and output.
- **Risks:** Drift from kernel/userland expectations can cause confusing display or parse failures for ematches.
- **Study notes:** Check alignment with installed kernel ematch support and any custom qdisc/classifier tooling.

### `sources/base-system/iproute2/etc/iproute2/group`
- **Purpose:** Interface group ID-to-name map.
- **Important symbols/config:** Only `0 default`.
- **Dependencies:** Used by `ip link`/related commands when showing or setting device groups.
- **Integration role:** Supplies readable labels for numeric groups.
- **Risks:** Minimal file; custom group workflows need added entries to avoid opaque numeric IDs.
- **Study notes:** Verify whether system/network scripts use nonzero group IDs.

### `sources/base-system/iproute2/etc/iproute2/nl_protos`
- **Purpose:** Netlink protocol number-to-name mapping.
- **Important symbols/config:** Includes `0 rtnl`, `2 usersock`, `4 tcpdiag`, `6 xfrm`, `12 nft`, `16 genl`, `20 rdma`, `21 crypto`, etc.
- **Dependencies:** Netlink-aware `iproute2` diagnostics/output paths.
- **Integration role:** Improves interpretability of netlink protocol references in tooling.
- **Risks:** Missing/new protocol IDs appear numeric or unknown; stale names can mislead troubleshooting.
- **Study notes:** Compare with kernel headers for current protocol assignments when debugging protocol-specific netlink behavior.

### `sources/base-system/iproute2/etc/iproute2/rt_dsfield`
- **Purpose:** DS field (DSCP/TOS byte) symbolic names.
- **Important symbols/config:** `default`, AF classes (`AF11`..`AF43`), class selectors (`CS1`..`CS7`), `EF`.
- **Dependencies:** Route/qdisc/tc/ip commands that accept or print DS field names.
- **Integration role:** Lets operators use standard QoS names instead of raw hex (`0xB8 EF`, etc.).
- **Risks:** Misunderstanding DSCP vs full DS field bits can cause wrong QoS markings.
- **Study notes:** Validate actual packet marking behavior with capture tools; ensure policy uses matching DSCP semantics.

### `sources/base-system/iproute2/etc/iproute2/rt_protos`
- **Purpose:** Route protocol ID mapping (origin/source of routes).
- **Important symbols/config:** Reserved/common IDs (`kernel`, `boot`, `static`) plus routing-daemon tags (`bird`, `babel`, `bgp`, `ospf`, `rip`, etc.).
- **Dependencies:** `ip route` show/add/filter operations and routing daemon interoperability.
- **Integration role:** Human-readable route provenance in tables and rule logic.
- **Risks:** Nonstandard/custom protocol IDs can conflict or become ambiguous across tooling.
- **Study notes:** Cross-check with actual routing stack in use (FRR/BIRD/etc.) and chosen protocol IDs in automation.

### `sources/base-system/iproute2/etc/iproute2/rt_realms`
- **Purpose:** Route realm name mapping.
- **Important symbols/config:** Only active `0 cosmos`; other examples are commented.
- **Dependencies:** Realm-aware routing/classification features (`ip route realm`, policy routing contexts).
- **Integration role:** Optional naming layer for realm IDs.
- **Risks:** Sparse mapping reduces readability; custom realm deployments may silently depend on numeric values.
- **Study notes:** Determine if realms are actually used; if yes, define consistent names and document policy meaning.

### `sources/base-system/iproute2/etc/iproute2/rt_scopes`
- **Purpose:** Route scope ID-to-name map.
- **Important symbols/config:** `0 global`, `253 link`, `254 host`, `255 nowhere`, plus pseudo-reserved `200 site`.
- **Dependencies:** Kernel route semantics and `ip route` parsing/printing.
- **Integration role:** Encodes reachability scope semantics in readable form.
- **Risks:** Scope misuse can create invalid/unreachable routing behavior; `site` is legacy/pseudo-reserved and can confuse.
- **Study notes:** Confirm scope usage in local route injections and policy rules, especially for host/link routes.

### `sources/base-system/iproute2/etc/iproute2/rt_tables`
- **Purpose:** Routing table ID-to-name map.
- **Important symbols/config:** Standard reserved tables: `255 local`, `254 main`, `253 default`, `0 unspec`; no active custom tables.
- **Dependencies:** Policy routing (`ip rule`, `ip route show table ...`) and network scripts.
- **Integration role:** Central naming for routing table references throughout `iproute2`.
- **Risks:** Missing custom table names leads to numeric-only configs, higher operator error risk.
- **Study notes:** If multiple policy-routing domains exist, add explicit table names and keep synchronized with automation/docs.

