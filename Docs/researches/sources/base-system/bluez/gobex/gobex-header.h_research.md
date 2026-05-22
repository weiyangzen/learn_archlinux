# Research: sources/base-system/bluez/gobex/gobex-header.h

## Purpose
Declares OBEX header constants and the public typed header API.

## Important symbols/config
- Header ID constants (examples):
  - `G_OBEX_HDR_NAME`, `TYPE`, `LENGTH`, `BODY`, `BODY_END`, `CONNECTION`, `APPARAM`, `AUTHCHAL`, `AUTHRESP`, `SRM`, `SRMP`.
- Action/SRM/SRMP value constants:
  - `G_OBEX_ACTION_COPY/MOVE/SETPERM`.
  - `G_OBEX_SRM_DISABLE/ENABLE/INDICATE`.
  - `G_OBEX_SRMP_NEXT/WAIT/NEXT_WAIT`.
- Opaque handle: `GObexHeader`.
- Core API groups:
  - getters (`get_unicode/bytes/uint8/uint32/apparam`),
  - constructors,
  - list-builder (`g_obex_header_create_list`),
  - id/length access,
  - codec + free.

## Dependencies
- GLib.
- `gobex-defs.h`, `gobex-apparam.h`.

## Integration role
- Shared protocol dictionary and header API used by packet/core/transfer layers for request and response composition/parsing.

## Risks
- IDs are numeric macros; no compile-time guard against using incompatible value type for a given header ID.

## Study notes
- This file is the central mapping for most OBEX header semantics in the subsystem.
