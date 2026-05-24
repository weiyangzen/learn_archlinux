# Research: sources/base-system/systemd/src/include/uapi/linux/netfilter/nf_conntrack_tuple_common.h

Source group: `group-008675-039f05dccd40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/nf_conntrack_common.h`
- **Purpose:** Defines conntrack UAPI state/status/event constants shared by kernel and userspace for Netfilter connection tracking.
- **Important symbols/config:** `enum ip_conntrack_info`, `NF_CT_STATE_*` bit helpers, `enum ip_conntrack_status` (`IPS_*` flags and `IPS_UNCHANGEABLE_MASK`), conntrack/expectation event enums, `NF_CT_EXPECT_*` flags.
- **Dependencies:** Pure UAPI header; consumed by conntrack, NAT, nftables ct expressions, and ctnetlink tooling.
- **Integration role:** Canonical bit/enum contract for interpreting packet state (`NEW/RELATED/ESTABLISHED`) and per-connection lifecycle/status in rule engines and netlink events.
- **Risks:** Bitmask misuse is easy (`ctinfo` vs `status` bits are different domains); “unchangeable” status bits imply userspace must not arbitrarily set flags; legacy constants retained for compatibility can confuse new code.
- **Study notes:** Track three layers separately: packet classification (`ip_conntrack_info`), connection status (`IPS_*`), and emitted events (`IPCT_*`/`IPEXP_*`).

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/nf_conntrack_tuple_common.h`
- **Purpose:** Defines conntrack tuple direction and protocol-manipulable tuple fields used by NAT/conntrack.
- **Important symbols/config:** `enum ip_conntrack_dir`, `union nf_conntrack_man_proto` (ports/ids/keys), `CTINFO2DIR(ctinfo)`.
- **Dependencies:** Includes `<linux/types.h>`, `<linux/netfilter.h>`, and `nf_conntrack_common.h` for `IP_CT_IS_REPLY`.
- **Integration role:** Shared tuple representation for protocol-specific rewriting/matching across conntrack and NAT codepaths.
- **Risks:** Fields are in network byte order; treating as host order causes subtle bugs. `gre.key` comment notes only 16-bit usage in PPTP despite GRE key being wider.
- **Study notes:** Understand this as “mutable tuple slice” only, not full flow key object.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/nf_nat.h`
- **Purpose:** NAT UAPI definitions for range flags and range structs (IPv4 legacy + inet-generic forms).
- **Important symbols/config:** `NF_NAT_RANGE_*` flags, `NF_NAT_RANGE_PROTO_RANDOM_ALL`, `NF_NAT_RANGE_MASK`, structs `nf_nat_ipv4_range`, `nf_nat_range`, `nf_nat_range2` (`base_proto` for offset mode).
- **Dependencies:** Includes `netfilter.h` and `nf_conntrack_tuple_common.h` (uses `nf_inet_addr` and `nf_conntrack_man_proto`).
- **Integration role:** Parameter schema used by nftables NAT/masq/redir expressions and netlink APIs to describe address/protocol translation ranges.
- **Risks:** Flag combinations are semantically constrained; deprecated compatibility structs (`*_multi_range_compat`) still exist; proto random vs fully-random modes can be misinterpreted.
- **Study notes:** Distinguish historical IPv4-only format from modern family-agnostic `nf_nat_range(2)`.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/nf_tables.h`
- **Purpose:** Primary nftables UAPI contract: netlink message types, object/expr attribute enums, register model, verdicts, and feature flags.
- **Important symbols/config:** `enum nft_registers` (`NFT_REG_*` and `NFT_REG32_*` mapping), `enum nf_tables_msg_types`, broad `NFTA_*` attribute enums for tables/chains/rules/sets/expressions/objects/trace/flowtables, object IDs (`NFT_OBJECT_*`), constants like `NFT_DATA_VALUE_MAXLEN`.
- **Dependencies:** Cross-references conntrack/NAT concepts (`ip_conntrack_*`, `NF_NAT_RANGE_*` in comments/contracts), and netlink attribute typing conventions (`NLA_*`).
- **Integration role:** ABI surface for all userspace nft tooling and daemons; every transactional ruleset operation is encoded via these message and attribute IDs.
- **Risks:** Very high compatibility sensitivity; enum/order changes break userspace ABI. Many deprecated fields remain for backward compatibility. Attribute typing/size mismatches are common failure points in custom netlink clients.
- **Study notes:** Learn in slices: control plane (`NFT_MSG_*`), data model (table/chain/rule/set/object attrs), then expression families (`payload/meta/ct/nat/...`). Keep a mapping from nft CLI syntax to `NFTA_*` payloads.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/nfnetlink.h`
- **Purpose:** Base nfnetlink framing and subsystem/group identifiers for netfilter netlink communication.
- **Important symbols/config:** `enum nfnetlink_groups` (`NFNLGRP_*` multicast groups), `struct nfgenmsg`, `NFNL_SUBSYS_ID`/`NFNL_MSG_TYPE` split macros, `NFNL_SUBSYS_*` IDs, batch control message IDs, `enum nfnl_batch_attributes`.
- **Dependencies:** Includes `linux/types.h` and `nfnetlink_compat.h`.
- **Integration role:** Shared envelope above subsystem-specific payloads (ctnetlink, nftables, queue, etc.); enables batched transactional updates.
- **Risks:** Subsystem/message split is bit-level and easy to parse incorrectly; mismatch of `nfgen_family`/`res_id` handling across families can cause rejected operations.
- **Study notes:** Treat this as transport metadata; actual operation semantics live in subsystem headers (not here).

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/nfnetlink_compat.h`
- **Purpose:** Legacy compatibility layer for old nfnetlink attribute format/macros.
- **Important symbols/config:** legacy multicast masks (`NF_NETLINK_CONNTRACK_*`), `struct nfattr`, parsing/building macros (`NFA_OK`, `NFA_NEXT`, `NFA_DATA`, `NFA_NEST*`, etc.), message payload helpers (`NFM_NFA`, `NFM_PAYLOAD`).
- **Dependencies:** `linux/types.h`; macro assumptions tied to skb/netlink internals.
- **Integration role:** Preserves old userspace/kernel interfaces and helper idioms; mostly relevant for compatibility and older code.
- **Risks:** Macro-heavy pointer arithmetic is error-prone; bounds/alignment mistakes can become memory-safety bugs in parsers.
- **Study notes:** Prefer modern `nlattr` APIs in new code; read this mainly to understand legacy parsers or back-compat paths.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/x_tables.h`
- **Purpose:** Core x_tables (iptables-era) UAPI for match/target blobs, counters, alignment, and rule iteration helpers.
- **Important symbols/config:** `xt_entry_match`, `xt_entry_target`, `xt_standard_target`, `xt_error_target`, `xt_get_revision`, `XT_ALIGN`, `XT_CONTINUE`, `XT_RETURN`, iteration macros (`XT_MATCH_ITERATE`, `XT_ENTRY_ITERATE`, `xt_entry_foreach`).
- **Dependencies:** `linux/const.h`, `linux/types.h`, and external netfilter verdict constants (`NF_REPEAT` referenced by `XT_RETURN`).
- **Integration role:** Binary layout contract for iptables userspace extensions and kernel modules; supports dynamic match/target extension model.
- **Risks:** Flexible-array blob parsing requires strict size/alignment validation; incorrect `*_size` values can corrupt iteration logic. Legacy ABI constraints limit structural cleanup.
- **Study notes:** Focus on memory layout invariants (`target_offset`, `next_offset`, aligned block walking) before studying specific match modules.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/xt_addrtype.h`
- **Purpose:** UAPI for xtables `addrtype` match (route/address type based filtering).
- **Important symbols/config:** invert/iface-limit flags (`XT_ADDRTYPE_*`), route-type bitmask values (`UNICAST`, `LOCAL`, etc.), structs `xt_addrtype_info_v1` and legacy `xt_addrtype_info`.
- **Dependencies:** `linux/types.h`; semantic tie to rtnetlink route type concepts.
- **Integration role:** Carries userspace match configuration into kernel rule evaluation for source/destination address type checks.
- **Risks:** Two struct revisions can be confused by old/new tooling; bit positions are shifted-from-rtnetlink convention, not raw rtnetlink enum values.
- **Study notes:** Verify revision negotiated by userspace extension when debugging unexpected match behavior.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter/xt_tcpudp.h`
- **Purpose:** UAPI structs/flags for classic xtables TCP and UDP match modules.
- **Important symbols/config:** `struct xt_tcp`, `struct xt_udp`, invert flag masks (`XT_TCP_INV_*`, `XT_UDP_INV_*`).
- **Dependencies:** `linux/types.h`; consumed by iptables match extensions.
- **Integration role:** Encodes L4 port ranges and TCP option/flags tests for kernel-side match evaluation.
- **Risks:** Flag inversion semantics are compact but easy to mis-set; TCP flag mask/compare logic is subtle when combining multiple bits.
- **Study notes:** Read `flg_mask` + `flg_cmp` as masked compare, then apply `invflags`; port ranges are inclusive `[min,max]`.

