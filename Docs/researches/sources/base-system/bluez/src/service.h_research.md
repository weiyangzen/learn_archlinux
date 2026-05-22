# Research: sources/base-system/bluez/src/service.h

## Purpose
Declares `btd_service` state enum and APIs for service lifecycle, connection control, callbacks, and profile-facing completion hooks.

## Important symbols/config
- `btd_service_state_t` enum.
- Creation/probe/remove APIs for core.
- Connection APIs (`btd_service_connect`, `btd_service_disconnect`, `service_accept`, `service_set_connecting`).
- Callback registration: `btd_service_add_state_cb`, `btd_service_remove_state_cb`.
- Accessors and user-data storage APIs.

## Dependencies
- Forward declares profile/device/service types.

## Integration role
Primary interface contract between BlueZ core and profile implementations.

## Risks
- Callers must pair async profile actions with `*_complete()` callbacks to keep state coherent.

## Study notes
- `allowed` accessors support policy gating separate from transport state.
