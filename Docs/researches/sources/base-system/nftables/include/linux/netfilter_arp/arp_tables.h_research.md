# Research: sources/base-system/nftables/include/linux/netfilter_arp/arp_tables.h

Source group: `group-004170-387392927be6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/include/linux/netfilter_arp/arp_tables.h`

### Purpose
Defines the UAPI/kernel ABI data structures and constants for ARP packet filtering rules in the `arptables`/x_tables stack. It specifies rule layout, match fields, table replacement/get APIs, and socket option control IDs used to manage ARP firewall tables.

### Important symbols and configuration
- Type/alias bridge to x_tables:
  - `ARPT_FUNCTION_MAXNAMELEN`, `ARPT_TABLE_MAXNAMELEN`
  - `arpt_entry_target`, `arpt_standard_target`, `arpt_error_target`
  - `ARPT_CONTINUE`, `ARPT_RETURN`
  - `ARPT_ENTRY_ITERATE(...)`
- ARP match model:
  - `struct arpt_arp`: src/tgt IP + masks, hardware/protocol/opcode fields + masks, iface names/masks, dev addr fields, flags/inversion bits.
  - Endianness contract in header comment:
    - network byte order: IPs, masks, `arpop`, `arpop_mask`
    - host byte order: flags
- Rule container:
  - `struct arpt_entry`: fixed header + variable `elems[0]` region (matches then target), with `target_offset`, `next_offset`, `counters`.
  - `arpt_get_target()` computes target pointer from `target_offset`.
- Inversion/flags:
  - `ARPT_INV_*` bit flags and `ARPT_INV_MASK` (`0x03FF`).
  - `ARPT_F_MASK` currently `0x00` (no general flags defined).
- Setsockopt/getsockopt controls (`ARPT_BASE_CTL = 96`):
  - set: `ARPT_SO_SET_REPLACE`, `ARPT_SO_SET_ADD_COUNTERS`
  - get: `ARPT_SO_GET_INFO`, `ARPT_SO_GET_ENTRIES`, `ARPT_SO_GET_REVISION_TARGET`
- Userspace-kernel exchange structs:
  - `arpt_getinfo`, `arpt_replace`, `arpt_get_entries`.

### Dependencies
- `<linux/types.h>` for fixed-size kernel types.
- `<linux/netfilter_arp.h>` for ARP netfilter hook constants (`NF_ARP_NUMHOOKS`).
- `<linux/netfilter/x_tables.h>` for shared xtables types/macros (`xt_counters`, target structs, iterate macros, name lengths).

### Integration role
Acts as the contract layer between:
- userspace rule managers (`arptables`-style tooling via socket options),
- kernel ARP table implementation in netfilter,
- and common x_tables infrastructure for match/target extension handling.
It aligns ARP-specific matching fields with generic x_tables rule traversal and target dispatch.

### Risks and gotchas
- ABI fragility: variable-length trailing arrays (`entries[0]`, `elems[0]`) rely on exact offset/size correctness.
- Endianness mismatch can silently break rule matching.
- Comment warns padding must be zeroed; uninitialized padding risks kernel/userspace mismatch or validation failures.
- `ARPT_DEV_ADDR_LEN_MAX` fixed at 16; assumptions about hardware address lengths must respect this cap.
- `ARPT_INV_MASK` bounds valid inversion bits; unchecked extra bits may be rejected.

### Study notes
- Compare `struct arpt_entry` layout with `xt_entry_*` expectations to understand match/target packing.
- Trace how `ARPT_SO_SET_REPLACE` and `ARPT_SO_GET_ENTRIES` payloads are serialized/deserialized in kernel netfilter ARP table code.
- Review how `NF_ARP_NUMHOOKS`, `hook_entry[]`, and `underflow[]` map to ARP netfilter hook chain control flow.

