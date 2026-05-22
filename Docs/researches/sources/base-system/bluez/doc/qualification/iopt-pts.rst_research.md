# Research: `sources/base-system/bluez/doc/qualification/iopt-pts.rst`

## Purpose
Documents executed IOPT PTS test outcomes and required setup for profile-level interoperability checks.

## Important symbols/config
- `:PTS version:` `8.5.3 Build 4`.
- Baseline pass floor: kernel `6.1`, BlueZ `5.69`.
- ICS prerequisites explicitly enabled:
  - `TSPC_support_AdvancedAudioDistributionProfile_Sink`
  - `TSPC_support_AdvancedAudioDistributionProfile_Source`
  - `TSPC_support_AVRemoteControlProfile_CT`
  - `TSPC_support_AVRemoteControlProfile_TG`
  - `TSPC_support_HeadsetProfile_AG`
  - `TSPC_support_SerialPortProfile_Service`
- PASS cases include `IOPT/SR/COD/BV-01-I`, `IOPT/SR/SDSS/BV-02-I`, `IOPT/SR/SDAS/BV-03-I`, `IOPT/CL/SDR/BV-04-I`.
- Operational commands: `bluetoothctl discoverable on`, and `python ./test-profile -u spp -s -C 10`.

## Dependencies
- BlueZ profile exposure (A2DP/AVRCP/HSP/SPP), `bluetoothctl`, and helper script `test-profile`.

## Integration role
Bridges capability declarations with concrete interoperability execution evidence across BR/EDR and LE transports.

## Risks
- Relies on external helper tooling and consistent device pairing state.
- UUID validation step is manual and error-prone.

## Study notes
- Includes explicit UUID checklist (A2DP/AVRCP/HID/HFP/HSP/OPP/SAP/SPP), useful as a quick service-advertisement audit.
