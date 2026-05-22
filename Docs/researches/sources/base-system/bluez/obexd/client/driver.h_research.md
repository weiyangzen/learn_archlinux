# Research: sources/base-system/bluez/obexd/client/driver.h

## Purpose
Defines client driver abstraction for service-specific OBEX behavior and registration APIs.

## Important symbols/config
- `struct obc_driver` fields:
  - identity: `service`, `uuid`
  - connect target: `target`, `target_len`
  - optional feature app-param provider: `supported_features(session)`
  - lifecycle hooks: `probe(session)`, `remove(session)`
- APIs: `obc_driver_register`, `obc_driver_unregister`, `obc_driver_find`.

## Dependencies
- Relies on forward-declared `struct obc_session` in included compilation units.

## Integration role
Contract between generic session engine (`session.c`) and service modules implementing D-Bus surfaces.

## Risks
- `target` pointer ownership/lifetime is external; usually static constants.

## Study notes
- `supported_features` enables per-profile OBEX Connect app params (used notably by PBAP/MAP).
