# Research: sources/base-system/iproute2/include/uapi/linux/tc_act/tc_tunnel_key.h

Source group: `group-003334-1e948cac4cfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_bpf.h`
- **Purpose:** UAPI definition for TC `bpf` action metadata exchanged via netlink.
- **Key symbols/config:** `struct tc_act_bpf { tc_gen; }`; attribute IDs `TCA_ACT_BPF_*` include program FD (`_FD`), name (`_NAME`), tag (`_TAG`), id (`_ID`), raw ops blob (`_OPS/_OPS_LEN`), and timing (`_TM`).
- **Dependencies:** `<linux/pkt_cls.h>` for `tc_gen` and shared TC action conventions.
- **Integration role:** Contract between kernel TC action implementation and userspace (`iproute2`) for creating/querying BPF action instances.
- **Risks/study notes:** Attr parsing must track `TCA_ACT_BPF_MAX`; mixed identifier modes (FD/name/tag/id) can lead to ambiguous configuration if tooling does not enforce precedence.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_connmark.h`
- **Purpose:** UAPI for TC `connmark` action parameters.
- **Key symbols/config:** `struct tc_connmark { tc_gen; __u16 zone; }`; attrs: `_PARMS`, `_TM`, `_PAD`.
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`.
- **Integration role:** Carries conntrack zone selection so action can copy/use connection mark context.
- **Risks/study notes:** Zone width is 16-bit; callers need consistent zone mapping across pipeline components.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_csum.h`
- **Purpose:** UAPI for checksum-fixup action.
- **Key symbols/config:** `struct tc_csum { tc_gen; __u32 update_flags; }`; flag bits for IPv4 header and L4 families (`TCP`, `UDP`, `SCTP`, etc.).
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`.
- **Integration role:** Declares which checksums to recompute after packet mutation actions.
- **Risks/study notes:** Wrong flag combinations can leave packet/checksum inconsistent; review action order when combined with `pedit`, NAT, VLAN/MPLS edits.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_ct.h`
- **Purpose:** UAPI for conntrack (`ct`) action including commit/clear/NAT behavior.
- **Key symbols/config:** `TCA_CT_*` attrs for zone, mark(+mask), labels(+mask), NAT address/port ranges (IPv4/IPv6), helper triplet (name/family/proto); action bits `TCA_CT_ACT_*` (`COMMIT`, `FORCE`, `CLEAR`, `NAT`, `NAT_SRC`, `NAT_DST`); `struct tc_ct { tc_gen; }`.
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`.
- **Integration role:** Central TC hook to interact with conntrack state and optional NAT/helper metadata.
- **Risks/study notes:** Multiple optional attrs create high validation complexity; mask semantics and NAT range bounds are key correctness points.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_ctinfo.h`
- **Purpose:** UAPI for `ctinfo` action (deriving packet metadata from conntrack state).
- **Key symbols/config:** `struct tc_ctinfo { tc_gen; }`; attrs for action/zone and masks (`DSCP_MASK`, `DSCP_STATEMASK`, `CPMARK_MASK`) plus stats counters (`DSCP_SET/ERROR`, `CPMARK_SET`).
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`.
- **Integration role:** Exposes mask-based policy and runtime counters to userspace.
- **Risks/study notes:** Bitmask interpretation is critical; stats attrs suggest readback paths should be handled distinctly from config paths.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_defact.h`
- **Purpose:** UAPI for `defact` action shell.
- **Key symbols/config:** `struct tc_defact { tc_gen; }`; attrs include `_PARMS`, `_DATA`, `_TM`.
- **Dependencies:** `<linux/pkt_cls.h>`.
- **Integration role:** Generic/default action container with extra data payload channel (`TCA_DEF_DATA`).
- **Risks/study notes:** `_DATA` is loosely typed at this layer; dependent code must enforce format/versioning.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_gact.h`
- **Purpose:** UAPI for generic action (`gact`) and probabilistic variant.
- **Key symbols/config:** `struct tc_gact { tc_gen; }`; `struct tc_gact_p` with `ptype`, `pval`, `paction`; probability mode constants `PGACT_*`; attrs include `_PROB`.
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`.
- **Integration role:** Baseline TC terminal/continuation action, optionally randomized/deterministic drop/act behavior.
- **Risks/study notes:** Probabilistic semantics depend on `ptype/pval` interpretation; verify userspace/kernel agreement on units/range.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_gate.h`
- **Purpose:** UAPI for time-aware `gate` action (scheduled open/close entries).
- **Key symbols/config:** `struct tc_gate { tc_gen; }`; nested entry attrs (`INDEX`, `GATE`, `INTERVAL`, `IPV`, `MAX_OCTETS`), entry-list container attrs, schedule attrs (`BASE_TIME`, `CYCLE_TIME`, `CYCLE_TIME_EXT`), plus `PRIORITY`, `FLAGS`, `CLOCKID`.
- **Dependencies:** `<linux/pkt_cls.h>`.
- **Integration role:** Represents per-entry gate control list and global timing parameters for TSN-like scheduling.
- **Risks/study notes:** Timebase/clock alignment is a major failure mode; nested netlink layout increases parser fragility.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_ife.h`
- **Purpose:** UAPI for IFE (in-band flow encapsulation) encode/decode action.
- **Key symbols/config:** `IFE_ENCODE`/`IFE_DECODE`; `struct tc_ife { tc_gen; __u16 flags; }`; attrs for DMAC/SMAC/type and metadata list (`TCA_IFE_METALST`).
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`, `<linux/ife.h>`.
- **Integration role:** Defines wire/control knobs for adding/removing IFE metadata around packets.
- **Risks/study notes:** Comment notes unresolved accounting detail (“total bytes consumed”); may indicate edge-case ambiguity in decode/parse behavior.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_mirred.h`
- **Purpose:** UAPI for mirror/redirect action.
- **Key symbols/config:** direction+mode constants (`TCA_EGRESS_REDIR`, `TCA_EGRESS_MIRROR`, `TCA_INGRESS_REDIR`, `TCA_INGRESS_MIRROR`); `struct tc_mirred { tc_gen; int eaction; __u32 ifindex; }`; optional `TCA_MIRRED_BLOCKID`.
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`.
- **Integration role:** Sends packet copy or redirect to interface/block target in TC pipeline.
- **Risks/study notes:** Interface index validity/lifecycle is external; ingress/egress confusion can create loops or unexpected forwarding.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_mpls.h`
- **Purpose:** UAPI for MPLS action operations.
- **Key symbols/config:** action constants (`POP`, `PUSH`, `MODIFY`, `DEC_TTL`, `MAC_PUSH`); `struct tc_mpls { tc_gen; int m_action; }`; attrs for proto, label (20-bit usage), TC(3-bit), TTL(non-zero), BOS.
- **Dependencies:** `<linux/pkt_cls.h>`.
- **Integration role:** Provides MPLS header manipulation controls for TC data path.
- **Risks/study notes:** Bit-width constraints are documented in comments and must be enforced by callers; invalid TTL/BOS usage is a likely config error.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_nat.h`
- **Purpose:** UAPI for TC NAT action (IPv4 address rewrite-oriented from shown fields).
- **Key symbols/config:** `struct tc_nat { tc_gen; __be32 old_addr; __be32 new_addr; __be32 mask; __u32 flags; }`; `TCA_NAT_FLAG_EGRESS`; attrs `_PARMS/_TM/_PAD`.
- **Dependencies:** `<linux/pkt_cls.h>`, `<linux/types.h>`.
- **Integration role:** Supplies address/mask rewrite tuple and direction flag to NAT action.
- **Risks/study notes:** Endianness (`__be32`) must be preserved; mask misuse can over/under-translate traffic.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_pedit.h`
- **Purpose:** UAPI for packet editor (`pedit`) action.
- **Key symbols/config:** attrs for base parms and extended key encoding (`_PARMS_EX`, `_KEYS_EX`, `_KEY_EX`); extended key fields `HTYPE` and `CMD`; enums for header type (`NETWORK/ETH/IP4/IP6/TCP/UDP`) and command (`SET`, `ADD`); `struct tc_pedit_key`; `struct tc_pedit_sel` with flexible array `keys[] __counted_by(nkeys)`.
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`.
- **Integration role:** Declarative packet field edits, including protocol-relative targeting via header type.
- **Risks/study notes:** Flexible-array sizing and `nkeys` consistency are safety-critical; legacy “network-relative offset” mode is a compatibility edge case.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_sample.h`
- **Purpose:** UAPI for traffic sampling action.
- **Key symbols/config:** `struct tc_sample { tc_gen; }`; attrs include sampling `RATE`, `TRUNC_SIZE`, `PSAMPLE_GROUP`.
- **Dependencies:** `<linux/types.h>`, `<linux/pkt_cls.h>`, `<linux/if_ether.h>`.
- **Integration role:** Configures per-packet sampling and export group linkage.
- **Risks/study notes:** Sampling rate/truncation trade off observability vs overhead; group id coordination is external.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_skbedit.h`
- **Purpose:** UAPI for `skbedit` action (editing skb metadata fields).
- **Key symbols/config:** feature flags `SKBEDIT_F_*` (priority, queue mapping, mark, ptype, mask, DS-field inherit, txq skbhash); attrs for priority/queue mapping/mark/ptype/mask/flags and queue mapping max.
- **Dependencies:** `<linux/pkt_cls.h>`.
- **Integration role:** Metadata mutation action used to steer scheduling, classification, and transmit queue behavior.
- **Risks/study notes:** Field interactions can be nontrivial (e.g., queue mapping vs txq hash behavior); ensure flag+attr coherence.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_skbmod.h`
- **Purpose:** UAPI for `skbmod` action (L2 header modifications).
- **Key symbols/config:** flags `SKBMOD_F_DMAC/SMAC/ETYPE/SWAPMAC/ECN`; `struct tc_skbmod { tc_gen; __u64 flags; }`; attrs for DMAC/SMAC/ETYPE.
- **Dependencies:** `<linux/pkt_cls.h>`.
- **Integration role:** Encodes requested skb header modifications with bitmask-driven enablement.
- **Risks/study notes:** `flags` is 64-bit while current defines are low bits; future extension likely, so code should avoid narrow assumptions.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_tunnel_key.h`
- **Purpose:** UAPI for tunnel key set/release action and encapsulation options.
- **Key symbols/config:** action constants `TCA_TUNNEL_KEY_ACT_SET/RELEASE`; `struct tc_tunnel_key { tc_gen; int t_action; }`; attrs for encap src/dst (v4/v6), key id, dst port, checksum/frag flags, TOS/TTL, and nested options; nested option namespaces for Geneve, VXLAN(GBP), ERSPAN(ver/index/dir/hwid).
- **Dependencies:** `<linux/pkt_cls.h>`.
- **Integration role:** Canonical TC control surface for setting skb tunnel metadata consumed by encapsulation devices/paths.
- **Risks/study notes:** Deeply nested attrs and protocol-specific option blocks require strict validation; endian-specific integer types must be handled correctly.

### `sources/base-system/iproute2/include/uapi/linux/tc_act/tc_vlan.h`
- **Purpose:** UAPI for VLAN/Ethernet tag operations in TC action layer.
- **Key symbols/config:** action constants (`POP`, `PUSH`, `MODIFY`, `POP_ETH`, `PUSH_ETH`); `struct tc_vlan { tc_gen; int v_action; }`; attrs for VLAN ID, protocol, priority, and pushed Ethernet src/dst.
- **Dependencies:** `<linux/pkt_cls.h>`.
- **Integration role:** Describes VLAN header manipulations and optional L2 push fields for packet transformation stages.
- **Risks/study notes:** Action-specific attr validity is implicit (not enforced in header); callers should validate which attrs apply to each `v_action`.

