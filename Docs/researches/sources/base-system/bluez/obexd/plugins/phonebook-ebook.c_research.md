# Research: sources/base-system/bluez/obexd/plugins/phonebook-ebook.c

## Purpose
PBAP backend implementation backed by Evolution Data Server (`libebook`), serving contacts from default address book.

## Important symbols/config
- Global EDS handles: `registry`, `address_book`, `book_client`.
- `struct query_context`: async request state (`queued_calls`, callback pointers, filters, accumulators).
- `evcard_to_string()`: optional attribute-mask filtering and mandatory-field inclusion by vCard version.
- APIs implemented: `phonebook_pull`, `phonebook_pull_read`, `phonebook_get_entry`, `phonebook_create_cache`, `phonebook_set_folder`, `phonebook_req_finalize`.
- Folder support intentionally limited to `/telecom` and `/telecom/pb` paths.

## Dependencies
- Evolution stack (`libebook`, `libedataserver`) and GLib async callbacks.
- PBAP contract types from `phonebook.h`.

## Integration role
- Full-featured contact source backend for PBAP using desktop address book data.

## Risks
- Global client objects imply single-process shared state and startup dependency on EDS service availability.
- Memory ownership around some EDS-returned strings is delicate; misuse could leak or over-free.
- Cancellation complexity: finalize defers freeing until queued async calls complete.

## Study notes
- Strong example of asynchronous backend implementation that adheres to PBAP core callback pattern.
