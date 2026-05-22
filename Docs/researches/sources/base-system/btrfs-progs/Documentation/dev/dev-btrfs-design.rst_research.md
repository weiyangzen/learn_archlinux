# Research: sources/base-system/btrfs-progs/Documentation/dev/dev-btrfs-design.rst

## Purpose
Foundational architecture narrative for Btrfs: COW btree model, key/item/header primitives, object layout, extent/reference model, snapshots/subvolumes, and transaction commit behavior.

## Important symbols/config
- Core structures shown: `btrfs_header`, `btrfs_disk_key`, `btrfs_item`.
- Explains leaf data packing and references `Leaf-structure.png`.
- Describes extent-based file layout, checksums, directory dual-index strategy, and explicit backrefs.
- Details snapshot/subvolume mechanics via reference counting and transaction-based root updates.
- Includes root topology diagram `Copy-Design-r.png` and commit/lifecycle explanation.

## Dependencies
- Relies on internal kernel data structures and transaction engine behavior.
- References external academic/design history (Rodeh COW btree work) and legacy discussion links.

## Integration role
Serves as conceptual backbone for both kernel and userspace contributors to reason about correctness, performance, and snapshot semantics.

## Risks
- Some references are historical; implementation details may have evolved.
- Combines design intent with behavior descriptions, so exact field-level details need code verification.

## Study notes
- Best paired with `On-disk-format.rst` for structure-level drill-down and with live code for current behavior.
