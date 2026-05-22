# Research: `sources/base-system/bluez/profiles/network/network.conf`

## Purpose
Default configuration template for the network profile plugin.

## Important Symbols and Config
- Section: `[General]`.
- Optional key: `DisableSecurity=true` (commented out by default).
- Effective default behavior: security remains enabled.

## Dependencies
- Parsed by `manager.c:read_config()` via GLib `GKeyFile`.
- Passed into `server_init(secure)` to influence BT I/O security level and SDP security descriptor.

## Integration Role
Provides deploy-time toggle that controls whether incoming BNEP server sockets use medium vs low security and how service records advertise security requirements.

## Risks and Observations
- Small but high-impact knob: disabling security reduces link protection and alters advertised security descriptor.
- Because the key is commented in template, behavior depends on admin explicitly opting out.

## Study Notes
- No other keys are read in current code path.
- Missing/unreadable config is tolerated; secure default is retained.
