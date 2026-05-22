# Research: sources/base-system/bluez/gobex/gobex-apparam.h

## Purpose
Public API declaration for OBEX application-parameter container (`GObexApparam`) and typed read/write helpers.

## Important symbols/config
- Opaque type: `typedef struct _GObexApparam GObexApparam;`
- Core API:
  - `g_obex_apparam_decode()`, `g_obex_apparam_encode()`.
- Mutation API:
  - `g_obex_apparam_set_bytes`, `_set_uint8/_uint16/_uint32/_uint64`, `_set_string`.
- Access API:
  - `g_obex_apparam_get_bytes`, `_get_uint8/_uint16/_uint32/_uint64`, `_get_string`.
- Lifecycle:
  - `g_obex_apparam_free()`.

## Dependencies
- GLib base types (`guint8`, `gsize`, `gboolean`, `gssize`).

## Integration role
- Consumed by gobex header and core protocol layers to represent OBEX tagged parameters in a typed form.
- Provides stable boundary hiding internal hash-table/tag representation.

## Risks
- Header contract does not document ordering semantics for encode output.
- String setter API implies caller may pass mutable/immutable pointer; implementation currently mutates on truncation.

## Study notes
- Interface is intentionally minimal and centered on OBEX-style tag IDs.
- Opaque handle allows internals to change without ABI impact.
