# Research: sources/base-system/bluez/obexd/plugins/vcard.h

## Purpose
Declares contact data model and serializer/free APIs used by PBAP backends and vCard generation code.

## Important symbols/config
- Enums for number/address/call categories:
  - `phonebook_number_type`
  - `phonebook_field_type`
  - `phonebook_call_type`
- Core structs:
  - `phonebook_field`
  - `phonebook_addr`
  - `phonebook_contact` (includes identity, names, telecom fields, org fields, call metadata).
- API:
  - `phonebook_add_contact(...)`
  - `phonebook_contact_free(...)`
  - `phonebook_addr_free(...)`

## Dependencies
- GLib list/string types expected by struct fields and function signatures.

## Integration role
- Shared model contract between tracker/phonebook data assembly and vCard output formatter.

## Risks
- Manual memory ownership across nested GSLists requires strict cleanup discipline.

## Study notes
- Provides the semantic shape of contact data expected by `vcard.c`.
