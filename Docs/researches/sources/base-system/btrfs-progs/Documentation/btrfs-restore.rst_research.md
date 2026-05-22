# Research: sources/base-system/btrfs-progs/Documentation/btrfs-restore.rst
- Purpose: Read-mostly extraction tool to recover files from damaged/unmountable Btrfs filesystems to a separate destination.
- Important symbols/config: Snapshot/root selection, path filters, overwrite controls, metadata preservation flags, and dry-run style validation behavior.
- Dependencies: Source device access and healthy enough metadata traversal to enumerate files/inodes.
- Integration role: Practical data-recovery step when normal mounts fail and before invasive rescue rewrites.
- Risks: Incomplete recovery is common with heavy corruption; destination placement mistakes can overwrite existing recovery attempts.
- Study notes: Run iterative, scoped restores first (critical paths), then expand breadth once root/snapshot viability is confirmed.

