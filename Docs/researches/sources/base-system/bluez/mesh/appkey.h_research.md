# Research: sources/base-system/bluez/mesh/appkey.h

## Purpose
Declares application-key lifecycle APIs and list/export helpers used by config server and net/key management.

## Important symbols/config
- Capacity constant: `MAX_APP_KEYS` (currently hardcoded 32).
- APIs: init/free/finalize/get/add/update/delete/list and net-index lookup.

## Dependencies
- Operates against `struct mesh_net` and mesh status codes.

## Integration role
Defines how app keys are bound to subnets and exposed to higher configuration logic.

## Risks
- Hardcoded max may diverge from runtime policy if not kept aligned with broader config.

## Study notes
Implementation behavior is in `appkey.c`, especially key refresh phase handling.
