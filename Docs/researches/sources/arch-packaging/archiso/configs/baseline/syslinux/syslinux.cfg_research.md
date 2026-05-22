# Research: sources/arch-packaging/archiso/configs/baseline/syslinux/syslinux.cfg

## Purpose
Top-level Syslinux configuration for the Archiso baseline BIOS menu: initializes serial/menu UI behavior, sets default timeout, and includes the concrete boot entry file.

## Important Symbols / Config
- `SERIAL 0 115200`: Enables serial console on COM1 at 115200 baud for headless/remote boot visibility.
- `UI menu.c32`: Uses Syslinux menu module for interactive boot menu rendering.
- `MENU TITLE Arch Linux` and `MENU CLEAR`: Basic menu presentation.
- `DEFAULT arch`: Selects the `arch` label as default entry.
- `TIMEOUT 30`: Boot timeout (Syslinux ticks) before default boot.
- `INCLUDE syslinux-linux.cfg`: Pulls in actual Linux boot stanza(s).

## Dependencies
- Syslinux modules (notably `menu.c32`) available in boot media.
- Relative include resolution for `syslinux-linux.cfg` in the same directory.
- Matching `LABEL arch` defined in included config.

## Integration Role
Acts as the BIOS Syslinux entrypoint config for baseline Archiso media, delegating per-kernel boot details to `syslinux-linux.cfg`.

## Risks
- Missing `menu.c32` or include target can drop to Syslinux prompt or fail menu load.
- Timeout value semantics are Syslinux-specific; misunderstandings can produce unexpected auto-boot timing.
- Serial settings may not match all environments, though usually harmless if unused.

## Study Notes
The split between top-level menu config and included kernel config improves maintainability: menu plumbing is isolated from kernel command-line details.
