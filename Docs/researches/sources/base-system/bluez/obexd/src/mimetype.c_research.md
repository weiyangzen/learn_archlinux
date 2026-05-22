# Research: sources/base-system/bluez/obexd/src/mimetype.c

## Purpose
Maintains MIME-type driver registry and asynchronous object I/O watch callbacks.

## Important symbols/config
- Driver list: `obex_mime_type_driver_register/unregister/find`.
- Matching dimensions: target UUID bytes, `who` bytes, MIME type (case-insensitive).
- Fallback order in find: exact -> non-who-specific -> target default -> global default.
- I/O watch registry: `obex_object_set_io_watch`, `obex_object_set_io_flags`, `obex_object_reset_io_watch`.

## Dependencies
- GLib GSList management.
- `memncmp0` comparison helper from `obex.c`.

## Integration role
Enables protocol core (`obex.c`) to route GET/PUT/ACTION object handling to correct storage/content backend and coordinate async readiness.

## Risks
- Duplicate registration prevented only by key tuple match; semantic overlaps remain possible.
- Watch callback removal during iteration depends on careful list checks already present.

## Study notes
- Clear extensibility seam for new content types and alternate backing stores.
