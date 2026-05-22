# Research: sources/arch-packaging/mkinitcpio/hooks/usr

## Purpose
Mounts a separate `/usr` filesystem defined in target root `fstab` during late initramfs stage.

## Important Symbols and Config
- `run_latehook()`: late-phase mount logic.
- Reads `/new_root/etc/fstab` as `realtab`.
- `findmnt` queries against `-T /usr`:
  - `source` -> `usr_source`
  - `options` -> `mountopts`
  - `passno` for fsck policy (when supported by util-linux version)
- Conditional integrity check:
  - Calls `fsck_device "$usr_source"` when `passno` absent or > 0.
- Mount action:
  - `mount "$usr_source" /new_root/usr -o "$mountopts"`

## Dependencies
- Tools/helpers: `findmnt`, `mount`, mkinitcpio `msg`, `fsck_device`.
- Target root staged at `/new_root` with readable `fstab`.

## Integration Role
- Late hook by design, after root is prepared but before final pivot/switch completion requiring `/usr` availability.
- Critical for split-root layouts where system binaries/libraries live on dedicated `/usr` partition.

## Risks
- Absent or malformed `fstab` entry means `/usr` may remain unmounted, potentially breaking userspace.
- `findmnt passno` behavior varies with util-linux versions; fallback chooses safer fsck-first behavior.
- Mount option propagation from `fstab` can carry boot-breaking misconfigurations.

## Study Notes
- Good backward compatibility handling for older util-linux by treating missing `passno` as fsck-required.
- Scope is intentionally narrow to `/usr` target only, reducing side effects.
