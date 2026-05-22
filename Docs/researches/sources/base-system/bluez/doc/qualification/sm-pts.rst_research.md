# Research: `sources/base-system/bluez/doc/qualification/sm-pts.rst`

## Purpose
Contains the largest qualification runbook/results set in this manifest: LE Security Manager PTS outcomes for both central and peripheral roles.

## Important symbols/config
- `:PTS version:` `8.5.4`.
- Setup includes IXIT customization: `TSPX_iut_device_name_in_adv_packet_for_random_address` set to the IUT name.
- Baseline pass floor mostly kernel `6.1`, BlueZ `5.69`; some cases require `6.9`.
- Broad PASS coverage across central and peripheral suites:
  - protocol and pairing variants (`JW`, `PKE`, `OOB`, `EKS`, `KDU`, `SIP`, `SIE`)
  - secure-connections variants (`SCJW`, `SCPK`)
  - initiator/responder behavior (`CEN/*`, `PER/*`)
- Recurring operational commands:
  - advertising lifecycle via `bluetoothctl advertise*`
  - privacy toggles via `btmgmt`/`bluetoothctl mgmt.privacy`
  - IO capability switches (`agent DisplayOnly`, `NoInputNoOutput`, `btmgmt io-cap`)
  - targeted pair operations (`btmgmt pair ...`).

## Dependencies
- BlueZ agent model and mgmt interface behavior.
- LE advertising, privacy, and pairing flows across kernel + controller stack.
- PTS dialog handling and repeated manual re-pair cycles.

## Integration role
Authoritative execution evidence for SM feature claims in `sm-pics.rst`; also functions as a practical operator playbook for reproducing failures.

## Risks
- Very high manual orchestration load (advertise state, privacy state, agent mode) creates reproducibility risk.
- Environmental state leakage between tests is likely if post-conditions are skipped.
- Minor command-text inconsistencies/typos (stray quotes) can confuse automation attempts.

## Study notes
- This file is critical for security-regression triage because it documents exact state transitions expected by PTS.
- Central and peripheral test blocks should be treated separately when debugging to isolate role-specific behavior.
