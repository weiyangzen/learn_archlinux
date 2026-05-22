# Research: sources/base-system/bluez/doc/qualification/hid-pts.rst

## Purpose
This file captures HID PTS execution outcomes for BlueZ, emphasizing Host-side HID profile behavior and operator preconditions.

## Important symbols/config
- Metadata: `:PTS version: 8.5.2 Build 5`.
- Setup: remove PTS device from Bluetooth devices.
- Test rows: 10 total, all `PASS`, including:
  - Connection/discovery/data (`HID/HOS/CON`, `HID/HOS/DAT`).
  - Connection establishment/reconnect/terminate paths (`HCE`, `HCR`, `HDT`).
  - Interop test case `IOPT/CL/HID-HOS/SFC/BV-15-I`.
- Operational commands referenced:
  - `btmgmt find` and `btmgmt find -L` for discovery triggers.
- Baseline versions: kernel `6.1`, BlueZ `5.69`.

## Dependencies
- BlueZ mgmt interface tooling (`btmgmt`).
- PTS environment; some cases require RF-shielded box precondition.

## Integration role
- Verification artifact for HID Host profile support selected in `hid-pics.rst`.
- Provides concrete test operator guidance for repeatability.

## Risks
- RF shielding dependency can block reproducibility in normal labs.
- Mostly PASS ledger; limited failure diagnostics or timing tolerance notes.

## Study notes
- File is concise and easy to re-run manually.
- Worth linking to CI/lab metadata if these tests are semi-automated elsewhere.
