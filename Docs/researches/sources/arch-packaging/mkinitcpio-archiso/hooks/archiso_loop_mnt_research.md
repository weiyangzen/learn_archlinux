# Research: sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_loop_mnt

## Purpose
Optional chain hook for booting archiso from an image file stored on another block device. It mounts the backing device, creates a loop device from `img_loop`, and then delegates to the core `archiso_mount_handler`.

## Important symbols and config
- `run_hook()`:
  - Reads `img_label`, `img_dev`, `img_flags`, `img_loop`.
  - If both `img_dev` and `img_loop` exist, exports `mount_handler=archiso_loop_mount_handler`.
- `archiso_loop_mount_handler(newroot)`:
  - `_mnt_dev "${img_dev}" "/run/archiso/img_dev" "-r" "${img_flags}"`.
  - `losetup --find --show --read-only` on `/run/archiso/img_dev/${img_loop}`.
  - Exports `archisodevice` to loop node and calls `archiso_mount_handler`.
  - If `copytoram=y`, detaches loop and unmounts staging mount.

## Dependencies
- Requires helpers from `archiso` hook: `_mnt_dev`, `archiso_mount_handler`.
- Uses `losetup`, `umount`, and mkinitcpio shell helpers `getarg`, `msg`, `launch_interactive_shell`.

## Integration role
- Not standalone; augments the normal archiso path by changing how `archisodevice` is sourced.
- Designed for nested boot layouts (ISO/image inside filesystem on another device).

## Risks and edge cases
- Failure to locate `img_loop` file or create loop device drops to interactive shell.
- Cleanup only performed in `copytoram=y` path; otherwise loop/mount persist for runtime continuity.
- Implicit dependency ordering: this hook assumes `archiso` functions are already present in initramfs environment.

## Study notes
- `img_label` is a convenience defaulting `img_dev` to `/dev/disk/by-label/<label>`.
- This hook is a thin adapter; all verification and rootfs logic remains in main `archiso` hook.
