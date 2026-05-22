# File Research: sources/base-system/bluez/doc/sdptool.rst

## Purpose
Manual page for `sdptool(1)` to query remote/local SDP records and mutate local SDP DB for testing.

## Important Symbols / Config
- Discovery commands: `search`, `browse`, `records`, `get`.
- Local mutation commands: `add`, `del`, `setattr`, `setseq`.
- Supports output modes `--tree`, `--raw`, `--xml`.
- Emphasizes that service manipulation uses numeric `record_handle` rather than service name.

## Dependencies
- Uses SDP protocol and local BlueZ SDP database.

## Integration Role
CLI diagnostic/admin utility for service discovery visibility and SDP record experiments.

## Risks
- `add/del` do not update adapter configuration and are intended only for SDP testing.
- Incorrect local record edits can create confusing discoverability behavior.

## Study Notes
- Capture `Service RecHandle` from browse/search before attempting record edits.
