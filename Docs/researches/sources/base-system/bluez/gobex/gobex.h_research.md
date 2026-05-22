# Research: sources/base-system/bluez/gobex/gobex.h

## Purpose
Public top-level gobex API: object lifecycle, request/response primitives, request-handler hooks, suspend/resume controls, high-level client operations, and transfer helpers.

## Important symbols/config
- Transport enum:
  - `G_OBEX_TRANSPORT_STREAM`, `G_OBEX_TRANSPORT_PACKET`.
- Callback signatures:
  - `GObexFunc`, `GObexRequestFunc`, `GObexResponseFunc`.
- Core APIs:
  - `g_obex_send`, `g_obex_send_req`, `g_obex_cancel_req`, `g_obex_send_rsp`.
  - request handler registration/removal.
  - `g_obex_suspend/resume`, `g_obex_srm_active`, `g_obex_drop_tx_queue`.
- Lifecycle:
  - `g_obex_new`, `g_obex_ref`, `g_obex_unref`.
- High-level ops:
  - connect/disconnect/setpath/mkdir/delete/copy/move/abort.
- Transfer APIs:
  - PUT/GET request and response helper families; cancel by transfer ID.
- Error helpers:
  - `g_obex_strerror`, `g_obex_errno_to_rsp`.

## Dependencies
- GLib types, varargs.
- `gobex-defs.h`, `gobex-packet.h`.

## Integration role
- Canonical public header for gobex consumers in BlueZ.
- Exposes layered APIs so users can choose low-level packet control or higher-level transfer/client convenience.

## Risks
- API correctness depends on caller honoring callback threading/main-loop assumptions and packet/header contracts.
- Many variadic interfaces (`...`) are ergonomic but type-unsafe.

## Study notes
- Header cleanly mirrors implementation layering: transport core first, then client convenience, then transfer helpers.
