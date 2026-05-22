# Research: sources/arch-packaging/packages/btrfs-progs/btrfs-progs.install

## Purpose
Pacman install-scriptlet that prints upgrade migration notices for specific legacy version thresholds.

## Important symbols/config
- Defines `post_upgrade()` using `vercmp` checks.
- Threshold `0.19.20121005`: warns multi-device support requires Linux 3.6+.
- Threshold `4.3.1-2`: warns about `btrfs-scrub@.timer` instance naming change (no leading dash prefix style).

## Dependencies
- Runs in pacman scriptlet context with `vercmp` available.
- Semantics tied to historical package versions and systemd timer instance naming.

## Integration role
Protects user upgrade experience by surfacing compatibility/behavior changes not enforced directly by dependency metadata.

## Risks
- Messages are static and historical; stale notices may become irrelevant but still execute for long-upgrade paths.
- No automatic remediation, only informational output.

## Study notes
- Script is short and targeted; no pre/post install side effects beyond console messages.
