# Research: choose-mirror.service

## Source
- File: `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/choose-mirror.service`
- Type: systemd unit (`.service`), 197 bytes, text

## Purpose
This oneshot unit conditionally applies mirror selection logic during live system boot when the kernel command line includes a `mirror` parameter.

## Important Symbols / Config
- `ConditionKernelCommandLine=mirror`: unit is skipped unless `mirror` appears in kernel args.
- `Type=oneshot`: run once and exit.
- `ExecStart=/usr/local/bin/choose-mirror`: delegates mirror parsing and pacman mirror configuration to helper script.
- `WantedBy=multi-user.target`: can be enabled as part of normal multi-user boot.

## Dependencies
- Runtime dependency on `/usr/local/bin/choose-mirror` being present and executable.
- Implicit dependency on pacman mirror configuration files targeted by that script.

## Integration Role
Acts as policy gate for mirror customization in the ArchISO releng environment. It keeps default boot path unchanged unless the bootloader/user explicitly passes mirror-related kernel arguments.

## Risks
- If helper script fails, mirror override may not apply and package operations may use default mirrors.
- Broad trigger (`mirror` token only) means malformed kernel args could still activate this unit.

## Study Notes
Useful entry point for understanding boot-time customization hooks driven by kernel command line in ArchISO. Pair with the helper script implementation to inspect exact mirror parsing/validation behavior.
