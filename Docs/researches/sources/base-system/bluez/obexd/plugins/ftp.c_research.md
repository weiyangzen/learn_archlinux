# Research: sources/base-system/bluez/obexd/plugins/ftp.c

## Purpose
Implements OBEX File Transfer Profile (FTP) server behavior: GET/PUT/SETPATH/ACTION over a filesystem-backed folder context.

## Important symbols/config
- `struct ftp_session`: holds `obex_session`, transfer object, current folder.
- `ftp_get()/ftp_chkput()/ftp_put()`: orchestrate stream setup and transfer-state signaling.
- `ftp_setpath()`: handles root/parent/new-dir semantics using OBEX non-header flags.
- `ftp_action()`: supports copy (`0x00`) and move/rename (`0x01`) via destination-name logic.
- `ftp_build_filename()` + `is_valid_path()` defend against traversal in DestName operations.
- Service descriptor `ftp` targets standard FTP UUID target bytes.

## Dependencies
- `filesystem.h` helpers and MIME backend.
- OBEX core request metadata (`obex_get_*`, stream start calls).
- Manager APIs for transfer/session registration and progress signals.

## Integration role
- Registers OBEX service `OBEX_FTP`.
- Acts as primary file-management protocol implementation reused by PCSuite wrapper plugin.

## Risks
- Destination path handling depends on root-folder prefix logic; malformed root configuration could weaken assumptions.
- SetPath allows mkdir on missing target when flags permit; permission checks rely on filesystem + `verify_path`.

## Study notes
- Transfer progress/completion is emitted through manager hooks (`progress`, `reset`).
- Capability retrieval is type-driven (`x-obex/capability`) through shared filesystem MIME driver.
