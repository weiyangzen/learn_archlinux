# File Research: sources/base-system/bluez/doc/rctest.rst

## Purpose
Manual page for `rctest(1)`, a legacy RFCOMM communication test utility.

## Important Symbols / Config
- Modes cover listen/send/receive/dump/connect/reconnect/multi-connect.
- Options include channel/UUID selection, frame count/delay tuning, auth/encryption/secure flags.
- Supports loading packet data from file and timestamping.

## Dependencies
- Exercises kernel RFCOMM stack and BlueZ user-space tooling.
- Related protocol docs: `rfcomm-protocol.rst`.

## Integration Role
Serves as quick diagnostic tool for RFCOMM behavior and link policy testing.

## Risks
- Old utility/document date; command behavior may differ on modern stacks.
- Insecure flag combinations can produce misleading security expectations in tests.

## Study Notes
- Useful for scripted stress tests (`-c`, `-m`, frame pacing options).
