# Research: sources/base-system/bluez/obexd/plugins/phonebook.h

## Purpose
Defines PBAP backend interface and shared constants for phonebook virtual filesystem paths, app-parameter schema, and callback contracts.

## Important symbols/config
- Path constants for PBAP folders/files (`PB_CONTACTS`, `PB_CALLS_*`, `PB_DEVINFO`, etc.).
- `struct apparam_field`: normalized PBAP parameters (`maxlistcount`, `offset`, `filter`, `format`, sort/search fields).
- Callback types:
  - `phonebook_cb` (payload parts + counts + missed calls + `lastpart` flag)
  - `phonebook_entry_cb` and `phonebook_cache_ready_cb` for listing cache population.
- Required API surface: init/exit, set_folder, pull/pull_read, get_entry, create_cache, finalize.

## Dependencies
- GLib types and stdint-based integral types.

## Integration role
- Core abstraction layer between PBAP/IrMC protocol plugins and backend implementations (dummy/ebook/tracker).

## Risks
- Contract is behavior-rich but lightly type-constrained; backend misimplementation can break PBAP semantics.

## Study notes
- Read comments on `phonebook_pull_read` and `phonebook_req_finalize`; they define mandatory lifecycle behavior.
