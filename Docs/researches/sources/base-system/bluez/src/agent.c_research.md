# Research: sources/base-system/bluez/src/agent.c

## Purpose
Implements agent manager (`org.bluez.AgentManager1`) and runtime pairing/security interaction with external D-Bus agents (`org.bluez.Agent1`). Handles request dispatch, callback demux, default-agent selection, and timeout/cancel behavior.

## Important symbols/config
- Global stores: `agent_list` hash table and `default_agents` queue.
- Main types: `struct agent`, `struct agent_request`, `agent_request_type_t`.
- Request workflows: authorization, passkey, pincode, confirmation, display pincode/passkey.
- Timeout constant: `REQUEST_TIMEOUT` (60s).
- Capability propagation: default-agent changes trigger `adapter_set_io_capability` via `btd_adapter_foreach`.
- D-Bus management methods: `RegisterAgent`, `UnregisterAgent`, `RequestDefaultAgent`.

## Dependencies
- D-Bus pending-call APIs, adapter/device helpers, mgmt IO capability parser, BlueZ error/log helpers, shared queue.

## Integration role
- Security control point for pairing UX and policy approval; used by device/bonding flows to request user decisions.
- Couples per-agent in-flight request model to adapter-level IO capability state.

## Risks
- Single in-flight request per agent simplifies semantics but can become a contention point in busy environments.
- Callback/lifetime ordering is subtle (`agent_ref/unref`, `agent->request` clearing, destroy-notify); regressions can cause leaks or UAF.
- Address matching in `agent_has_request` is nontrivial and should be regression-tested for role-reversal cases.

## Study notes
- Trace cancellation paths (`agent_cancel`, disconnect, no-reply errors) and ensure client callbacks are always completed exactly once.
