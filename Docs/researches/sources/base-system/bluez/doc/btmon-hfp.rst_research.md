# Research: sources/base-system/bluez/doc/btmon-hfp.rst

## Purpose
Documents Hands-Free Profile (HFP) traffic interpretation in btmon across SDP discovery, RFCOMM setup, AT command exchange, and SCO/eSCO audio establishment.

## Important symbols/config
- UUIDs and profile IDs: HF `0x111e`, AG `0x111f`.
- RFCOMM setup primitives: SABM/UA, PN negotiation, DLCI mapping, MCC Modem Status.
- HFP AT sequence: `AT+BRSF`, `AT+BAC`, `AT+CIND`, `AT+CMER`, `AT+CHLD`, `+BCS` codec selection.
- Codec mapping split:
  - HFP codec IDs: 1 CVSD, 2 mSBC, 3 LC3-SWB.
  - HCI codec IDs shown by btmon: `0x02` CVSD, `0x03` Transparent, `0x05` mSBC, `0x06` LC3.

## Dependencies
- L2CAP PSM 3 and RFCOMM framing.
- SDP correctness for channel discovery.
- HCI synchronous connection commands (`Setup Synchronous`, `Enhanced Setup Synchronous`).

## Integration role
Included by btmon classic-audio docs; acts as an end-to-end troubleshooting playbook for call setup/control/audio path validation.

## Risks
- btmon does not parse AT syntax deeply; AT analysis still needs hex/ASCII interpretation.
- Confusing HFP codec IDs with HCI codec IDs can produce wrong conclusions.
- Voice setting mismatch (`CVSD` vs `Transparent`) is a common silent failure source.

## Study notes
- High-value checks: `Synchronous Connection Complete` status, `Link type`, `Air mode`, packet length.
- Explicit grep-based workflows improve repeatable diagnosis in large logs.
