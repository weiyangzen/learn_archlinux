# Research: sources/arch-packaging/mkinitcpio/udev/01-memdisk.rules

## Purpose
This udev rule handles RAM-backed memdisk MTD block devices during early boot. It detects `mtdblock*` devices with `ATTRS{name}=="memdisk"` and `ATTRS{type}=="ram"`, then creates stable symlinks so mkinitcpio environments can address the device consistently.

## Important Symbols / Config
- Match gate: `ACTION=="add|change"`, `SUBSYSTEM=="block"`, `KERNEL=="mtdblock*"`.
- Device identity constraints: `ATTRS{name}=="memdisk"` and `ATTRS{type}=="ram"`.
- Label flow control: `GOTO="memdisk_start"` / `GOTO="memdisk_end"` with labels.
- Symlink outputs:
  - `SYMLINK+="memdisk"`
  - `SYMLINK+="disk/by-uuid/$env{ID_FS_UUID_ENC}"` when UUID is available.
  - `SYMLINK+="disk/by-label/$env{ID_FS_LABEL_ENC}"` when label is available.
- Metadata import: `IMPORT{builtin}="blkid"` to populate `ID_FS_*` variables.

## Dependencies
- udev rule engine and rule ordering (file prefixed with `01-`, so it runs early).
- udev builtin `blkid` for filesystem probing.
- Kernel-exposed attributes under `/sys` for MTD memdisk identification.

## Integration Role
- Installed into mkinitcpio’s udev rules directory via `sources/arch-packaging/mkinitcpio/udev/meson.build`.
- Supports initramfs-time device discovery by creating predictable names for memdisk-backed block devices.
- Complements other early boot block-device rules by ensuring memdisk media is named before higher-level consumers resolve root/media references.

## Risks
- If `blkid` metadata is missing or delayed, `by-uuid`/`by-label` links may not be created.
- Rule is narrowly scoped to `name=memdisk` and `type=ram`; alternative memdisk naming conventions will be ignored.
- Early precedence could conflict with custom local rules if they expect different symlink naming.

## Study Notes
- Rule logic is minimal and deterministic: strict match, add symlink(s), exit.
- The use of encoded env fields (`ID_FS_UUID_ENC`, `ID_FS_LABEL_ENC`) avoids unsafe path characters in symlinks.
- This file has no template substitutions despite being processed by Meson `configure_file`.
