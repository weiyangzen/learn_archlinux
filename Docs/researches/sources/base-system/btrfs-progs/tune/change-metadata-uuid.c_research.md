# Research: sources/base-system/btrfs-progs/tune/change-metadata-uuid.c

Source group: `group-001138-332f3c03fc64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/btrfs-progs/tune/change-csum.c`
- **Purpose:** Implements end-to-end checksum algorithm migration for Btrfs data and metadata, including crash-resume support.
- **Important symbols/configuration:** `btrfs_change_csum_type`; phased flow (`generate_new_data_csums` → `delete_old_data_csums` → `change_csum_objectids` → `change_meta_csums`); super flags `BTRFS_SUPER_FLAG_CHANGING_DATA_CSUM`/`_META_CSUM`; temp key space via `BTRFS_CSUM_CHANGE_OBJECTID`; batching thresholds `CSUM_CHANGE_BYTES_THRESHOLD` and `CSUM_CHANGE_LEAVES_THRESHOLD`; fault hooks `inject_error(...)`.
- **Dependencies:** Csum tree traversal/edit APIs (`btrfs_search_slot`, `btrfs_previous_item`, `btrfs_del_items`), transaction APIs, raw read/write helpers, extent-tree scans for metadata blocks, checksum helpers (`btrfs_csum_data`, `btrfs_csum_file_block`).
- **Integration role:** Backend for `btrfstune --csum` (experimental path in `main.c`), with explicit precondition checks (no log replay pending, no balance/dev-replace in unsafe states, no extent-tree-v2 support).
- **Risks:** Long multi-transaction mutation window; resume logic is complex and easy to get wrong at state boundaries; metadata rewrite temporarily disables automatic csum verification (`skip_csum_check`); any bug can cause unrecoverable fs corruption.
- **Study notes:** Read this as a state machine keyed by super flags + csum item objectids; verify each phase’s idempotency and resume entry conditions first.

## `sources/base-system/btrfs-progs/tune/change-metadata-uuid.c`
- **Purpose:** Lightweight FSID change path that preserves old fsid in `metadata_uuid` (incompat feature flow).
- **Important symbols/configuration:** `set_metadata_uuid`; unfinished-state detector `check_unfinished_metadata_uuid`; super flag `BTRFS_SUPER_FLAG_CHANGING_FSID_V2`; incompat bit `BTRFS_FEATURE_INCOMPAT_METADATA_UUID`.
- **Dependencies:** Transaction commit boundaries for two-step update, UUID parsing/generation (`libuuid`), superblock and root-node UUID fields.
- **Integration role:** Called by `btrfstune -m/-M` from `main.c`.
- **Risks:** Current implementation appears partial/incomplete in this snippet (step-2 comments mention copying metadata uuid but no explicit tree-wide rewrite shown); behavior depends on consistency between super and tree-root fields.
- **Study notes:** Compare against kernel/progs expected metadata_uuid semantics; validate that all required on-disk UUID fields are updated in final commit path.

## `sources/base-system/btrfs-progs/tune/change-uuid.c`
- **Purpose:** Full filesystem UUID rewrite (`fsid`) across superblocks, metadata block headers, and device items, with resume capability.
- **Important symbols/configuration:** `change_uuid`; prep/finalize helpers `change_fsid_prepare`/`change_fsid_done`; super flag `BTRFS_SUPER_FLAG_CHANGING_FSID`; resume detector `check_unfinished_fsid_change`; per-tree mutators `change_extent_tree_uuid`, `change_chunk_tree_uuid`.
- **Dependencies:** Tree iteration over extent/chunk roots, direct tree block writes (`write_tree_block`), super writes (`write_all_supers`), UUID utilities.
- **Integration role:** Called by `btrfstune -u/-U`; used for full rewrite when metadata_uuid mode is not active.
- **Risks:** No transaction around bulk metadata/chunk rewrites (intentional for space pressure), so interruption handling correctness is critical; partial writes rely on CHANGING_FSID recovery logic.
- **Study notes:** Trace persisted recovery anchors: super `fsid`, CHANGING_FSID flag, and chunk-tree UUID in root node.

## `sources/base-system/btrfs-progs/tune/convert-bgt.c`
- **Purpose:** Bidirectional conversion between extent-tree-managed block groups and dedicated block-group-tree feature.
- **Important symbols/configuration:** `convert_to_bg_tree`, `convert_to_extent_tree`; batching constant `BLOCK_GROUP_BATCH`; progress marker `fs_info->last_converted_bg_bytenr`; super flag `BTRFS_SUPER_FLAG_CHANGING_BG_TREE`; compat-ro bit `BTRFS_FEATURE_COMPAT_RO_BLOCK_GROUP_TREE`; also sets `NO_HOLES` incompat during enable path.
- **Dependencies:** Transactions, root create/delete APIs, cache-extent iteration of block groups, `btrfs_convert_one_bg`.
- **Integration role:** Backend for `--convert-to-block-group-tree` and `--convert-from-block-group-tree`.
- **Risks:** Mid-conversion interruption requires accurate resume from `last_converted_bg_bytenr`; conversion order is reverse by bytenr; extent-tree rollback path assumes empty bg tree before root deletion.
- **Study notes:** Verify invariants around feature bits/flags at each commit point; inspect `btrfs_convert_one_bg` for data movement guarantees.

