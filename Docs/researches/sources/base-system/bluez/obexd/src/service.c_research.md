# Research: sources/base-system/bluez/obexd/src/service.c

## Purpose
Maintains registry of OBEX service drivers and provides lookup/list utilities by service bitmask and target/who identifiers.

## Important symbols/config
- Global registry `drivers`.
- `obex_service_driver_register/unregister` with duplicate-service guard.
- `obex_service_driver_find(...)` matches `who` (optional) and `target` via `memncmp0`.
- `obex_service_driver_list(services)` returns all or filtered list; filtered result may be newly allocated.
- Registration priority: drivers with `who` are prepended to increase specificity.

## Dependencies
- GLib GSList.
- `memncmp0` from `obex.h`/`obex.c`.

## Integration role
Service-dispatch backbone used by `obex.c` at CONNECT time and by `server.c` to build listener matrix.

## Risks
- Service uniqueness keyed only on `service` bit value; variants sharing same bit cannot coexist.
- Caller must know whether returned list is owned (filtered case) or borrowed (services==0).

## Study notes
- Ordering strategy is a subtle but important specificity control for WHO-aware services.
