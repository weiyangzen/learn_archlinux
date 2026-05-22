# Research: sources/base-system/bluez/obexd/src/obex.h

## Purpose
Public protocol utility header for session-level operations and constants.

## Important symbols/config
- Sentinels: `OBJECT_SIZE_UNKNOWN (-1)`, `OBJECT_SIZE_DELETE (-2)`, `TARGET_SIZE (16)`.
- Transfer start APIs: `obex_get_stream_start`, `obex_put_stream_start`.
- Metadata accessors: name/destname/type/size/action/app params/non-header data/peer/sock names.
- File operations through MIME driver: `obex_remove`, `obex_copy`, `obex_move`.
- `memncmp0` null-safe byte comparison helper declaration.

## Dependencies
- Internal `obex_session` type and `obex.c` implementation.

## Integration role
Stable interface used by service implementations to interact with active session state and stream helpers.

## Risks
- Exposes many helpers over opaque session pointer; misuse may cause sequencing errors if called outside expected operation windows.

## Study notes
- Separates higher-level service logic from raw packet parsing concerns.
