# Research: sources/base-system/bluez/mesh/cfgmod.h

## Purpose
Configuration model opcode constants and init entrypoint for Config Server integration.

## Important symbols/config
- Defines SIG model IDs: `CONFIG_SRV_MODEL`, `CONFIG_CLI_MODEL`.
- Enumerates config opcodes (`OP_*`) used by server dispatcher in `cfgmod-server.c`.
- Declares `cfgmod_server_init`.

## Dependencies
- Shared by config model server logic and message encoding/decoding routines.

## Integration role
Central opcode map that keeps protocol handling readable and consistent.

## Risks
- Opcode mismatch with spec or client expectations causes silent config failures.

## Study notes
Use together with `cfg_srv_pkt` switch table for end-to-end request handling.