## `sources/base-system/btrfs-progs/tune/convert-remap-tree.c`
- **Purpose:** Converts filesystem to remap-tree feature by replacing data reloc tree, creating remap root, and extending block-group items to v2 format.
- **Important symbols/configuration:** `convert_to_remap_tree`; helpers `remove_data_reloc_tree`, `create_remap_tree`, `extend_block_group_items`; sets incompat flag `BTRFS_FEATURE_INCOMPAT_REMAP_TREE`.
- **Dependencies:** Root lookup/create/delete APIs, chunk/block-group allocation helpers, item extension (`btrfs_extend_item`) over block-group tree.
- **Integration role:** Experimental conversion path behind `--convert-to-remap-tree`; `main.c` ensures required prerequisites (block-group-tree and free-space-tree).
- **Risks:** Assumes reloc tree is leaf-level (`assert(level==0)`); in-place item growth across block-group items is high-risk metadata surgery; failure after partial extension needs transaction rollback correctness.
- **Study notes:** Check on-disk struct compatibility between `btrfs_block_group_item` and `_v2`; ensure all readers tolerate v2 fields once incompat bit is set.

## `sources/base-system/btrfs-progs/tune/main.c`
- **Purpose:** CLI entrypoint for `btrfstune`; validates constraints and dispatches one tuning operation per invocation.
- **Important symbols/configuration:** Option-group exclusivity via `btrfstune_cmd_groups`; open flags (`OPEN_CTREE_*`), mount checks, missing-device safeguards; dependency auto-enablement for remap-tree (`to_bg_tree`, `to_fst`); experimental `--csum` and remap paths guarded by `#if EXPERIMENTAL`.
- **Dependencies:** Device/mount probing, UUID parsing/uniqueness checks, transaction-backed feature mutators in other tune modules, interactive `ask_user` safety prompts.
- **Integration role:** Orchestrates all tune submodules (`change-uuid`, `change-metadata-uuid`, `change-csum`, conversions, quota, seeding).
- **Risks:** Complex option interaction; some checks are safety-critical (mounted state, running replace/balance, missing devices); mistakes in group logic could allow conflicting operations.
- **Study notes:** Treat as policy layer: first parse/group validation, then environment validation, then operation-specific guards.

## `sources/base-system/btrfs-progs/tune/quota.c`
- **Purpose:** Enables/removes quota structures, including simple quota mode, and cleans extent owner refs when removing simple quota.
- **Important symbols/configuration:** `enable_quota`, `remove_squota`; root operations on `BTRFS_QUOTA_TREE_OBJECTID`; qgroup status flags (`BTRFS_QGROUP_STATUS_FLAG_ON`, `_SIMPLE_MODE`, `_INCONSISTENT`); incompat bit `BTRFS_FEATURE_INCOMPAT_SIMPLE_QUOTA`; low-level leaf mutator `shift_leaf_data`.
- **Dependencies:** Quota root create/delete, qgroup item insertion, extent-tree scanning and inline-ref rewriting, transaction APIs.
- **Integration role:** Called by `--enable-simple-quota` and `--remove-simple-quota`.
- **Risks:** `remove_owner_refs` does in-place leaf data shifting; any offset/size bug can corrupt extent items; assumes inline ref layout correctness.
- **Study notes:** Review `shift_leaf_data` carefully with leaf layout diagrams; confirm all affected offsets/sizes/generation updates are consistent.

## `sources/base-system/btrfs-progs/tune/seeding.c`
- **Purpose:** Sets or clears the superblock seeding flag with minimal transactional update.
- **Important symbols/configuration:** `update_seeding_flag`; checks `BTRFS_SUPER_FLAG_SEEDING`; refuses set when log tree dirty (`btrfs_super_log_root`).
- **Dependencies:** Super flag accessors and single transaction commit.
- **Integration role:** Backend for `-S <0|1>`; safety prompt/force behavior handled in `main.c`.
- **Risks:** Clearing seed can break derived-device mountability (warned by caller); function uses `BUG_ON(IS_ERR(trans))`, so start-transaction failure is fatal path.
- **Study notes:** Keep in mind policy is split: user confirmation in CLI, on-disk mutation here.

## `sources/base-system/btrfs-progs/tune/tune.h`
- **Purpose:** Public interface for tune module operations.
- **Important symbols/configuration:** Prototypes for seeding, fsid/metadata_uuid changes, block-group/extent conversion, checksum conversion, quota operations, remap-tree conversion.
- **Dependencies:** Forward declarations of `btrfs_root`/`btrfs_fs_info`; shared include glue for tune subcommands.
- **Integration role:** Contract between `main.c` dispatcher and implementation units.
- **Risks:** API drift risk if signatures/semantics change without synchronized updates across modules.
- **Study notes:** Use this header as the high-level operation map before diving into per-file internals.

