# Research: sources/base-system/bluez/mesh/friend.h

## Purpose
Declares friend-feature control opcodes and public friend-processing entrypoints.

## Important symbols/config
- Friend opcodes: request/inquiry/confirm/sub-list add/remove/negotiate/clear.
- APIs: `friend_request`, `friend_poll`, `friend_clear`, `friend_clear_confirm`, `friend_sub_add`, `friend_sub_del`.

## Dependencies
- Works with `mesh_net` and `mesh_friend` internal structures.

## Integration role
Header-level interface between net transport handling and friend feature state machine.

## Risks
- Opcode values must stay aligned with transport decode logic.

## Study notes
Implementation details and timeout behavior are in `friend.c`.
