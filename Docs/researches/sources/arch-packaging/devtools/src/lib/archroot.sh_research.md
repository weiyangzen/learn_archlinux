# Research: sources/arch-packaging/devtools/src/lib/archroot.sh

## Purpose
Provides root escalation and btrfs subvolume helpers used by chroot-related tooling.

## Important symbols/config
- `CHROOT_VERSION='v6'`: library compatibility marker.
- `check_root keepenv argv...`: re-execs command as root via `sudo` (preferred) or `su`.
- `is_btrfs path`: detects btrfs filesystem with `stat -f -c %T`.
- `is_subvolume path`: identifies btrfs subvolume roots by inode `256`.
- `subvolume_delete_recursive path`: depth-first recursive delete of nested btrfs subvolumes.

## Dependencies
- External commands: `sudo`, `su`, `stat`, `find`, `btrfs`.
- Calls `error` (expected from shared messaging utilities).

## Integration role
Utility layer for safe cleanup of chroot trees on btrfs-backed paths.

## Risks
- btrfs inode-root heuristic (`256`) is platform/implementation specific.
- Error message in delete path reports `$subvol`, which may be empty/last child rather than failing target.

## Study notes
Escalation path preserves selected environment (`--preserve-env`) and exact argv quoting.
