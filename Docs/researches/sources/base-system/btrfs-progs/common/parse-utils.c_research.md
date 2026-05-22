# Research: sources/base-system/btrfs-progs/common/parse-utils.c

- Purpose: Parsing/conversion utility hub for numeric ranges, sized values, checksums/compression/profile/qgroup/tree identifiers.
- Important symbols/config: `parse_u64`, `parse_u64_with_suffix`, `parse_range_*`, `parse_bg_profile`, `parse_qgroupid[_or_path]`, `parse_tree_id`, `parse_csum_type`, `parse_compress_type`, `fls64`.
- Dependencies: btrfs raid/compression/checksum constants, path-rootid lookup helper, string/message utilities, libbtrfsutil for subvolume validation.
- Integration role: Central input normalization layer for many CLI options, reducing parser duplication and inconsistency.
- Risks: Some invalid inputs trigger immediate `exit` (`parse_csum_type`, `parse_qgroupid_or_path` error path), so callers should avoid using these in library-like contexts.
- Study notes: Supports rich textual tree-id aliases (`ROOT_TREE`, `BTRFS_EXTENT_TREE_OBJECTID`, etc.) and `^`/range semantics in upstream option flows.
