# Research: sources/base-system/bluez/test/test-mesh

## Purpose
Comprehensive interactive Bluetooth Mesh test console covering join/attach/remove, addressing/appkey setup, vendor messaging, and OnOff client/server model exercises.

## Important symbols/config
- Rich menu system (`MainMenu`, `ClientMenu`) with nonblocking stdin handling (`GLib.io_add_watch`).
- Node lifecycle state: `token`, `have_token`, `attached`, optional command-line token input.
- Core classes: `Application`, `Element`, base `Model`, `OnOffServer`, `OnOffClient`, `SampleVendor`.
- Implements duplicate transaction suppression using TID/source/destination tracking and timeout.
- Uses force-segmented send options: `{'ForceSegmented': True}`.

## Dependencies
- `dbus`, `dbus.service`, `DBusGMainLoop`, `GLib`, `numpy`, `uuid`, `termcolor` (optional), optional local `agent`.

## Integration role
Primary mesh regression and exploratory tool in this test suite.

## Risks
- Complex global mutable state with timers/async callbacks can produce subtle race conditions.
- Console parser accepts partial command matching; ambiguous input can confuse flow.
- Not hardened for malformed mesh payloads beyond basic length/opcode checks.

## Study notes
Most important mesh test artifact here; encapsulates provisioning plus runtime model interaction patterns used by BlueZ mesh daemon.
