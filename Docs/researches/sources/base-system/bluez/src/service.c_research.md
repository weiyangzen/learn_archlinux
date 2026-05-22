# Research: sources/base-system/bluez/src/service.c

## Purpose
Implements per-device per-profile service state machine and dependency-aware connect/disconnect coordination.

## Important symbols/config
- Core struct: `struct btd_service` with refs, state, error, initiator flag, allowed flag, dependency queues.
- States: `UNAVAILABLE`, `DISCONNECTED`, `CONNECTING`, `CONNECTED`, `DISCONNECTING`.
- State transition engine: `change_state` + global callback list `state_callbacks`.
- Public APIs: creation/removal, refcounting, connect/disconnect/accept, completion callbacks, getters.
- Dependency logic:
  - `add_depends()` builds runtime dependencies from profile `after_services` UUID list.
  - `service_ready()`/`depends_ready()` trigger post-dependency callback execution.

## Dependencies
- BlueZ device/profile/adapter APIs and shared queue implementation.

## Integration role
Central finite-state controller used by profile implementations and device orchestration.

## Risks
- Incorrect callback completion usage by profiles can deadlock state or leave stale dependency edges.
- Dependency cycles are not explicitly rejected here; behavior depends on ordering and completion callbacks.

## Study notes
- `btd_service_set_allowed(false)` forcibly disconnects active/connecting services.
- `initiator` is reset when state returns to `DISCONNECTED`.
