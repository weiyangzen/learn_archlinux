# Research: sources/base-system/bluez/tools/mesh/model.h

## Purpose
Defines generic model abstraction used by mesh tool components to register send/receive/bind/publication behavior.

## Important Symbols
- `VENDOR_ID_INVALID` marker.
- Function typedefs for send (`model_send_msg_func_t`, `model_send_pub_func_t`), receive, bind, and publication handlers.
- `struct model_pub`: publication payload (app index, address/label, ttl, period/retransmit fields).
- `struct model_ops`: operation table.
- `struct model_info`: model descriptor (`ops`, `mod_id`, `vendor_id`).

## Dependencies
- Shared by config client (`cfgcli`) and likely other tool models.

## Integration Role
Provides plugin-like interface so each model can hook shell transport and handle incoming mesh messages uniformly.

## Risks
- Function-pointer contracts rely on caller discipline; no compile-time guard for optional ops.

## Study Notes
- Publication representation mirrors configuration model publication status/set fields closely.
