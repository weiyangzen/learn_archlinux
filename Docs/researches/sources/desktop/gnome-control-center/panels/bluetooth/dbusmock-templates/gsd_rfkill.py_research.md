# Research: sources/desktop/gnome-control-center/panels/bluetooth/dbusmock-templates/gsd_rfkill.py

Source group: `group-010026-c40ba61753d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/bluetooth/dbusmock-templates/gsd_rfkill.py`

### Purpose
DBus mock template for `org.gnome.SettingsDaemon.Rfkill`, used in tests to emulate GNOME Settings Daemon rfkill behavior and its interaction with a BlueZ adapter (`/org/bluez/hci0`).

### Important symbols / configuration
- `BUS_NAME`, `MAIN_OBJ`, `MAIN_IFACE`: define mocked rfkill service identity.
- `SYSTEM_BUS = False`: template itself is exported on session bus side, but it still reaches into system bus for BlueZ object lookup.
- `ADAPTER_IFACE = 'org.bluez.Adapter1'`.
- `load(mock, parameters)`:
  - marks `mock.loaded = True`.
  - builds rfkill properties with defaults (`AirplaneMode`, `BluetoothAirplaneMode`, WWAN flags, etc.).
  - registers `rfkill_changed` as receiver for `org.freedesktop.DBus.Properties.PropertiesChanged` on `MAIN_OBJ`.
- `rfkill_changed(*args, **kwargs)`:
  - reads changed property map.
  - connects to system bus via `DBUS_SYSTEM_BUS_ADDRESS`, resolves `org.bluez /org/bluez/hci0`.
  - if `BluetoothAirplaneMode` changed:
    - when enabled: sets adapter `Powered=False`, `Blocked=True`.
    - when disabled: sets `Blocked=False`.
  - if `BluetoothHardwareAirplaneMode` changed and software mode is off, re-sets `BluetoothAirplaneMode` to `False`.

### Dependencies
- Python `dbus` module.
- `dbusmock.mockobject` global object registry.
- External mocked/real BlueZ object providing `Get` and `UpdateProperties`.
- Environment variable `DBUS_SYSTEM_BUS_ADDRESS`.

### Integration role
Acts as a test-side behavioral bridge: rfkill property changes propagate into BlueZ adapter state, allowing gnome-control-center Bluetooth panel tests to verify airplane/rfkill UX logic without full daemon stack.

### Risks / edge cases
- Broad `except:` when probing adapter hides real DBus errors and can mask test misconfiguration.
- Direct `os.environ['DBUS_SYSTEM_BUS_ADDRESS']` lookup can raise `KeyError` if unset.
- Property default likely typo:
  - `'BluetoothHardwareAirplaneMode': parameters.get('BluetoothAirplaneMode', ...)`
  - probably intended key: `'BluetoothHardwareAirplaneMode'`.
- `rfkill.hci0_power` is set but not used in this file (possible leftover/test hook).

### Study notes
- Compare this template against other rfkill/BlueZ mocks to confirm intended `Blocked`/`Powered` transition semantics.
- Verify whether not restoring `Powered=True` when unblocking is intentional for target tests.
- Check callers for reliance on the likely typoed parameter key before changing behavior.

