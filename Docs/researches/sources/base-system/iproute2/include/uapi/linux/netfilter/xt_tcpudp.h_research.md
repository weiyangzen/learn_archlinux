# Research: sources/base-system/iproute2/include/uapi/linux/netfilter/xt_tcpudp.h

Source group: `group-003330-66c597932d49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/include/uapi/linux/netfilter/x_tables.h`

- **Purpose:** Core Netfilter/Xtables UAPI contract for match/target entry layout, rule iteration, counter transport, and common constants shared between userspace and kernel.
- **Important symbols/configuration:**  
  `XT_FUNCTION_MAXNAMELEN`, `XT_EXTENSION_MAXNAMELEN`, `XT_TABLE_MAXNAMELEN`;  
  `struct xt_entry_match`, `struct xt_entry_target` (userspace/kernel union views + variable payload);  
  `XT_TARGET_INIT`, `XT_ALIGN`, `_xt_align`;  
  `struct xt_standard_target`, `struct xt_error_target`;  
  verdict constants `XT_CONTINUE`, `XT_RETURN`, target names `XT_STANDARD_TARGET`, `XT_ERROR_TARGET`;  
  counter types `struct xt_counters`, `struct xt_counters_info`;  
  iterator macros `XT_MATCH_ITERATE`, `XT_ENTRY_ITERATE_CONTINUE`, `XT_ENTRY_ITERATE`, `xt_entry_foreach`, `xt_ematch_foreach`.
- **Dependencies:** `<linux/const.h>`, `<linux/types.h>`; relies on Netfilter symbols such as `NF_REPEAT`; forward references to `struct xt_match`/`xt_target`.
- **Integration role:** Foundational ABI header that extension-specific headers and rule-management code build on; provides binary layout and traversal primitives used across iptables-family rule serialization/parsing.
- **Risks:** Offset/size fields (`match_size`, `next_offset`, `target_offset`) are trust boundaries; malformed values can break iteration or parsing. ABI is alignment-sensitive (`XT_ALIGN`) and revision-sensitive; misuse of kernel-vs-user union fields can cause incompatibility.
- **Study notes:** Treat this as the canonical “wire format” for xtables entries. When reading any specific match/target header, map it back to `xt_entry_match/target` payload conventions and iterator expectations here first.

## `sources/base-system/iproute2/include/uapi/linux/netfilter/xt_set.h`

- **Purpose:** UAPI structures and flags for `xt_set` match/target integration with ipset, including multiple revisioned payload formats for compatibility.
- **Important symbols/configuration:**  
  flags `IPSET_SRC`, `IPSET_DST`, `IPSET_MATCH_INV`;  
  `struct xt_set_info_v0` (legacy + compat union);  
  revisioned match/target structs: `*_v0`, `*_v1`, `*_v2`, `*_v3`, `*_v4`;  
  added capabilities by revision include target flags/timeout (`v2+`), packet/byte counter matching (`v3/v4`), map set in target (`v3`).
- **Dependencies:** `<linux/types.h>`, `<linux/netfilter/ipset/ip_set.h>` for `ip_set_id_t`, `IPSET_DIM_MAX`, and counter-match structs.
- **Integration role:** Bridges xtables rule evaluation/actions with ipset membership and updates; revisioned structs preserve userspace/kernel compatibility across feature evolution.
- **Risks:** Highest practical risk is revision mismatch between userspace and kernel module, causing rejected rules or semantic drift. Legacy compat layout (`v0` union) and dimension/flag interpretation must match exact kernel expectations.
- **Study notes:** Read this header together with ipset UAPI (`ip_set.h`) and extension revision negotiation paths; track which revision a given toolchain emits and which kernel accepts.

## `sources/base-system/iproute2/include/uapi/linux/netfilter/xt_tcpudp.h`

- **Purpose:** UAPI match payload definitions for TCP/UDP rule matching in xtables.
- **Important symbols/configuration:**  
  `struct xt_tcp` (src/dst port ranges, TCP option, flag mask/compare, inversion flags);  
  inversion masks `XT_TCP_INV_*`, `XT_TCP_INV_MASK`;  
  `struct xt_udp` (src/dst port ranges + inversion flags);  
  inversion masks `XT_UDP_INV_*`, `XT_UDP_INV_MASK`.
- **Dependencies:** `<linux/types.h>`.
- **Integration role:** Concrete per-rule payload schema used under generic x_tables match entry framing when rules include TCP/UDP criteria.
- **Risks:** Incorrect inversion bit usage or mask validation can invert semantics unexpectedly. Port range interpretation must align with caller/kernel expectations; invalid ranges or unsupported flag combinations should be validated by higher layers.
- **Study notes:** This file is intentionally minimal: field definitions + inversion constants only. Pair with `x_tables.h` for embedding/iteration and with parser code to see how CLI options map into these structs.

