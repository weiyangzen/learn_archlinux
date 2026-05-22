# Research: sources/base-system/bluez/obexd/src/manager.c

## Purpose
Implements OBEX D-Bus management surface: agent registration/authorization, session and transfer object exposure, and transfer state signaling.

## Important symbols/config
- D-Bus paths/interfaces rooted at `/org/bluez/obex`.
- Agent model: single global `struct agent` with owner bus name, path, auth state, rename directives.
- Transfer model: `struct obex_transfer` with status enum (`queued/active/complete/error`).
- Methods: `RegisterAgent`, `UnregisterAgent`, transfer `Cancel`, session `GetCapabilities` (currently NotSupported).
- Authorization flow: `manager_request_authorization()` calls agent `AuthorizePush` with timeout (`TIMEOUT=60*1000`).
- Property emission optimization: flush on `Size`/`Status` changes.

## Dependencies
- `gdbus` + dbus pending call APIs.
- Internal types from `obex-priv.h` and service/session plumbing.

## Integration role
Bridges protocol-layer session transfer events to external D-Bus clients and delegates push authorization decisions to a user agent.

## Risks
- Single-agent global design prevents multi-client arbitration.
- Synchronous wait loop (`g_main_context_iteration`) in auth path can create reentrancy complexity.
- Potential callback/watch ordering edge cases when agent disconnects mid-request.

## Study notes
- Transfer/session object paths are generated from in-memory monotonic IDs, not persisted across daemon restarts.
