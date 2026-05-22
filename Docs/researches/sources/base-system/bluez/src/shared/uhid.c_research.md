# uhid.c Research

## Purpose
Implements BlueZ userspace UHID wrapper for creating virtual HID devices, dispatching kernel UHID events, input forwarding, and optional replay of report transactions.

## Important Symbols and Config
- `struct bt_uhid` manages refcount, `io` channel, callback registry, pending input queue, creation/start flags, device type, and replay state.
- Event subscription: `bt_uhid_register/unregister/unregister_all` with per-event callback dispatch.
- Device lifecycle: `bt_uhid_create()`, `bt_uhid_destroy()`, `bt_uhid_created()`, `bt_uhid_started()`.
- Input path: `bt_uhid_input()` queues reports before `UHID_START`, then sends once started.
- Report reply helpers: `bt_uhid_set_report_reply()`, `bt_uhid_get_report_reply()`.
- Replay subsystem (`struct uhid_replay`) records outbound/inbound `UHID_GET/SET_REPORT` transactions and can re-inject sequence via `bt_uhid_replay()`.

## Dependencies
- Linux UHID API (`<linux/uhid.h>`), BlueZ `io`, `queue`, `util`.
- Device node `/dev/uhid` for default constructor.

## Integration Role
Critical bridge between Bluetooth HID profile logic and Linux input subsystem virtualization.

## Risks and Edge Cases
- Callback removal during notification is deferred via `removed` flag; misuse can still lead to complex lifetime interactions.
- Replay mode is stateful and pointer-queue based; partial/inconsistent transaction streams may produce non-obvious behavior.
- Keyboard-specific destroy behavior (`force` defaults false for keyboards) preserves state but may surprise callers expecting hard teardown.

## Study Notes
- Start-event gating avoids losing early HID input while kernel device setup completes.
