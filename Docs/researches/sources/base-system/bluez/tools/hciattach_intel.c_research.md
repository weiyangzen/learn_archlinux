# Research: sources/base-system/bluez/tools/hciattach_intel.c

## Purpose
Intel UART attach backend for patch sequencing (`.bseq`) and baud-rate migration with RTS toggling.

## Important Symbols / Config
- Patch location constants:
- `PATCH_FILE_PATH "/lib/firmware/intel/"`
- `PATCH_SEQ_EXT ".bseq"`
- Patch model:
- `struct patch_entry` (`PATCH_TYPE_CMD`/`PATCH_TYPE_EVT` records).
- `intel_download_patch()` replays file and validates expected events.
- `pre_patch()` requests firmware version and opens corresponding patch file.
- `post_patch()` sends manufacturer command to finalize and waits for startup vendor event.
- `change_baudrate()` issues vendor speed command (`0xFC06`), changes host tty speed, validates completion.
- Entrypoint: `intel_init()` = change baud + patch device.

## Dependencies
- Shared `read_hci_event`, `set_speed` from `hciattach`.
- Termios modem-control ioctls (`TIOCMGET/TIOCMSET`) for RTS management.

## Integration Role
- Vendor module used by `hciattach` Intel profile to load runtime firmware patches.

## Risks
- Patch parser is strict binary format; partial/corrupt files can leave controller in transitional state.
- Baudrate rollback handling depends on status bytes and event timing.
- Fixed-size patch entry buffers can constrain future vendor payload changes.

## Study Notes
- `patch_error` distinguishes expected patch-miss/validation failures from transport I/O failures to decide post-patch path behavior.
