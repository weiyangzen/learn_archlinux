# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/localtime

## Purpose
Pins timezone configuration for the live image to UTC via `/etc/localtime`.

## Important Symbols / Config
- Path is a symlink: `/etc/localtime -> /usr/share/zoneinfo/UTC`
- Link inode size: 23 bytes
- Referenced timezone file payload (resolved): 114 bytes, TZif v2 data, UTC
- `file` classification: timezone data (fat), version 2

## Dependencies
- Requires `tzdata` zoneinfo tree at `/usr/share/zoneinfo/UTC` in the live environment.
- Used by libc/system time formatting and any installer/logging process rendering local time.

## Integration Role
Provides a stable, globally unambiguous time basis for logs and operations in the ephemeral installer system.

## Risks
- Users may misread timestamps as local wall-clock time if unaware it is UTC.
- If zoneinfo packaging/path changes, the symlink could break and timezone resolution would fail.

## Study Notes
- Although manifest marks this as binary (114 bytes), the repository object is a symlink whose target resolves to the binary tzfile.
- UTC choice aligns with reproducibility and cross-region troubleshooting.
