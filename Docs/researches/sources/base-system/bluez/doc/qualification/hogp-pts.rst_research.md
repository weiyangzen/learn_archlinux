# Research: sources/base-system/bluez/doc/qualification/hogp-pts.rst

## Purpose
This file records HoGP (HID over GATT Profile) PTS test outcomes for the Report Host perspective.

## Important symbols/config
- Metadata: `:PTS version: 8.5.3 Build 4`.
- Setup: remove PTS device from Bluetooth devices.
- Test ledger:
  - 26 rows, all `PASS`.
  - Coverage includes HGDS/HGDR/HGDC/HGRF/HGCF/HGNF families.
- Baseline versions: kernel `6.1`, BlueZ `5.69`.
- Notable manual validation note:
  - Report Map Characteristic verification via
    `find /sys/class/misc/uhid/ -name report_descriptor -exec hexdump -C {} \;`.

## Dependencies
- LE HID host stack in BlueZ and UHID path exposure in Linux.
- PTS interaction for many preconditioned reconnect/discovery/control tests.

## Integration role
- Empirical confirmation for selected Report Host capabilities in `hogp-pics.rst`.
- Serves as regression baseline for HOGP-related kernel/BlueZ updates.

## Risks
- Many cases rely on repeated precondition resets (device removal), which can be skipped accidentally.
- PASS-only table lacks detail on timing margins and negative-case behavior.

## Study notes
- Strong overlap with GATT primitives; changes in generic GATT behavior can ripple here.
- UHID report descriptor check is a key forensic clue when report-map regressions appear.
