# Group Research: group-000117-d2e60335820c

## Scope
Manifest contained 1 file under Archiso `releng` live rootfs service overrides.

## Group Summary
The group captures a targeted systemd drop-in that modifies `getty@tty1` to autologin as root in the live environment. This is a deliberate usability optimization for installation/rescue workflows, implemented by replacing the inherited `ExecStart` with an `agetty` autologin invocation.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/getty@tty1.service.d/autologin.conf_research.md`
