# Research: `sources/base-system/bluez/profiles/audio/control.c`

## Purpose
`control.c` implements the audio control-plane helpers used by profile modules for connection/session control and state notifications. In classic BlueZ layout this file acts as shared control glue between profile backends and exported interfaces.

## Important symbols/config
- Control object/session structures tied to a device and transport context.
- Entry points for:
  - creating/removing control sessions
  - registering callbacks/listeners
  - emitting state changes to upper layers
- Error/status mapping helpers that normalize backend outcomes before publication.

## Dependencies
- Declared API in `control.h`.
- BlueZ core device/profile management, queues, and utility functions.
- Potential interaction with AVRCP/media pathways and LE Audio control events depending on build/profile mix.

## Integration role
- Shared adapter layer to reduce duplicated control-session logic across audio profiles.
- Maintains consistent lifecycle semantics for control instances regardless of profile-specific backend.

## Risks and maintenance concerns
- Lifecycle mismatch between device disconnect and control object teardown can leak callbacks.
- Event ordering bugs can present stale or duplicate states to consumers.
- Cross-profile reuse means a regression here can impact multiple audio features at once.

## Study notes
- Read with `control.h` first, then trace each public function call site in profile modules.
- Validate disconnect/reconnect behavior explicitly; most subtle bugs are teardown-order related.

