# Research: sources/base-system/btrfs-progs/check/qgroup-verify.c

## Purpose
Implements offline qgroup verification and targeted qgroup repair for `btrfs check`/`mkfs` flows. It reconstructs extent ownership from extent/backref metadata, recomputes referenced and exclusive byte counters per qgroup, compares against on-disk quota items, reports differences, and can write corrected quota info/status items.

## Important symbols and configuration
- Global state:
- `static struct counts_tree counts`: qgroup inventory and status bits (`rescan_running`, `qgroup_inconsist`, `simple`, `enable_gen`, `scan_progress`).
- `static struct rb_root by_bytenr`: ref graph keyed by `(bytenr,parent,root)`.
- `static struct ulist *tree_blocks`: interior tree blocks used to infer implied refs.
- `static LIST_HEAD(bad_qgroups)`: qgroups whose computed counters differ from disk values.
- `static u64 *qgroup_item_count`: optional external progress counter set by `qgroup_set_item_count_ptr()`.
- Core verification/repair APIs:
- `int qgroup_verify_all(struct btrfs_fs_info *info)`: main verifier; returns `<0` fatal, `0` clean/skip, `1` mismatch.
- `void report_qgroups(int all)`: prints all or only meaningful mismatches, considering rescan/inconsistent status bits.
- `int repair_qgroups(struct btrfs_fs_info *info, int *repaired, bool silent)`: updates bad qgroup items and qgroup status item.
- `int print_extent_state(struct btrfs_fs_info *info, u64 subvol)`: debugging report of extents and resolved root sets for one subvolume.
- Parsing/accounting helpers:
- `scan_extents()`, `add_inline_refs()`, `add_keyed_ref()`: ingest extent items and refs.
- `map_implied_refs()`, `add_refs_for_implied()`, `travel_tree()`: account implied refs for interior nodes.
- `account_all_refs()`, `account_one_extent()`, `find_parent_roots()`: root resolution and per-qgroup byte accounting.
- Quota-tree loaders:
- `load_quota_info()`: two-pass read of qgroup info/status and relations.
- `read_qgroup_status()`, `add_qgroup_relation()`, `alloc_count()`.

## Dependencies
- Internal kernel-shared interfaces: `ctree`, `disk-io`, `extent_io`, `transaction`, `tree-checker`, `ulist`, btrfs accessors.
- Generic containers: RB-tree and linked-list helpers (`kernel-lib/rbtree`, `list`).
- Repair integration: `check/repair.h` for shared repair helpers.
- Messaging/error surface: `common/messages.h`.

## Integration role
- Called from `check/main.c` for qgroup verification/report/repair lifecycle, and for extent-state debugging mode.
- Also used by `mkfs/main.c` to verify+repair generated qgroup metadata.
- Maintains in-memory mismatch list (`bad_qgroups`) consumed by `repair_qgroups()` later in the same run.
- `free_qgroup_counts()` is the cleanup counterpart expected by caller after reporting/repair.

## Risks and edge cases
- Heavy memory/CPU footprint: builds full ref graph across all block groups; can be expensive on large filesystems.
- Deep recursive resolution (`find_parent_roots`, `resolve_one_root`, `travel_tree`) is sensitive to malformed backrefs; code has loop handling for reloc self-parent, but fuzz history indicates this area is fragile.
- Global mutable state (`counts`, `bad_qgroups`, `by_bytenr`, `tree_blocks`, sequence counters) means strict call ordering and cleanup are required; unsafe for concurrent use.
- Repair path commits transactions even when lookup failures occur in some branches, so callers rely on return codes for success semantics rather than transactional all-or-nothing behavior.
- Simple quota mode diverges from classic implied-ref path; regressions can appear if mode detection (`SIMPLE_QUOTA`) or `enable_gen` logic changes.

## Study notes
- Verification pipeline:
1. `load_quota_info()` loads qgroup expected values and topology.
2. `scan_extents()` records all explicit refs and interior blocks.
3. Non-simple mode: `map_implied_refs()` + `account_all_refs()` resolve full root sets.
4. Compare computed vs disk counters; populate `bad_qgroups`.
- Accounting model:
- `referenced` increments for each qgroup touched by any root of an extent.
- `exclusive` increments when a qgroup is referenced by all resolved roots for that extent in the local accounting pass.
- Repair model:
- `repair_qgroup_info()` rewrites rfer/excl fields and generation for each bad qgroup.
- `repair_qgroup_status()` clears rescan, sets ON (+SIMPLE flag if needed), updates generation/version.
