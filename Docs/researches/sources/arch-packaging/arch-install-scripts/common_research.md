# Research: sources/arch-packaging/arch-install-scripts/common

## Purpose
Shared shell utility library for `arch-chroot` and `pacstrap`, handling logging, mount lifecycle, chroot setup modes, and environment/function re-declaration.

## Important Symbols/Config
- Logging primitives: `out`, `msg`, `warning`, `error`, `die`.
- Lifecycle functions:
  - `chroot_init` sets mount/file tracking arrays and registers `EXIT` trap.
  - `chroot_teardown` unmounts regular + lazy mounts and removes temporary files.
- Setup variants:
  - `chroot_setup`: full API filesystem mounts (`proc`, `sysfs`, `devtmpfs`, `devpts`, `tmpfs`, `/run` bind).
  - `unshare_setup`: user-namespace-friendly mount/link/device strategy.
- Namespace command presets:
  - `pid_unshare="unshare --fork --pid"`
  - `mount_unshare=... --mount --map-auto --map-root-user --setuid 0 --setgid 0`
- `declare_all`: emits declarations of variables/functions for re-execution in nested shell contexts.

## Dependencies
- Core Linux userspace tools: `mount`, `umount`, `touch`, `ln`, `grep`, `declare`, `unshare`.

## Integration Role
Core internal runtime substrate for generated tools; centralizes teardown correctness and mode parity across scripts.

## Risks
- Relies on trap discipline: existing `EXIT` trap causes hard failure (`(BUG)` guard).
- Partial mount failure handling depends on mount order and tracked arrays; unexpected side effects if external commands mutate mounts concurrently.

## Study Notes
- `#!/hint/bash` shebang indicates template/include usage; this file is sourced into generated scripts, not run standalone.
