# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/partitioning_menu.py

## Purpose
Interactive manual partition editor. Represents disk as partitions + free-space segments, provides action-driven edits, and returns a `DeviceModification` plan.

## Important Symbols / Config
- `FreeSpace`: start/end/length model for unallocated ranges.
- `DiskSegment`: wrapper for either `PartitionModification` or `FreeSpace` for unified list rendering.
- `PartitioningList(ListManager[DiskSegment])`: main menu controller.
- Action set includes:
  - suggest/remove layout
  - assign mountpoint
  - mark formatting/boot/ESP/XBOOTLDR
  - filesystem change
  - Btrfs compression/nodatacow/subvolume editing
  - delete partition
- Size parsing/validation:
  - `_validate_value()` supports absolute units or `%` of available segment
  - rejects values below 1 MiB buffer or above available free space.

## Dependencies
- Subvolume editor `SubvolumeMenu`.
- Suggestion fallback from `disk_menu.suggest_single_disk_layout()`.
- TUI components (`ListManager`, `Selection`, `Input`, `Confirmation`).
- Device model enums/classes for flags, filesystems, units, status.

## Integration Role
- Manual counterpart to auto-layout logic; emits the same model shape consumed by `device_handler`/`filesystem`.
- Preserves existing partitions while allowing selective modifications/deletions.
- Computes dynamic free-space segments so users can iteratively carve partitions safely.

## Risks
- Behavior complexity is high; flag toggling can become inconsistent if users perform repeated cross-actions (boot/root/home/fs switches).
- GPT/MBR edge cases depend on downstream validation, not fully enforced here.
- Action dispatch maps display text back to keys; any duplicated localization strings would be problematic.

## Study Notes
- Existing partitions marked for deletion are retained in plan with `DELETE` status; newly created then deleted partitions are removed outright.
- Btrfs menu disables direct mountpoint assignment when subvolumes are expected to define mounts.
- UX includes contextual tables and formatted unit hints, improving correctness of manual sizing input.
