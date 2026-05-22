# Research: sources/base-system/bluez/tools/mesh/agent.h

## Purpose
Defines the mesh-agent OOB input/output API and request type model consumed by mesh tooling.

## Important Symbols
- Limits: `MAX_HEXADECIMAL_OOB_LEN`, `DECIMAL_OOB_LEN`, `MAX_ASCII_OOB_LEN`.
- `oob_type_t`: `NONE`, `HEXADECIMAL`, `DECIMAL`, `ASCII`, `OUTPUT`.
- Callback type: `agent_input_cb`.
- API surface:
- `agent_input_request(...)`
- `agent_output_request(...)`
- `agent_output_request_cancel()`
- `agent_completion()`
- `agent_input(...)` and `agent_release()` declarations (implementation is outside this file set).

## Dependencies
- Uses mesh tool conventions and fixed-size integer types from including C units.

## Integration Role
Small boundary header enabling provisioning/configuration modules to trigger user-auth workflows without direct shell coupling.

## Risks
- Header advertises `agent_input`/`agent_release` but corresponding definitions are not in `agent.c`; linkage depends on additional files.

## Study Notes
- API is intentionally minimal and callback-oriented for shell and non-shell usage.
