# Research: sources/base-system/nftables/include/linux/netfilter_bridge.h

Source group: `group-004168-79bd65e9a9f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/include/linux/netfilter.h`
- **Purpose:** Core netfilter UAPI header: defines generic verdict encoding, hook index enums, protocol-family IDs, and shared address union.
- **Important symbols/configuration:**
  - Verdicts: `NF_DROP`, `NF_ACCEPT`, `NF_STOLEN`, `NF_QUEUE`, `NF_REPEAT`, `NF_STOP`, `NF_MAX_VERDICT`.
  - Bit layout: low 8 bits are verdict (`NF_VERDICT_MASK`), upper bits carry aux data (`NF_VERDICT_QMASK`, `NF_VERDICT_QBITS`).
  - Helpers: `NF_QUEUE_NR(x)` (encode queue id), `NF_DROP_ERR(x)` (encode drop+errno payload).
  - Userspace-only compatibility: `NFC_UNKNOWN`, `NFC_ALTERED`, `NF_VERDICT_BITS`.
  - Hook enums: `nf_inet_hooks`, `nf_dev_hooks`; protocol enum (`NFPROTO_*`); `union nf_inet_addr`.
- **Dependencies:** `<linux/types.h>`, `<linux/sysctl.h>`; address union also references `struct in_addr`/`struct in6_addr`.
- **Integration role:** Base contract consumed by protocol-specific netfilter headers and by userspace/kernel components that exchange verdict/hook/protocol values.
- **Risks:** Verdict aux-data packing is compact but easy to misuse (mask/shift/sign assumptions). `NF_DROP_ERR` usage requires care around errno sign conventions.
- **Study notes:** This file is the anchor for all other netfilter protocol headers in this group; understand its bit encoding before reading hook-specific logic elsewhere.

### `sources/base-system/nftables/include/linux/netfilter_arp.h`
- **Purpose:** ARP-specific netfilter hook constants.
- **Important symbols/configuration:**
  - `NF_ARP` family selector (comment notes no `PF_ARP`).
  - Hook indices: `NF_ARP_IN`, `NF_ARP_OUT`, `NF_ARP_FORWARD`, `NF_ARP_NUMHOOKS`.
- **Dependencies:** Includes `<linux/netfilter.h>`.
- **Integration role:** Supplies ARP hook numbering for ARP path filtering/processing modules.
- **Risks:** Very small surface; main risk is mixing ARP hook indexes with IPv4/IPv6/bridge hook spaces.
- **Study notes:** Treat as protocol shim over generic netfilter definitions.

### `sources/base-system/nftables/include/linux/netfilter_bridge.h`
- **Purpose:** Bridge-netfilter hook and priority definitions.
- **Important symbols/configuration:**
  - Bridge hooks: `NF_BR_PRE_ROUTING`, `LOCAL_IN`, `FORWARD`, `LOCAL_OUT`, `POST_ROUTING`, `BROUTING`, `NF_BR_NUMHOOKS`.
  - Priority enum `nf_br_hook_priorities` with explicit staged ordering (`NAT_DST_BRIDGED`, `FILTER_BRIDGED`, `BRNF`, `NAT_SRC`, etc.), bounded by `INT_MIN`/`INT_MAX`.
- **Dependencies:** `<linux/netfilter.h>`, `<linux/if_ether.h>`, `<linux/if_vlan.h>`, `<linux/if_pppox.h>`, `<limits.h>`.
- **Integration role:** Defines where bridge-family rules/registers run and their relative execution order.
- **Risks:** Priority values are semantic ordering contracts; wrong assumptions can change behavior across bridged vs non-bridged paths.
- **Study notes:** `NF_BR_BROUTING` is called out as “not really a hook,” indicating special handling in ebtables/broute workflows.

### `sources/base-system/nftables/include/linux/netfilter_ipv4.h`
- **Purpose:** IPv4-specific netfilter constants for hooks, cache flags, priorities, and a socket option.
- **Important symbols/configuration:**
  - Legacy cache bits `NFC_IP_*` and per-proto bits (`NFC_IP_TCPFLAGS`, ports, `PROTO_UNKNOWN`) marked userspace compatibility-oriented.
  - IPv4 hook indices: `NF_IP_PRE_ROUTING`..`NF_IP_POST_ROUTING`, `NF_IP_NUMHOOKS`.
  - Priority pipeline `nf_ip_hook_priorities`: raw/defrag, conntrack, mangle, NAT dst/src, filter, security, helper/confirm.
  - `SO_ORIGINAL_DST` (`80`) for `SOL_IP` setsockopt/getsockopt usage.
- **Dependencies:** `<linux/netfilter.h>`, `<limits.h>`.
- **Integration role:** Canonical IPv4 hook ordering contract used by firewall/NAT/conntrack integration points.
- **Risks:** Priority collisions or wrong stage assumptions can cause policy/NAT/conntrack ordering bugs.
- **Study notes:** Useful as a timeline of packet traversal in IPv4 netfilter path.

### `sources/base-system/nftables/include/linux/netfilter_ipv6.h`
- **Purpose:** IPv6 counterpart to IPv4 netfilter header: cache bits, hook indices, and hook priorities.
- **Important symbols/configuration:**
  - Legacy cache bits `NFC_IP6_*` parallel IPv4 naming.
  - Hook indices: `NF_IP6_PRE_ROUTING`..`NF_IP6_POST_ROUTING`, `NF_IP6_NUMHOOKS`.
  - Priority enum `nf_ip6_hook_priorities` (conntrack defrag, conntrack, mangle, NAT, filter, security, SELinux bounds).
- **Dependencies:** Includes `<linux/netfilter.h>`; uses `INT_MIN`/`INT_MAX` in enum.
- **Integration role:** Defines IPv6 netfilter stage and ordering semantics for rule registration.
- **Risks:** Header uses `INT_MIN/INT_MAX` without a direct local `<limits.h>` include in this snippet, so it relies on transitive availability in some build contexts.
- **Study notes:** Similar structure to IPv4 but not identical priority set; avoid assuming full one-to-one parity between v4 and v6 pipelines.

