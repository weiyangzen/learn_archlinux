# File Research: sources/base-system/bluez/doc/org.bluez.obex.MessageAccess.rst

## Purpose
Documents `org.bluez.obex.MessageAccess1` operations for folder navigation, message listing/filtering, inbox refresh, and push.

## Important Symbols / Config
- Methods: `SetFolder`, `ListFolders`, `ListFilterFields`, `ListMessages`, `UpdateInbox`, `PushMessage`.
- Filters support pagination, field projection, message types, time windows, read/priority/recipient/sender selectors.
- Property `SupportedTypes` enumerates remote MAP content classes including `IM`.

## Dependencies
- Per-session interface under OBEX service.
- Message objects implement `org.bluez.obex.Message1`.

## Integration Role
Primary MAP data-plane control surface for mailbox synchronization and sending bMessage payloads.

## Risks
- Large folder listings can be expensive without offset/max filters.
- Date format and filter value typing must match strict expectations.

## Study Notes
- Use `ListFilterFields` at runtime to adapt field requests to server capability.
