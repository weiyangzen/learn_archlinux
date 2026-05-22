# Research: sources/base-system/bluez/obexd/plugins/messages.h

## Purpose
Defines MAP backend interface contract used by MAS plugin, including data structures, property bitmasks, callback signatures, and async semantics.

## Important symbols/config
- Property mask constants `PMASK_*` used for message-listing field presence.
- Core structs: `messages_message`, `messages_event`, `messages_filter`.
- Feature flags for `messages_get_message`: `MESSAGES_ATTACHMENT`, `MESSAGES_UTF8`, `MESSAGES_FRACTION`, `MESSAGES_NEXT`.
- Mandatory async callback contract and `-EAGAIN` behavior expectations are documented inline.

## Dependencies
- GLib (`gboolean`) and stdint types.

## Integration role
- Stable abstraction boundary between MAS protocol logic and storage-specific backends.

## Risks
- API correctness depends on backend honoring callback sequencing rules; violations cause protocol-layer misframing.
- No compile-time enforcement for required fields under each MAP request mode.

## Study notes
- Read this header first when implementing a new MAP backend.
