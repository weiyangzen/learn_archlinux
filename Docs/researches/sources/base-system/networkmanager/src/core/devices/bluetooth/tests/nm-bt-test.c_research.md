# Research: sources/base-system/networkmanager/src/core/devices/bluetooth/tests/nm-bt-test.c

Source group: `group-003952-27bf2655b95b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/devices/bluetooth/tests/nm-bt-test.c`

### Purpose
Small CLI test utility for NetworkManager Bluetooth code, focused on exercising BlueZ5 DUN connect/disconnect flow (`dun-connect`) with logging, timeout, and signal handling.

### Important symbols / configuration
- `WITH_BLUEZ5_DUN` (compile-time gate): enables all DUN test logic; otherwise command returns “compiled without bluetooth DUN support”.
- Global `gl` struct: holds argv, selected command, and shared `GMainLoop`.
- `MainCmdInfo`: command dispatch table; currently only `dun-connect -> do_dun_connect`.
- `DunConnectData`: runtime state for async DUN flow:
  - `NMBluez5DunContext *dun_context`
  - `GCancellable *cancellable`
  - source IDs for timeout and SIGTERM/SIGINT handlers.
- `_dun_connect_cb(...)`:
  - Handles async completion/progress from `nm_bluez5_dun_connect`.
  - Special case: `rfcomm_dev && !context` treated as intermediate notification (“Wait longer...”).
- `_timeout_cb`: cancels operation after 60s via `g_cancellable_cancel`.
- `_sig_term_cb` / `_sig_int_cb`: quit loop on signal; used after successful connect to keep session alive until interrupted.
- Logging setup:
  - `_NMLOG_DOMAIN LOGD_BT`
  - `nmtst_init_with_logging`, `nm_logging_init`, default `G_MESSAGES_DEBUG=all`.

### Dependencies
- GLib/GIO main loop + cancellables + UNIX signal sources.
- NetworkManager internals:
  - `nm-default-daemon.h`
  - `nm-bluez5-dun.h` (`nm_bluez5_dun_connect`, `nm_bluez5_dun_disconnect`, context type)
  - `nm-test-utils-core.h`
- Uses NM utility macros (`nm_clear_g_source`, `nm_streq0`, etc.).

### Integration role
- Test/debug harness in NM Bluetooth subsystem, not general runtime daemon path.
- Validates async DUN behavior against real adapter/remote arguments:
  - `argv[2]` adapter
  - `argv[3]` remote device
- Provides manual/system-level verification path for rfcomm device creation and hangup notifications.

### Risks / edge cases
- Two-phase callback contract is non-obvious (`rfcomm_dev` notification before final context/error); misuse could cause wrong assumptions in future tests.
- Single global loop/state makes extension to multiple concurrent commands harder.
- Hardcoded 60s timeout may be too short/long depending on environment.
- Signal handlers are installed only after successful connect; pre-connect interruption relies on normal loop exit paths.
- Error visibility depends on logging and callback sequencing.

### Study notes
- Track `nm_bluez5_dun_connect` callback semantics carefully: interim notify vs terminal success/failure.
- Compare this test flow with production Bluetooth device activation code to understand parity gaps.
- If adding commands, follow `MainCmdInfo` dispatch pattern and ensure source IDs are always cleared.

