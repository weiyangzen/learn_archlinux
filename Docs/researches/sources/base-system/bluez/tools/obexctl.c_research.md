# Research: `sources/base-system/bluez/tools/obexctl.c`

## Purpose
Interactive control shell for BlueZ OBEX daemon (`org.bluez.obex`) supporting session management and profile-specific operations (OPP, FTP, PBAP, MAP).

## Important Symbols / Config
- Core lists/proxies: `sessions`, `transfers`, `opps`, `ftps`, `pbaps`, `maps`, `msgs`, plus `default_session` and `client` proxy.
- Shell integration: `src/shared/shell.h` menu (`main_menu`) with commands:
  - Session lifecycle: `connect`, `disconnect`, `list`, `show`, `select`.
  - Transfer control: `send`, `pull`, `cp`, `mv`, `rm`, `mkdir`, `cancel`, `suspend`, `resume`, `info`.
  - Navigation/listing: `cd`, `ls` with profile-dependent behavior.
- Profile dispatch pattern:
  - OPP -> `SendFile` / `PullBusinessCard`
  - FTP -> `ChangeFolder`, `ListFolder`, `GetFile`, `PutFile`, `CopyFile`, `MoveFile`, `Delete`, `CreateFolder`
  - PBAP -> `Select`, `List`, `Search`, `GetSize`, `Pull`, `PullAll`
  - MAP -> `SetFolder`, `ListFolders`, `ListMessages`, `PushMessage`, message `Get`, property `Deleted`
- Transfer progress tracking via `struct transfer_data` and property watches (`Transferred`, `Size`).
- Bus selection: checks both session and system bus for OBEX service ownership.

## Dependencies
- BlueZ gdbus helpers + DBus iteration APIs.
- BlueZ shared shell framework (`bt_shell_*`).
- GLib containers and utility APIs.

## Integration Role
- Primary operator-facing CLI for OBEX workflows across Bluetooth object exchange profiles.
- Reflects daemon object model directly through dynamic proxy add/remove handlers.

## Risks / Caveats
- Heavy command surface with per-profile branches increases maintenance burden.
- Some asynchronous command paths rely on implicit session defaults, increasing user-state sensitivity.
- Mixed path parsing (`rindex` and `:` conventions) can be error-prone for edge-case filenames.
- Error handling is user-visible but often does not rollback intermediate state.

## Study Notes
- Read command dispatch order in `cmd_*` functions and profile lookup (`g_dbus_proxy_lookup`) patterns.
- For troubleshooting, inspect proxy lifecycle callbacks: `proxy_added`, `proxy_removed`, `property_changed`.
- Transfer throughput/ETA output logic is in `print_transferred` and depends on daemon reset semantics.
