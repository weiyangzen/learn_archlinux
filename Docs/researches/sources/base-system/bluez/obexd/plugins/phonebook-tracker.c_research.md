# Research: sources/base-system/bluez/obexd/plugins/phonebook-tracker.c

## Purpose
Large PBAP backend using Tracker SPARQL to serve contacts and call-history folders, including chunked vCard generation and cache building.

## Important symbols/config
- Extensive SPARQL query templates for contacts, call logs, counts, and URI-specific retrieval.
- `struct phonebook_data`: request state, callback wiring, contacts list, cancellation token, partial-send bookkeeping.
- Async query engine:
  - `query_tracker()` issues SPARQL query and starts async cursor iteration.
  - `async_query_cursor_next_cb()` feeds rows to callback-specific processors.
- Data-shaping helpers parse tracker-delimited fields into `phonebook_contact` structures:
  - `contact_add_numbers/emails/addresses/urls`, `contact_add_organization`.
- Partial transfer logic: sends up to `VCARDS_PART_COUNT` contacts per chunk and resumes with `OFFSET` continuation.
- Supports new-missed-calls counting for missed-call pull.

## Dependencies
- `libtracker-sparql`, GLib async/cancellable APIs.
- `vcard.c` generator helpers and `phonebook.h` interface.

## Integration role
- Advanced backend feeding PBAP with both address-book and call-log virtual folders (`pb`, `ich`, `och`, `mch`, `cch`).

## Risks
- Very high complexity; correctness relies on query schema stability and delimiter-based parsing conventions.
- Uses deprecated-style init (`g_type_init`), indicating legacy compatibility concerns.
- Static temporary state in `pull_contacts` (`temp_id`) can be fragile in concurrent/multi-request scenarios.

## Study notes
- Critical file for understanding full PBAP capabilities beyond basic contacts.
- Worth reviewing with Tracker ontology docs when debugging field mapping.
