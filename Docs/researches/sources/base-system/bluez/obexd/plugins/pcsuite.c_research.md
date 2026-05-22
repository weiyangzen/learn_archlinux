# Research: sources/base-system/bluez/obexd/plugins/pcsuite.c

## Purpose
Implements Nokia PC Suite OBEX service by wrapping FTP behavior and adding backup-file operations mediated over D-Bus.

## Important symbols/config
- `pcsuite_connect()`: delegates to `ftp_connect()`, then enforces single-session lock via `~/.pcsuite` file.
- Service metadata includes custom UUID record (`PCSUITE_RECORD`), channel `24`, and PCSuite WHO header.
- FTP handlers (`get/put/chkput/setpath/action`) directly forward to FTP session.
- Backup MIME `application/vnd.nokia-backup` handled by `backup_*` functions.
- D-Bus API target: `com.nokia.backup.plugin` (`request` method), with long timeout.

## Dependencies
- FTP plugin exported API (`ftp.h`).
- gdbus/dbus pending-call machinery for async backup open/close.

## Integration role
- Exposes OBEX_PCSUITE service and separate backup MIME behavior on top of shared filesystem/FTP mechanisms.

## Risks
- Lock-file approach may fail under crashes/races (tries remove-and-reopen recovery).
- Backup D-Bus error handling maps many failures to generic `-EPERM`/`-ENOENT`.
- Trust boundary depends on external backup plugin path resolution.

## Study notes
- Demonstrates service composition: one profile layering on another plugin’s session implementation.
