# File Research: sources/base-system/bluez/doc/org.bluez.obex.FileTransfer.rst

## Purpose
Specifies `org.bluez.obex.FileTransfer1` methods for remote filesystem-like operations over OBEX FTP.

## Important Symbols / Config
- Folder/file operations: `ChangeFolder`, `CreateFolder`, `ListFolder`, `CopyFile`, `MoveFile`, `Delete`.
- Data transfer methods returning transfer objects: `GetFile`, `PutFile`.
- `ListFolder` returns metadata fields (`Name`, `Type`, `Size`, times, permissions).

## Dependencies
- Bound to an OBEX session object path.
- Transfer monitoring via `org.bluez.obex.Transfer1`.

## Integration Role
Implements file browsing and upload/download primitives for OBEX-capable devices.

## Risks
- Local/remote path confusion can overwrite unexpected files.
- Transfer success must be determined from transfer object status, not just method return.

## Study Notes
- Empty `targetfile` triggers temp-name generation for downloads.
