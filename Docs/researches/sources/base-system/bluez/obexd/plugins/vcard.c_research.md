# Research: sources/base-system/bluez/obexd/plugins/vcard.c

## Purpose
Formats in-memory contact structures into PBAP/IrMC-compliant vCard text (2.1/3.0), including escaping, quoted-printable encoding, field filtering, and call-datetime extension.

## Important symbols/config
- Comprehensive filter bit constants (`FILTER_*`) matching PBAP vCard attribute mask bits.
- Escaping/encoding pipeline:
  - `set_escape`, `add_slash`, `escape_semicolon`
  - quoted-printable helpers (`vcard_qp_print_encoded`, line folding handling).
- Field emitters: name/FN/TEL/email/url/org/address/tags/call-datetime.
- `phonebook_add_contact()`: top-level serializer applying defaults and mandatory fields by format.
- Memory cleanup helpers: `phonebook_contact_free()`, `phonebook_addr_free()`.

## Dependencies
- GLib `GString` and data structures.
- Data-model types from `vcard.h`.

## Integration role
- Shared serialization engine used primarily by Tracker-based phonebook backend (and conceptually any backend producing `phonebook_contact`).

## Risks
- Complex encoding/escaping logic can be interoperability-sensitive with strict clients.
- Fixed buffer sizes (`LEN_MAX`) may truncate exceptionally long attribute values.

## Study notes
- Central file for PBAP output correctness; protocol bugs often surface here even when backend data is valid.
