# Research: sources/base-system/bluez/obexd/client/transfer.c

## Purpose
Implements OBEX transfer object lifecycle and `org.bluez.obex.Transfer1` D-Bus interface: file open/staging, GET/PUT execution, progress tracking, suspend/resume/cancel control, and completion callbacks.

## Important symbols/config
- D-Bus interface: `TRANSFER_INTERFACE` with methods `Suspend`, `Resume`, async `Cancel`.
- Transfer state model (`struct obc_transfer`):
  - protocol handles (`req`, `xfer`), file descriptor, path/session/owner metadata, progress counters, headers, app params.
- Status enum: queued/active/suspended/complete/error with string mapping (`status2str`).
- Construction APIs:
  - `obc_transfer_get(type, name, filename, err)` opens output target.
  - `obc_transfer_put(type, name, filename, contents, size, err)` opens input source or temp file and computes size.
- Execution:
  - `obc_transfer_start()` dispatches to `transfer_start_get` or `transfer_start_put`.
  - GET first-packet callback `get_xfer_progress_first()` extracts length/apparam/body and transitions to SRM/follow-up transfer path.
  - PUT reads data via `put_xfer_progress()`.
- Progress and completion:
  - `report_progress()` emits `Transferred` periodically.
  - `xfer_complete()` sets final state and triggers registered callback.
- Registration/teardown:
  - `obc_transfer_register()` exports transfer object path under session.
  - `obc_transfer_unregister()` unexports and frees resources.

## Dependencies
- gobex packet/header/request APIs.
- gdbus interface/property utilities.
- POSIX file operations (`open/read/write/fstat/lseek/remove`).

## Integration role
Used by all profile modules and session queue engine to represent each remote transfer as a controllable D-Bus object.

## Risks
- Temp-file handling differs by caller intent (`filename == NULL` vs empty string), easy to misinterpret.
- Cancelling suspended/active transfers involves multiple protocol paths; state transitions are nontrivial.
- Auto-removal of incomplete GET target file can delete caller-provided path on failures.

## Study notes
- `FIRST_PACKET_TIMEOUT` is 60s for initial GET request before streaming path is established.
- Additional headers can be queued per transfer via `obc_transfer_add_header()`.
