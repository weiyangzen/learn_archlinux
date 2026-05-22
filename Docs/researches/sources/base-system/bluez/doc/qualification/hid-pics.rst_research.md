# Research: sources/base-system/bluez/doc/qualification/hid-pics.rst

## Purpose
This file is the HID Profile ICS/PICS declaration (TCRL 2023-1, `HID.ICS.p9`) specifying which HID classic profile requirements are claimed.

## Important symbols/config
- Version/role stance:
  - `TSPC_HID_0_1` (HID v1.0) selected.
  - Host Report Protocol role selected (`TSPC_HID_1_1`).
  - Device and Host Boot roles not selected (`TSPC_HID_1_2`, `TSPC_HID_1_3`).
- Host capability highlights:
  - Connection management and reconnection features selected.
  - Host-to-device data transfer selected (`TSPC_HID_4_3`).
  - LMP role switch/sniff support selected (`TSPC_HID_6_8`, `6_9`, `6_12`).
- Device-role and many optional/conditional paths are intentionally unselected, but preserved in table form with `C.x` semantics.

## Dependencies
- HID profile conditional logic (`M/O/C.x`) from SIG docs.
- BR/EDR HID transport assumptions and related LMP/SDP behavior.

## Integration role
- Authoritative declaration of supported HID profile subset for qualification.
- Directly informs which PTS cases should be run/expected.

## Risks
- Dense conditional constraints (`C.1`..`C.5`) can be misread during maintenance.
- Not selecting device/boot roles narrows interoperability scope; changes later require broad ICS/test updates.

## Study notes
- Data-heavy, no runtime logic.
- Good candidate for automated consistency checks against PTS case manifests.
- Quick metrics: 77 `TSPC_` rows, 15 selected.
