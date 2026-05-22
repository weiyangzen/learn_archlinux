# Research: sources/base-system/bluez/obexd/plugins/pbap.c

## Purpose
Implements PBAP server core (PullPhoneBook, PullvCardListing, PullvCardEntry, SetPath) and mediates between OBEX requests and pluggable phonebook backends.

## Important symbols/config
- `struct pbap_session`: current virtual folder, parsed app params, contact cache, active object.
- `struct pbap_object`: response buffer/app params/async request state.
- `parse_aparam()`: decodes ORDER, SEARCHVALUE, FILTER, FORMAT, MAXLISTCOUNT, OFFSET with defaults.
- Cache subsystem (`cache_entry`, `sort_entries`, `generate_response`) supports listing sort/search semantics.
- Async callbacks:
  - `phonebook_size_result()` for size-only queries.
  - `query_result()` for pull/get entry payload chunks.
  - `cache_ready_notify()` and `cache_entry_done()` for deferred listing/entry fetch.
- Registers 3 MIME drivers (`x-bt/phonebook`, `x-bt/vcard-listing`, `x-bt/vcard`) plus PBAP service.

## Dependencies
- `phonebook.h` backend API.
- `gobex-apparam` for PBAP application parameter encode/decode.
- Manager APIs and shared `string_read` helper.

## Integration role
- Central PBAP protocol engine; backend implementations (dummy/ebook/tracker) only supply contact/caching data.

## Risks
- Asynchronous chunking uses repeated `phonebook_pull_read`; backend contract violations can stall transfers.
- Cache invalidation strategy is coarse (invalidates on setpath and some listing operations).
- Error translation may collapse backend-specific causes to generic OBEX errors.

## Study notes
- Best entry for PBAP behavior and app parameter semantics.
- Includes PTS interoperability fallback when mandatory app params are omitted.
