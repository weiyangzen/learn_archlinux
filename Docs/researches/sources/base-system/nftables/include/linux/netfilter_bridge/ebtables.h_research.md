# Research: sources/base-system/nftables/include/linux/netfilter_bridge/ebtables.h

Source group: `group-004171-ae36822404bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/include/linux/netfilter_bridge/ebtables.h`

### Purpose
Defines the core ABI/data layout for bridge netfilter `ebtables`: table replacement payloads, chain/rule record formats, verdict constants, and traversal macros used by kernel/userspace code handling Ethernet bridge filtering rules.

### Important symbols and configuration
- `EBT_*_MAXNAMELEN` (`32`): fixed-size names for tables/chains/functions.
- Verdict constants: `EBT_ACCEPT`, `EBT_DROP`, `EBT_CONTINUE`, `EBT_RETURN` (negative ints); `EBT_VERDICT_BITS` reserves low 4 bits for verdict packing/compat.
- Rule/chain/table structures:
  - `struct ebt_replace` / `struct ebt_replace_kernel`: top-level table update blob (hooks, entry bytes, counters).
  - `struct ebt_entries`: chain header block (`policy`, `nentries`, `counter_offset`).
  - `struct ebt_entry`: one rule (match criteria, offsets to match/watcher/target segments).
  - `struct ebt_entry_match`, `ebt_entry_watcher`, `ebt_entry_target`: variable-length extension records with name-or-pointer union.
  - `struct ebt_standard_target`: standard target + `verdict`.
- Bitmasks/inversion flags:
  - Match presence flags (`EBT_NOPROTO`, `EBT_802_3`, `EBT_SOURCEMAC`, `EBT_DESTMAC`, plus `EBT_ENTRY_OR_ENTRIES` hack bit).
  - Inversion flags (`EBT_IPROTO`, `EBT_IIN`, `EBT_IOUT`, `EBT_ISOURCE`, `EBT_IDEST`, `EBT_ILOGICALIN`, `EBT_ILOGICALOUT`).
- Sockopt control IDs:
  - Set path: `EBT_SO_SET_ENTRIES`, `EBT_SO_SET_COUNTERS`.
  - Get path: `EBT_SO_GET_INFO`, `EBT_SO_GET_ENTRIES`, init variants.
- Iteration macros:
  - `EBT_MATCH_ITERATE`, `EBT_WATCHER_ITERATE`, `EBT_ENTRY_ITERATE` walk packed variable-length blobs and return `-EINVAL` on size/offset mismatch.

### Dependencies
- Includes `<linux/netfilter_bridge.h>`.
- Uses networking/kernel types/macros from surrounding headers (`NF_BR_NUMHOOKS`, `IFNAMSIZ`, `ETH_ALEN`, `__be16`, `-EINVAL`).
- Forward-depends on xtables objects via `struct xt_match` and `struct xt_target`.

### Integration role
Acts as the shared contract for:
- Parsing and constructing ebtables rule blobs.
- Mapping bridge hooks to chain entry points.
- Iterating match/watcher/target extensions safely by offset fields.
- Exchanging table state and counters between userspace and kernel via sockopt IDs.

### Risks and sharp edges
- Packed variable-length layout is offset-driven; malformed `*_offset`/`*_size` can break parsing, hence strict iterator end checks.
- `EBT_ENTRY_OR_ENTRIES` “hack” means traversal depends on sentinel semantics (`bitmask==0` path in `EBT_ENTRY_ITERATE`).
- Name-pointer unions in extension structs require correct phase usage (userspace name vs kernel pointer).
- ABI-sensitive alignment/flexible-array patterns (`data[0]`, `__attribute__((aligned(...)))`) are fragile across toolchains/ports.

### Study notes
- Read this header together with implementation that validates `next_offset/watchers_offset/target_offset`.
- Track the rule layout in order: `ebt_entry` -> matches -> watchers -> target.
- Compare set/get sockopt paths with userspace tooling to understand replacement lifecycle and counter handoff.

