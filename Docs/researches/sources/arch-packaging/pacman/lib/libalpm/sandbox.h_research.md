# sandbox.h Research

## Purpose
Declares sandbox utility and callback relay interfaces for libalpm internals.

## Important Symbols / Config
- `_alpm_use_sandbox(alpm_handle_t*)`
- `_alpm_sandbox_callback_t` (`ALPM_SANDBOX_CB_LOG`, `ALPM_SANDBOX_CB_DOWNLOAD`)
- `_alpm_sandbox_callback_context` with `callback_pipe` descriptor
- Callback emitters: `_alpm_sandbox_cb_log`, `_alpm_sandbox_cb_dl`
- Callback processors: `_alpm_sandbox_process_cb_log`, `_alpm_sandbox_process_cb_download`

## Dependencies
- Requires ALPM types (`alpm_handle_t`, log level and download event types), `stdarg` semantics in log callback.

## Integration Role
Defines the serialization boundary between sandboxed child operations and parent-side callback execution.

## Risks
- ABI-style coupling between enum/context layout and implementation framing.

## Study Notes
The header encodes a lightweight in-process RPC scheme over pipes; any new callback class requires enum and parser updates in lockstep.
