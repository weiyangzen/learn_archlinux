# Research: sources/base-system/btrfs-progs/Documentation/dev/design-raid-stripe-tree.txt

## Purpose
Design proposal/spec for RAID Stripe Tree feature to support non-deterministic placement (notably zoned devices) and improve RAID write safety model.

## Important symbols/config
- Problem framing: deterministic vs non-deterministic stripe placement.
- Core structures: `btrfs_stripe_extent`, `btrfs_raid_stride`, keyed by file-extent `disk_bytenr` + `disk_num_bytes`, key type `BTRFS_STRIPE_EXTENT_KEY`.
- Motivations include zoned `Zone Append` behavior and avoiding RAID5/6 RMW write-hole exposure via COW-friendly metadata mapping.
- Userspace implications: mkfs must create tree root + set incompat flag + allow zoned RAID; `btrfs check` support called out as not yet implemented.
- Includes multiple RAID0/1/10 dump examples and terminology glossary.

## Dependencies
- Tied to kernel on-disk format extensions and userland mkfs/check support.
- Depends on incompat-flag enforcement for safe mount behavior with older kernels.

## Integration role
Acts as feature design baseline connecting filesystem format, allocation semantics, and tooling changes for raid-stripe-tree adoption.

## Risks
- Document is design-oriented and may diverge from final implementation.
- Unimplemented checker support is a correctness/validation gap.

## Study notes
- Validate against current raid-stripe-tree code paths before deriving tooling behavior assumptions.
