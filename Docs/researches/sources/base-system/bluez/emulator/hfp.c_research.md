# Research: sources/base-system/bluez/emulator/hfp.c

## Purpose
Minimal standalone HFP gateway test client connecting to an abstract UNIX socket (`\0hfp-headset`) and echoing AT-command handling behavior.

## Important Symbols / Config
- `open_connection`: opens abstract UNIX stream socket and wraps fd in `hfp_gw`.
- Debug/command hooks: `hfp_gw_set_debug`, `hfp_gw_set_command_handler`.
- Current behavior: `command_handler` prints command then returns generic `HFP_RESULT_ERROR`.

## Dependencies
- `src/shared/mainloop.h`, `src/shared/hfp.h`, UNIX socket APIs.

## Integration Role
Utility executable for manual/automated HFP interaction checks against emulator headset endpoint.

## Risks
- Hardcoded abstract socket name and simplistic command handling limit interoperability.
- No reconnection/backoff logic.

## Study Notes
- Good entry point for testing transport and parser plumbing, not telephony feature completeness.
