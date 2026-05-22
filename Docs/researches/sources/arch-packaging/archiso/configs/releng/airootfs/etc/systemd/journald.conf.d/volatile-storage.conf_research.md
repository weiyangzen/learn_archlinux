# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/journald.conf.d/volatile-storage.conf

## Purpose
This drop-in config forces `systemd-journald` to keep logs in volatile storage (RAM) for the ArchISO `releng` live environment, rather than persisting them to disk.

## Important Symbols / Config
- `[Journal]`: Section consumed by `journald.conf` parser.
- `Storage=volatile`: Key directive; stores journal data under runtime storage (typically `/run/log/journal`) and prevents persistent journal writes.

## Dependencies
- Runtime dependency on `systemd-journald` honoring drop-ins from `journald.conf.d`.
- Relies on systemd config precedence/merge rules: this file supplements base journald defaults in the live rootfs.

## Integration Role
- Located in ArchISO `airootfs` for `releng`, so it is baked into the live ISO root filesystem.
- Contributes to expected live-media behavior: minimal disk mutation, ephemeral logs across reboots, and reduced write pressure on installation media.

## Risks / Operational Notes
- Debugging and incident forensics are limited after reboot because logs are not persisted.
- Long-running sessions may lose older logs sooner under memory pressure.
- If other drop-ins set `Storage=` differently with higher precedence, behavior could diverge.

## Study Notes
- Tiny but high-impact configuration: a single key changes log retention semantics for the entire live session.
- For troubleshooting sessions, operators may need to export logs manually (e.g., `journalctl` output) before reboot/poweroff.
