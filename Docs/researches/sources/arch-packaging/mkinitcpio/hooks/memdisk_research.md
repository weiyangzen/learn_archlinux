# Research: sources/arch-packaging/mkinitcpio/hooks/memdisk

## Purpose
Detects a memory-backed disk payload and exposes it as an MTD block device in initramfs.

## Important Symbols and Config
- `run_hook()`: executes memdisk detection and module loading.
- `memdiskfind`: helper command/function expected to return memory range descriptor.
- Module actions:
  - `modprobe phram phram="memdisk,$disk"` creates MTD RAM mapping.
  - `modprobe mtdblock` exposes `/dev/mtdblock0`-style block interface.

## Dependencies
- Kernel modules: `phram`, `mtdblock`.
- Runtime helper: `memdiskfind` availability from mkinitcpio environment or included tooling.

## Integration Role
- Optional specialization hook for boot paths that embed disk image in memory.
- Provides block device endpoint consumable by later mount logic.

## Risks
- If `memdiskfind` is missing or returns invalid descriptor, hook becomes no-op.
- Module load failures prevent memdisk access but typically do not affect non-memdisk boots.

## Study Notes
- Very focused hook with clear conditional behavior.
- Demonstrates pattern of capability detection first, then lightweight module composition.
