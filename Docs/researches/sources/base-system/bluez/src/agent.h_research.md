# Research: sources/base-system/bluez/src/agent.h

## Purpose
Declares agent-facing APIs and callback signatures used by pairing/authorization flows.

## Important symbols/config
- Callback typedefs: `agent_cb`, `agent_pincode_cb`, `agent_passkey_cb`.
- Request APIs: `agent_authorize_service`, `agent_request_pincode/passkey/confirmation/authorization`, `agent_display_*`, `agent_cancel`.
- Lookup/refcount: `agent_get`, `agent_ref`, `agent_unref`.
- Capability query: `agent_get_io_capability`.
- Manager lifecycle: `btd_agent_init`, `btd_agent_cleanup`.

## Dependencies
- Uses mgmt IO capability enum and `btd_device` pointers.

## Integration role
- Primary integration contract between device pairing logic and the D-Bus agent subsystem.

## Risks
- Caller must respect async callback ownership (`user_data`, `GDestroyNotify`) and avoid double-cancel patterns.

## Study notes
- Pair this header with `agent.c` to understand error-code semantics (`-EBUSY`, `-EINPROGRESS`, etc.).
