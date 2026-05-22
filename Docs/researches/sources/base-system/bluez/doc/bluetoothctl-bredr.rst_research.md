# Research: sources/base-system/bluez/doc/bluetoothctl-bredr.rst

- Purpose: Documents BR/EDR bearer management submenu in `bluetoothctl`.
- Important symbols/config: `list`, `show`, `connect`, `disconnect` for classic bearer link control.
- Dependencies: Uses `org.bluez.Device(5)` properties/methods and relies on profile auto-connect behavior.
- Integration role: Provides explicit classic transport control separate from LE workflows.
- Risks: `connect`/`disconnect` semantics include profile-level side effects (all auto-connectable profiles by default), which may surprise users expecting link-only changes.
- Study notes: Useful companion to global `connect/disconnect` commands when bearer-specific behavior needs debugging.
