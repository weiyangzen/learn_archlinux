# Research: sources/base-system/bluez/obexd/client/session.h

## Purpose
Public API for creating/managing OBEX client sessions and queueing OBEX/transfer operations.

## Important symbols/config
- Opaque `struct obc_session`.
- Session creation and lifecycle:
  - `obc_session_create`, `obc_session_ref`, `obc_session_unref`, `obc_session_shutdown`.
- Ownership and metadata:
  - `obc_session_set_owner`, getters for owner/destination/path/target/folder.
- D-Bus registration and SDP attribute query:
  - `obc_session_register`, `obc_session_get_attribute`.
- Operation APIs:
  - `obc_session_queue`, `obc_session_setpath`, `obc_session_mkdir`, `obc_session_copy`, `obc_session_move`, `obc_session_delete`, `obc_session_cancel`.
- Callback typedef:
  - `session_callback_t(session, transfer, err, user_data)`.

## Dependencies
- GLib types, forward dependency on `struct obc_transfer` in callback signature.

## Integration role
Consumed by manager, profile modules, and event infrastructure to drive all session-scoped behavior.

## Risks
- Many functions rely on connected session state; callers must handle zero/NULL and `GError` properly.

## Study notes
- API intentionally exposes both transfer operations and raw file/folder commands for profile modules.
