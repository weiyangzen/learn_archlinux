# Research: sources/base-system/btrfs-progs/fsck.btrfs

## Purpose
Compatibility wrapper script for the `fsck.btrfs` interface expected by generic system fsck flows. It intentionally performs no filesystem repair/check action and exits success for existing devices, while guiding users to `btrfs check`.

## Important symbols/config
- Shebang: `#!/bin/sh -f`.
- `AUTO` flag toggled by legacy fsck automation options: `-a`, `-A`, `-p`, `-y`.
- Device argument resolution: `eval DEV=\${$#}` (last positional argument).
- Exit behavior:
  - Nonexistent device: prints error, exits `8`.
  - Existing device: prints advisory unless auto mode, exits `0`.

## Dependencies
- POSIX shell utilities and standard `/bin/sh` execution environment.
- No direct dependency on btrfs userspace libraries; only user messaging references `btrfs(8)` subcommand `check`.

## Integration role
- Satisfies distro/system expectation that a filesystem-specific `fsck.<fstype>` binary/script exists.
- Prevents accidental invocation of unsafe/irrelevant legacy fsck semantics for Btrfs.

## Risks
- Uses `eval` for argument extraction; conventional here but generally fragile if unexpected shell metacharacters are present.
- Can mislead users expecting actual integrity checks from `fsck` invocation paths unless they read output.

## Study notes
- Script comments explain Btrfs design rationale: log replay fsck flow is not required in traditional sense.
- Advises setting `fs_passno` to `0` in `/etc/fstab` for Btrfs.
