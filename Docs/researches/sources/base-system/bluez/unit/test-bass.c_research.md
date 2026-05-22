# Research: sources/base-system/bluez/unit/test-bass.c

## Purpose
BASS (Broadcast Audio Scan Service) ATT/GATT server-side protocol tests. The file validates service/characteristic discovery behavior and control-point error handling against scripted ATT request/response streams.

## Important Symbols / Config
- `struct test_data`: stores ATT script (`iov`, `iovcnt`) and runtime objects (`db`, `bass`, `server`, CCC state queue).
- `struct ccc_state`: tracks per-CCC descriptor subscription value.
- Large ATT script macros:
  - Discovery flows: `DISC_BASS_SER`, `DISC_BASS_CHAR`, `BASS_FIND_INFO`, etc.
  - Negative/control-point flows: `IGNORE_INVALID_SRC_ID`, `ADD_SRC_INVALID_PARAMS`, `OPCODE_NOT_SUPPORTED`, `INVALID_LEN`, `INVALID_SRC_ID`.
- CCC handlers: `gatt_ccc_read_cb`, `gatt_ccc_write_cb`, `gatt_notify_cb`.
- `test_server`: builds `gatt_db`, registers CCC hooks, creates `bt_bass`, attaches ATT, and runs scripted IO.
- Suites: `test_sggit()` and `test_spe()` register qualification-style tests.

## Dependencies
- BlueZ shared stack pieces: ATT, GATT DB/client/server, queue/io/tester utilities.
- BASS implementation: `src/shared/bass.h`.
- GLib + POSIX fd/socket utilities.

## Integration Role
- Exercises how BASS server exposes service model (primary service, chars, descriptors).
- Validates control-point behavior for invalid inputs and expected ATT errors.
- Confirms notification gating through CCC state before server emits notifications.

## Risks / Observations
- Heavy macro-based raw byte scripts are precise but difficult to review.
- Test readability depends on long inline protocol comments; drift between comments and bytes is possible.
- Coverage is server-focused; client-side BASS procedure behavior is outside this file.

## Study Notes
- Follow `test_server` lifecycle to see how simulated ATT transactions drive BASS.
- Compare each `SPE` macro with its comment to understand expected error code semantics.
- CCC path (`find_ccc_state`/`get_ccc_state`) is key for notification-related behavior.
