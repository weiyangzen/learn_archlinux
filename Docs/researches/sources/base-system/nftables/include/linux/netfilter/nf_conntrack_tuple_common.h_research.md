# Research: sources/base-system/nftables/include/linux/netfilter/nf_conntrack_tuple_common.h

Source group: `group-004169-295b5355c7dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/include/linux/netfilter/nf_conntrack_common.h`

- **Purpose**: Defines core conntrack state/status/event enums used by Netfilter/NAT and userspace tooling via stable UAPI constants.
- **Important symbols/config**:
  - `enum ip_conntrack_info`: `IP_CT_ESTABLISHED`, `IP_CT_RELATED`, `IP_CT_NEW`, `IP_CT_IS_REPLY`, `IP_CT_NUMBER`.
  - State-bit helpers: `NF_CT_STATE_INVALID_BIT`, `NF_CT_STATE_BIT(ctinfo)`, `NF_CT_STATE_UNTRACKED_BIT`.
  - `enum ip_conntrack_status`: lifecycle/NAT/offload bits (`IPS_SEEN_REPLY`, `IPS_ASSURED`, `IPS_SRC_NAT`, `IPS_DST_NAT`, `IPS_*_DONE`, `IPS_DYING`, `IPS_OFFLOAD`, `IPS_HW_OFFLOAD`).
  - Event enums: `ip_conntrack_events`, `ip_conntrack_expect_events`.
- **Dependencies**: Self-contained constants; consumed by conntrack, NAT, nftables ct expressions, ctnetlink.
- **Integration role**: Shared bit-level contract between kernel conntrack internals and userspace netlink/API consumers.
- **Risks**:
  - Bit semantics are subtle (`ctinfo` vs `status`); mixing them causes wrong rule matching.
  - Legacy/obsolete bits exist (`IPS_UNTRACKED` marked obsolete), but still part of ABI.
- **Study notes**: Track “never changed” vs mutable bits; this affects whether state is policy input or transition signal.

## `sources/base-system/nftables/include/linux/netfilter/nf_conntrack_tuple_common.h`

- **Purpose**: Defines tuple direction and protocol-manipulable tuple fields for conntrack/NAT.
- **Important symbols/config**:
  - `enum ip_conntrack_dir`: `ORIGINAL`, `REPLY`.
  - `union nf_conntrack_man_proto`: protocol endpoint selectors (`tcp.port`, `udp.port`, `icmp.id`, `gre.key`, etc.).
  - `CTINFO2DIR(ctinfo)` macro maps conntrack info to tuple direction.
- **Dependencies**:
  - Includes `<linux/types.h>`.
  - `CTINFO2DIR` implicitly depends on `IP_CT_IS_REPLY` from `nf_conntrack_common.h` (include-order coupling).
- **Integration role**: Common payload for NAT range structs and tuple manipulation code paths.
- **Risks**: ABI uses network byte order fields; host/network-order mistakes are common.
- **Study notes**: GRE comment notes 32-bit key in general but 16-bit use for PPTP here.

## `sources/base-system/nftables/include/linux/netfilter/nf_log.h`

- **Purpose**: UAPI flags for packet logging behavior.
- **Important symbols/config**:
  - Flags: `NF_LOG_TCPSEQ`, `NF_LOG_TCPOPT`, `NF_LOG_IPOPT`, `NF_LOG_UID`, `NF_LOG_MACDECODE`.
  - `NF_LOG_NFLOG` marked unsupported/do-not-reuse.
  - `NF_LOG_MASK` allowed bitmask, `NF_LOG_PREFIXLEN` max prefix length.
- **Dependencies**: None in-file; consumed by nftables/iptables logging expressions.
- **Integration role**: Normalizes what metadata logging backends may emit.
- **Risks**: Reusing unsupported bit (`NF_LOG_NFLOG`) would break compatibility assumptions.
- **Study notes**: Treat `NF_LOG_MASK` as validation boundary in parser/CLI tooling.

## `sources/base-system/nftables/include/linux/netfilter/nf_nat.h`

