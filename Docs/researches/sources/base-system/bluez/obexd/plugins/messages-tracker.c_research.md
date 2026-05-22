# Research: sources/base-system/bluez/obexd/plugins/messages-tracker.c

## Purpose
Alternative MAP backend skeleton using an in-memory folder tree model intended for Tracker-driven messaging data.

## Important symbols/config
- `struct message_folder` tree rooted at `/` with `/telecom/msg/{inbox,sent,deleted}`.
- `messages_set_folder()` navigates and validates against tree.
- `messages_get_folder_listing()` asynchronously enumerates subfolders with max/offset.
- Message retrieval/modification functions are currently stubbed to `-ENOSYS`.

## Dependencies
- GLib string/list utilities and idle scheduling.

## Integration role
- Provides folder semantics for MAS, but not actual message content operations.

## Risks
- Non-folder MAP operations unsupported; MAS features relying on these calls will fail.
- Static folder model may diverge from real message-store hierarchy.

## Study notes
- This file is partial scaffolding; `messages-dummy.c` is currently more functional for listing and message body tests.
