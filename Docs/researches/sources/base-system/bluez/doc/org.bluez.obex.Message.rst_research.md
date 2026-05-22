# File Research: sources/base-system/bluez/doc/org.bluez.obex.Message.rst

## Purpose
Defines `org.bluez.obex.Message1` object model for MAP message entities and message retrieval.

## Important Symbols / Config
- Method: `Get(targetfile, attachment)` returning transfer object/properties.
- Rich metadata properties: sender/recipient fields, type, size, status, priority/read/sent/protected flags.
- Conversation metadata includes required `ConversationId` and required `Direction`.

## Dependencies
- Created/queried through `MessageAccess1.ListMessages`.
- Transfer behavior delegated to `Transfer1`.

## Integration Role
Represents individual messages as first-class D-Bus objects for mailbox UIs and sync logic.

## Risks
- Property availability varies; several are optional.
- Write flags (`Read`, `Deleted`) can mutate remote state and need explicit UX safeguards.

## Study Notes
- Message `Type` enum spans email/SMS/MMS families; normalize carefully in cross-device clients.
