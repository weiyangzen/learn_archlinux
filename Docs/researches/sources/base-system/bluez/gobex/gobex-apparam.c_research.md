# Research: sources/base-system/bluez/gobex/gobex-apparam.c

## Purpose
Implements OBEX application-parameters (TLV-like) container handling: decode from raw bytes, encode to bytes, set/get typed tag values, and lifecycle management.

## Important symbols/config
- `struct _GObexApparam`: wraps a `GHashTable *tags` keyed by tag ID.
- `struct apparam_tag` (packed): `{ id, len, value[] }` storage for each tag.
- Decode path:
  - `apparam_tag_decode()` parses one tag with size checks.
  - `g_obex_apparam_decode()` loops over buffer and builds hash table.
- Encode path:
  - `tag_encode()` serializes one tag.
  - `g_obex_apparam_encode()` iterates hash table and writes all tags.
- Typed setters/getters:
  - `set/get_uint8|uint16|uint32|uint64`, `set/get_string`, `set/get_bytes`.
  - Numeric values are stored in network order.
- Ownership:
  - `g_obex_apparam_set_bytes()` replaces existing tag by ID.
  - `g_obex_apparam_free()` unreferences table and frees container.

## Dependencies
- GLib: `GHashTable`, allocation helpers, endian helpers.
- Local debug facility: `g_obex_debug` (`gobex-debug.h`).
- Standard C: `memcpy`, `strlen`.

## Integration role
- Used by header-layer helpers (`gobex-header.c`) to construct/decode `G_OBEX_HDR_APPARAM`, `AUTHCHAL`, `AUTHRESP`, etc.
- Serves as the typed parameter substrate for authentication and protocol extensions in higher layers.

## Risks
- `g_obex_apparam_set_string()` mutates input when truncating (`((char *) value)[...] = '\0'`), unsafe if caller passes immutable string.
- Encoding order depends on `GHashTable` iteration, so serialized tag order is non-deterministic.
- Getter length checks use `< sizeof(dest)` (allows oversize fields), permissive but potentially masks malformed peers.

## Study notes
- Data model is simple TLV keyed by `guint8 id`; duplicate IDs collapse to last value.
- Parse failure is strict: if trailing undecodable bytes remain, decode returns `NULL`.
- Fits OBEX’s app-parameter conventions while keeping allocation footprint low.
