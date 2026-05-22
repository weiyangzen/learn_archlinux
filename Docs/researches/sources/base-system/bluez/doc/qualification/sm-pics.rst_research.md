# Research: `sources/base-system/bluez/doc/qualification/sm-pics.rst`

## Purpose
Defines Security Manager (LE SM) ICS capability declarations for roles, pairing, key distribution, and security features.

## Important symbols/config
- Roles selected: Central (`1_1`) and Peripheral (`1_2`).
- Security properties selected: MITM (`2_1`), unauthenticated (`2_2`), no-security requirement (`2_3`), LE Secure Connections (`2_5`); OOB (`2_4`) not selected.
- Pairing methods: Just Works (`4_1`) + Passkey (`4_2`) selected; OOB method not selected.
- Security initiation selected: STK (`5_1`), LTK (`5_2`), peripheral-initiated security and central response (`5_3`, `5_4`).
- Signing algorithm generation/resolution (`6_1`, `6_2`) not selected.
- Key distribution:
  - Central sends encryption + identity keys (`7a_1`, `7a_2`), not signing key.
  - Peripheral sends LTK/IRK/CRSK (`7b_1..7b_3`).
- Cross-transport key derivation (`8a_*`, `8b_*`) not selected.

## Dependencies
- LE pairing implementation across UI agent behavior, kernel mgmt, and BlueZ policy.
- Cross-conditions tied to SUM/SM version selections.

## Integration role
Primary SM capability contract controlling which SM PTS tests are mandatory and how expected security flows are interpreted.

## Risks
- Mixed support levels (both strong and weak pairing modes) can complicate security posture analysis.
- CTKD and signing omissions narrow interoperability/security feature coverage.

## Study notes
- Good snapshot of a pragmatic compatibility profile: broad classic SM flows, limited advanced cross-transport/signing options.
