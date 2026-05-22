# Research: sources/base-system/bluez/tools/gap-tester.c

## Purpose
Minimal BlueZ GAP test harness that verifies adapter discovery against an emulated controller using D-Bus and `hciemu`.

## Important Symbols / Config
- Global test state: `dbus_conn`, `dbus_client`, `adapter_proxy`, `hciemu_stack`.
- `connect_handler()`: creates `HCIEMU_TYPE_BREDRLE` stack on daemon connect.
- `proxy_added()`: watches `org.bluez.Adapter1` and matches `Address` to emulator address.
- `test_setup()` configures private system-bus connection and proxy handlers.
- Single test case: `tester_add("Adapter setup", ...)`.

## Dependencies
- BlueZ testing framework (`src/shared/tester.h`), emulator (`emulator/hciemu.h`), and gdbus wrappers.

## Integration Role
- CI/unit-style validation that adapter objects appear correctly on D-Bus.

## Risks
- Assumes access to system bus and running BlueZ daemon.
- Very narrow assertion scope; does not verify broader GAP procedures.

## Study Notes
- Good small reference for BlueZ tester lifecycle (`setup/run/teardown`).
