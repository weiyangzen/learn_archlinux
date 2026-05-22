# Research: sources/base-system/btrfs-progs/common/fsfeatures.c

- Purpose: Feature policy engine for mkfs/runtime feature parsing, listing, validation, and kernel compatibility checks.
- Important symbols/config: feature tables (`mkfs_features`, `runtime_features`) with compat/safe/default versions, parsers (`btrfs_parse_*_features`), stringification, `btrfs_check_sectorsize`, `btrfs_check_nodesize`, `btrfs_tree_search_ioctl` version shim.
- Dependencies: kernel version/sysfs probing, btrfs feature flags, tree-search ioctl wrappers, string/sysfs/message utilities.
- Integration role: Governs which features can be enabled, how user feature strings map to bitmasks, and what warnings/errors are emitted for host/kernel constraints.
- Risks: Statically encoded version policy can drift from kernel reality; parsing accepts aliases and negation (`^feature`), which must stay synchronized with docs and behavior.
- Study notes: Includes safety assertion for feature-list buffer sizing and runtime autodetection scaffold for TREE_SEARCH v2 (currently disabled by `#if 0`).
