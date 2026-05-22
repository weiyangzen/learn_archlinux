# File Research: sources/base-system/bluez/doc/org.bluez.obex.PhonebookAccess.rst

## Purpose
Specifies `org.bluez.obex.PhonebookAccess1` for PBAP selection, listing, retrieval, search, counters, and field introspection.

## Important Symbols / Config
- Selection anchor: `Select(location, phonebook)` must run before other operations.
- Retrieval/listing methods: `PullAll`, `List`, `Pull`, `Search`, `GetSize`, `UpdateVersion`, `ListFilterFields`.
- Filters include `Format`, `Order`, paging, field projection, logical field filters (`FilterAll`/`FilterAny`), missed-call reset.
- Properties: `Folder`, optional `DatabaseIdentifier`, `PrimaryCounter`, `SecondaryCounter`, `FixedImageSize`.

## Dependencies
- Requires PBAP-capable OBEX session.
- Shares transfer tracking contract via `Transfer1`.

## Integration Role
Core API for contacts/call-history sync and incremental change tracking (counter properties).

## Risks
- Operation availability depends on selected folder type (e.g., missed-call reset constraints).
- Field name set is large and case-sensitive; validation required.
- Some operations return `Forbidden` on server policy/state.

## Study Notes
- Use `UpdateVersion` + counter properties to avoid full re-pulls when possible.
