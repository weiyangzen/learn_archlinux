# Research: sources/base-system/bluez/obexd/client/ftp.c

## Purpose
Implements OBEX FTP/PCSuite client driver and `org.bluez.obex.FileTransfer1` per-session D-Bus API for folder navigation and file operations.

## Important symbols/config
- Driver constants:
  - `FTP_UUID`, `PCSUITE_UUID`, common OBEX FTP target UUID bytes.
  - D-Bus interface `FTP_INTERFACE`.
- Methods exposed (`ftp_methods`):
  - async: `ChangeFolder`, `CreateFolder`, `ListFolder`, `CopyFile`, `MoveFile`, `Delete`
  - sync transfer-returning: `GetFile`, `PutFile`
- XML folder-list parsing:
  - `list_folder_callback()` parses OBEX folder-listing XML with `GMarkupParser` (`xml_element`) into `aa{sv}` entries.
- Drivers:
  - Two `obc_driver` instances (`ftp` and `pcsuite`) share same probe/remove logic.

## Dependencies
- Session queue ops: `obc_session_setpath/mkdir/copy/move/delete/queue`.
- Transfer layer for GET/PUT and transfer-object replies.
- gdbus interface registration.

## Integration role
Loaded by manager; attaches `FileTransfer1` interface on eligible sessions and delegates protocol actions to `session.c`/`transfer.c`.

## Risks
- XML parser mutates attribute key buffer (`key[0]=toupper`) from parser input; works in current parser context but is fragile.
- Folder listing parser ignores malformed XML silently (no strict error propagation).
- Ownership checks are not local here; rely on higher-level session ownership enforcement.

## Study notes
- `ListFolder` asynchronously returns parsed metadata dictionaries where `Size` is converted to `uint64`.
- `PCSUITE` support reuses FTP semantics.