- **Purpose**: NAT range flags and structs for IPv4/inet NAT configuration.
- **Important symbols/config**:
  - Flags: `NF_NAT_RANGE_MAP_IPS`, `...PROTO_SPECIFIED`, `...RANDOM`, `...PERSISTENT`, `...RANDOM_FULLY`, `...PROTO_OFFSET`, `...NETMAP`.
  - Aggregates: `NF_NAT_RANGE_PROTO_RANDOM_ALL`, `NF_NAT_RANGE_MASK`.
  - Structs: `nf_nat_ipv4_range`, compatibility wrapper `nf_nat_ipv4_multi_range_compat`, modern `nf_nat_range`, extended `nf_nat_range2` (`base_proto`).
- **Dependencies**:
  - `<linux/netfilter.h>` for `union nf_inet_addr`.
  - `nf_conntrack_tuple_common.h` for `union nf_conntrack_man_proto`.
- **Integration role**: Shared data model for nftables NAT expressions and netlink/kernel NAT plumbing.
- **Risks**:
  - Multiple struct generations (compat vs new) can cause marshaling mistakes.
  - Flag combinations need strict masking/validation.
- **Study notes**: `*_range2` adds base/proto-offset semantics; relevant for newer NAT behaviors.

## `sources/base-system/nftables/include/linux/netfilter/nf_synproxy.h`

- **Purpose**: SYNPROXY option flags and minimal config struct.
- **Important symbols/config**:
  - Option bits: `MSS`, `WSCALE`, `SACK_PERM`, `TIMESTAMP`, `ECN`.
  - `NF_SYNPROXY_FLAGMASK` includes MSS/WSCALE/SACK/TIMESTAMP (not ECN).
  - `struct nf_synproxy_info { options, wscale, mss }`.
- **Dependencies**: `<linux/types.h>`.
- **Integration role**: UAPI contract for synproxy object/expression configuration.
- **Risks**: ECN defined but absent from `FLAGMASK`; consumers must not assume all option bits are allowed via mask.
- **Study notes**: Distinguish “feature bit defined” vs “accepted in generic mask.”

## `sources/base-system/nftables/include/linux/netfilter/nf_tables.h`

- **Purpose**: Primary nftables UAPI header; defines netlink message types, attributes, expression/object enums, register model, and limits.
- **Important symbols/config**:
  - Naming/size limits: `NFT_NAME_MAXLEN`, `NFT_USERDATA_MAXLEN`, `NFT_DATA_VALUE_MAXLEN`, etc.
  - Register model: legacy 16-byte regs (`NFT_REG_1..4`) + 32-bit bank (`NFT_REG32_00..15`).
  - Control flow/verdicts: `nft_verdicts`.
  - Message types: `enum nf_tables_msg_types` (tables/chains/rules/sets/objects/flowtables/trace/gen).
  - Extensive `NFTA_*` attribute enums for all objects and expressions (payload/meta/ct/nat/log/queue/quota/reject/fib/tunnel/xfrm/etc.).
  - Stateful object types: `NFT_OBJECT_*`.
  - Feature flags/masks (table/chain/set/flowtable/NAT/queue/etc.).
- **Dependencies**:
  - Cross-references conntrack/NAT UAPI (`nft_ct_keys`, NAT flags note).
  - Consumed by `libnftnl`, `nft` userspace, and kernel nf_tables netlink handlers.
- **Integration role**: Canonical ABI schema for nftables netlink protocol.
- **Risks**:
  - ABI stability constraints: enum numeric values/order are wire-visible.
  - Deprecated fields remain present (e.g., some `*_SET_NAME/ID` marked deprecated).
  - High complexity; parser/validator mismatches can cause silent behavior drift.
- **Study notes**:
  - Best read by domains: core objects, expressions, stateful objects, tracing/offload/tunnel.
  - Track masks (`*_MAX`, `*_MASK`) and nested attribute relationships as protocol grammar.

## `sources/base-system/nftables/include/linux/netfilter/nf_tables_compat.h`

