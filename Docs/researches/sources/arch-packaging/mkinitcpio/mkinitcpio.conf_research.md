# Research: sources/arch-packaging/mkinitcpio/mkinitcpio.conf

## Purpose
Default configuration template for mkinitcpio image composition.

## Important symbols/config
- Arrays: `MODULES`, `BINARIES`, `FILES`, `HOOKS`.
- `HOOKS` default is templated (`@MKINITCPIO_HOOKS@`) by meson options.
- Compression controls: `COMPRESSION`, `COMPRESSION_OPTIONS`.
- `MODULES_DECOMPRESS` toggle for pre-decompressing modules/firmware into early image.
- Rich commented examples for common setups (autodetect, RAID+encrypt, lvm2, systemd).

## Dependencies
- Parsed by `mkinitcpio`; may be augmented by `/etc/mkinitcpio.conf.d/*.conf` and presets.

## Integration role
- Primary operator-facing policy for what enters initramfs and runtime hook order.

## Risks
- Hook order mistakes can produce unbootable images.
- Aggressive compression settings can impact early boot memory/performance.

## Study notes
- Comments document historical compatibility expectations and required hooks (`base`, `udev/filesystems` patterns).
