# Research: sources/base-system/btrfs-progs/Documentation/fsck.btrfs.rst

## Purpose
Manual page documenting `fsck.btrfs` as a compatibility wrapper rather than a real checker.

## Important symbols/config
- `fsck.btrfs` intentionally exits successfully in non-interactive usage.
- Advises `fs_passno=0` for Btrfs in `/etc/fstab`.
- Directs users to `btrfs-check` for actual consistency checks and optional repair mode.
- Exit codes: `0` success, `8` operational error.

## Dependencies
- Integrates with generic system fsck invocation path and fstab semantics.
- References `fsck(8)`, `fstab(5)`, and Btrfs tooling docs.

## Integration role
- Prevents incorrect legacy fsck workflows from being applied to Btrfs at boot.

## Risks
- Admins expecting automatic repair behavior may misconfigure boot checks.
- Wrapper success can mask expectation mismatches unless logs/docs are read.

## Study notes
- Ensure infrastructure templates explicitly set Btrfs `fs_passno` to `0`.
- Route integrity validation policy to scrub and `btrfs check` workflows instead.
