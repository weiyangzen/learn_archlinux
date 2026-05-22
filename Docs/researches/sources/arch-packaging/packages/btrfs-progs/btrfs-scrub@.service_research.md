# Research: sources/arch-packaging/packages/btrfs-progs/btrfs-scrub@.service

## Purpose
Systemd template service unit to run foreground Btrfs scrub on a specific mountpoint instance.

## Important symbols/config
- `Description=Btrfs scrub on %f` uses escaped path instance formatting.
- `ConditionPathIsMountPoint=%f` gates execution to valid mountpoints.
- `RequiresMountsFor=%f` ensures mount dependency.
- Service tuning: `Nice=19`, `IOSchedulingClass=idle`, `KillSignal=SIGINT`.
- Command: `ExecStart=/usr/bin/btrfs scrub start -B %f` (`-B` blocks until completion).

## Dependencies
- Requires systemd unit manager and `/usr/bin/btrfs` from this package.
- Depends on valid instance path passed via template name.

## Integration role
Provides the execution unit triggered by `btrfs-scrub@.timer` for recurring maintenance per filesystem.

## Risks
- Incorrect instance escaping can target wrong path or fail start.
- Blocking scrub can run long; resource niceness mitigates but does not eliminate contention.

## Study notes
- Unit is intentionally minimal and relies on template-instanced deployment (`systemctl enable --now btrfs-scrub@<mount>.timer`).
