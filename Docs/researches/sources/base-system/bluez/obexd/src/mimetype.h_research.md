# Research: sources/base-system/bluez/obexd/src/mimetype.h

## Purpose
Declares MIME-type driver interface and object I/O watch callback contract.

## Important symbols/config
- `struct obex_mime_type_driver` operations: `open/close/read/write/flush/get_next_header/copy/move/remove`.
- Matching fields: `target`, `mimetype`, `who` (+ sizes).
- Watch callback type `obex_object_io_func(object, flags, err, user_data)`.

## Dependencies
- Implementers in plugins/services and dispatcher in `mimetype.c`.

## Integration role
Defines pluggable file/content backend ABI used by OBEX session engine.

## Risks
- Partial function-pointer implementation must be handled defensively by callers (several ops optional).

## Study notes
- `open` can communicate final/known object size through in/out pointer.
