# Research: sources/base-system/bluez/tools/mesh/agent.c

## Purpose
Implements interactive OOB (out-of-band) agent I/O for mesh provisioning/config flows: prompts user for hexadecimal/decimal/ASCII input and reports responses back through callback hooks.

## Important Symbols
- `struct input_request pending_request`: single global request state machine.
- `agent_input_request(...)`: starts typed user-input request.
- `agent_output_request(...)`, `agent_output_request_cancel()`: one-way output prompt lifecycle.
- `agent_completion()`: indicates whether a request is active.
- Parsers/helpers: `str2hex`, `power_ten`, `response_hexadecimal`, `response_decimal`, `response_ascii`.

## Dependencies
- `src/shared/shell.h` (`bt_shell_prompt_input`, prompt release/print).
- `bluetooth/bluetooth.h` for endian helper used in decimal packing (`bt_put_be32`).
- Public API contract in `agent.h`.

## Integration Role
Provides UX glue between provisioning state machines and terminal operator input. Other mesh tool components can request secure OOB values without embedding prompt logic.

## Risks
- Global singleton state allows only one active request; concurrent workflows would conflict.
- `atoi`-based decimal parsing has weak validation (non-numeric strings coerce to 0).
- Input length checks are asymmetric (decimal length checked only against string length, not numeric range semantics beyond digit count).

## Study Notes
- Request types are explicit (`HEXADECIMAL`, `DECIMAL`, `ASCII`, `OUTPUT`) and easy to extend.
- Prompt style differs between request types (`AGENT_PROMPT` vs literal `"mesh"`).
