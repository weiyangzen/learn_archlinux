# Research: sources/base-system/bluez/profiles/audio/source.c

## Purpose
Implements A2DP source service state machine, symmetric to sink side but for source SEP selection/streaming.

## Important Symbols / Config
- State enum mapping strings: `SOURCE_STATE_*`.
- `struct source` mirrors `struct sink`: service/session/stream refs, callback IDs, connect/disconnect transaction IDs.
- Main flow:
  - `source_connect()` -> `source_setup_stream()` -> discovery -> `a2dp_select_capabilities(SEP_TYPE_SOURCE)` -> `a2dp_config`.
- Stream/session callbacks update state and complete connection/disconnection events.
- Public state callback list via `source_add_state_cb` / `source_remove_state_cb`.

## Dependencies
- A2DP/AVDTP stack + BlueZ service/device framework.
- GLib/DBus utility includes and shared queue helpers.

## Integration Role
- Profile layer uses this to establish source-role media streaming sessions.
- Exposes similar API surface to sink module for consistent orchestration.

## Risks / Edge Cases
- Same transaction-cancel race sensitivities as sink module.
- In `select_complete`, `caps == NULL` is treated as failure; backend capability negotiation must always provide caps.
- Disconnect logic returns protocol close result directly; completion is callback-driven.

## Study Notes
- Diff against `sink.c` to isolate source-specific differences (SEP type and minor checks).
- Useful reference for adding role-neutral helpers if refactoring duplicated logic.