- **Purpose**: Compatibility UAPI for legacy xtables match/target objects through nf_tables compatibility subsystem.
- **Important symbols/config**:
  - Attribute enums: `nft_target_attributes`, `nft_match_attributes`, generic `NFTA_COMPAT_*`.
  - `NFT_COMPAT_NAME_MAX` (32).
  - Message type `NFNL_MSG_COMPAT_GET`.
- **Dependencies**: Works with nfnetlink subsystem `NFNL_SUBSYS_NFT_COMPAT`.
- **Integration role**: Bridge for iptables-era extensions in nftables context.
- **Risks**: Name/revision mismatches between xt modules and compat metadata can break rule translation.
- **Study notes**: Keep separate mental model from native nft expressions.

## `sources/base-system/nftables/include/linux/netfilter/nfnetlink.h`

- **Purpose**: Core nfnetlink framing: multicast groups, generic message header, subsystem/type encoding.
- **Important symbols/config**:
  - `enum nfnetlink_groups` incl. conntrack, nftables, nftrace groups.
  - `struct nfgenmsg { nfgen_family, version, res_id }`.
  - `NFNETLINK_V0`.
  - Encoding macros: `NFNL_SUBSYS_ID(x)`, `NFNL_MSG_TYPE(x)`.
  - Subsystem IDs: `NFNL_SUBSYS_CTNETLINK`, `..._NFTABLES`, `..._HOOK`, etc.
  - Batch control message types: `NFNL_MSG_BATCH_BEGIN/END`.
- **Dependencies**: `<linux/types.h>`, `nfnetlink_compat.h`.
- **Integration role**: Shared transport envelope for all netfilter netlink families.
- **Risks**: Incorrect subsystem/op split or wrong `nfgen_family` leads to rejected or misrouted requests.
- **Study notes**: Understand this before any specific nftables/conntrack netlink decoder work.

## `sources/base-system/nftables/include/linux/netfilter/nfnetlink_hook.h`

- **Purpose**: Netlink API for introspecting registered netfilter hooks and associated chain metadata.
- **Important symbols/config**:
  - Message types: `NFNL_MSG_HOOK_GET`.
  - Hook attrs: hooknum/priority/dev/function/module/chain info (`NFNLA_HOOK_*`).
  - Chain info typing: `NFNLA_HOOK_INFO_TYPE` with `nfnl_hook_chaintype` (`NFTABLES`, `BPF`, `NFT_FLOWTABLE`).
  - BPF descriptor attrs: `NFNLA_HOOK_BPF_ID`.
- **Dependencies**: References nft table attrs semantics in comments for nested chain description.
- **Integration role**: Operational visibility/debug surface for hook registration stack.
- **Risks**: Nested attribute interpretation depends on `INFO_TYPE`; wrong decoder path corrupts parse.
- **Study notes**: Useful for tracing hook order conflicts and mixed nft/bpf deployments.

## `sources/base-system/nftables/include/linux/netfilter/nfnetlink_osf.h`

- **Purpose**: UAPI for OS fingerprint (OSF) matching and fingerprint database management via nfnetlink.
- **Important symbols/config**:
  - Flags: `NF_OSF_GENRE`, `TTL`, `LOG`, `INVERT`, mask `NF_OSF_FLAGMASK`.
  - TTL modes: `TRUE`, `LESS`, `NOCHECK`; log levels.
  - Data structs: `nf_osf_wc`, `nf_osf_opt`, `nf_osf_info`, `nf_osf_user_finger`, `nf_osf_nlmsg`.
  - Option enums: `iana_options`; window-size mode enum; message types `OSF_MSG_ADD/REMOVE`.
- **Dependencies**:
  - `<linux/types.h>`.
  - Uses networking structs/constants (`iphdr`, `tcphdr`, `MAX_IPOPTLEN`) expected from broader kernel header context.
- **Integration role**: Schema for loading/removing TCP fingerprint signatures and matching behavior.
- **Risks**:
  - Header compile dependence on externally included IP/TCP definitions.
  - Fingerprint option arrays/length fields are easy to mishandle.
- **Study notes**: Model is signature-driven; wildcard/state-machine fields (`nf_osf_wc`, window-size options) are key for matching flexibility.

