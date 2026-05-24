# Research: sources/base-system/iproute2/include/uapi/linux/tc_ematch/tc_em_nbyte.h

Source group: `group-003335-2482f35738e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/include/uapi/linux/tc_ematch/tc_em_cmp.h`

**Purpose**
Defines UAPI layout for the `cmp` traffic-control ematch: compare packet-derived data (with offset/mask/alignment/layer controls) against a value.

**Important symbols / configuration**
- `struct tcf_em_cmp`
  - `val`, `mask`: comparison target and bitmask.
  - `off`: byte offset for data extraction.
  - bitfields:
    - `align:4` (`TCF_EM_ALIGN_U8/U16/U32`)
    - `flags:4` (includes `TCF_EM_CMP_TRANS`)
    - `layer:4` (packet layer selector, semantic defined in tc ematch core)
    - `opnd:4` (operand/operator encoding from classifier framework).
- `TCF_EM_CMP_TRANS`: transform flag bit (consumer interprets this during match eval).

**Dependencies**
- `<linux/types.h>` for fixed-width ABI types.
- `<linux/pkt_cls.h>` for tc/classifier shared constants and ematch framework types.

**Integration role**
Used by userspace (`tc`) and kernel classifier ematch code via netlink-encoded attributes; strict struct shape is part of stable userspace/kernel ABI.

**Risks**
- Bitfield packing is ABI-sensitive; compiler/layout assumptions must match kernel UAPI expectations.
- `off`/`align` misuse can cause invalid header reads or mismatched comparisons.
- `flags/opnd/layer` meaning is cross-file/cross-module; partial understanding here can lead to wrong rule construction.

**Study notes**
Track where `tcf_em_cmp` is serialized/deserialized in tc and kernel ematch evaluator to confirm exact operator and layer semantics.

---

## `sources/base-system/iproute2/include/uapi/linux/tc_ematch/tc_em_ipt.h`

**Purpose**
Defines netlink attribute IDs for iptables-based tc ematch integration (`ipt` ematch).

**Important symbols / configuration**
- `enum` `TCA_EM_IPT_*` attribute keys:
  - hook (`TCA_EM_IPT_HOOK`)
  - xtables match name/revision (`MATCH_NAME`, `MATCH_REVISION`)
  - nf protocol family (`NFPROTO`)
  - opaque match payload (`MATCH_DATA`)
- `TCA_EM_IPT_MAX`: highest valid attribute ID.

**Dependencies**
- `<linux/types.h>`, `<linux/pkt_cls.h>` for common UAPI classifier context.

**Integration role**
Acts as attribute contract for netlink messages between `tc` userspace and kernel parser for ipt ematch options.

**Risks**
- Enum order is ABI; inserting/reordering breaks compatibility.
- `MATCH_DATA` is opaque and match-module-specific; validation burden sits in kernel-side consumer.
- Requires alignment with xtables/nfproto expectations across subsystems.

**Study notes**
Correlate each `TCA_EM_IPT_*` key with nla policy and parser code in tc and kernel to understand required/optional fields and failure modes.

---

## `sources/base-system/iproute2/include/uapi/linux/tc_ematch/tc_em_meta.h`

**Purpose**
Defines UAPI for metadata-based ematch (`meta`): compare packet/socket/system metadata fields rather than raw bytes.

**Important symbols / configuration**
- Netlink attrs: `TCA_EM_META_HDR`, `LVALUE`, `RVALUE`.
- `struct tcf_meta_val`:
  - `kind` encodes type + id.
  - `shift`, `op` define extraction/operation behavior.
- Kind helpers:
  - `TCF_META_TYPE_MASK`, `TCF_META_TYPE(kind)`
  - `TCF_META_ID_MASK`, `TCF_META_ID(kind)`
- Meta types: `TCF_META_TYPE_VAR`, `TCF_META_TYPE_INT`.
- Extensive `TCF_META_ID_*` catalog:
  - generic packet fields (`PROTOCOL`, `PKTLEN`, `NFMARK`, etc.)
  - socket-state fields (`SK_*`) including queue/buffer/timeouts/etc.
  - note reserved ABI entry `__TCF_META_ID_SK_ROUTE_CAPS` (comment says unimplemented but ABI-exposed).
- `struct tcf_meta_hdr` groups `left` and `right` operands.

**Dependencies**
- `<linux/types.h>`, `<linux/pkt_cls.h>`.

**Integration role**
Core type/ID registry for meta ematch expression construction and evaluation across userspace and kernel.

**Risks**
- `kind` bit-encoding must be handled exactly; bad masking yields wrong field/type.
- Some IDs may depend on runtime socket context and can be unavailable/expensive.
- ABI permanence: even unimplemented IDs cannot be removed once exposed.

**Study notes**
Map each `TCF_META_ID_*` to its evaluator implementation to classify:
1. always-available vs context-dependent,
2. cost of retrieval,
3. error/default behavior when data is missing.

---

## `sources/base-system/iproute2/include/uapi/linux/tc_ematch/tc_em_nbyte.h`

**Purpose**
Defines UAPI structure for `nbyte` ematch, which matches an arbitrary byte range from packet data.

**Important symbols / configuration**
- `struct tcf_em_nbyte`
  - `off`: extraction offset.
  - `len:12`: byte length (12-bit packed field).
  - `layer:4`: packet layer selector.

**Dependencies**
- `<linux/types.h>`, `<linux/pkt_cls.h>`.

**Integration role**
Shared ABI struct for userspace rule creation and kernel ematch evaluation of byte-slice comparisons.

**Risks**
- `len` capped by 12-bit width; callers must enforce bounds.
- Bitfield packing/endian/compiler behavior is critical for ABI correctness.
- Invalid `off/layer/len` combinations can point outside intended headers/payload.

**Study notes**
Review consumer code to determine max effective `len`, bounds checks, and how `layer` rebases `off` against L2/L3/L4 parsing state.

