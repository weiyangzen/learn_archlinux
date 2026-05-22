# File Research: sources/base-system/bluez/doc/pics-opp.txt

## Purpose
Contains OPP PICS (Protocol Implementation Conformance Statement) selections for Bluetooth PTS 6.2.0.

## Important Symbols / Config
- Role selections enable both OPP client and server roles.
- Profile version selected: OPP 1.2 on both client/server (`*_1b_2`, `*_2b_2`).
- GOEP v2 and OBEX-over-L2CAP selected; SRM/SRMP and reliable session mostly disabled.
- Many optional content-format and multi-object behaviors are explicitly declared.

## Dependencies
- Interpreted by PTS test configurations along with PIXIT and test-result artifacts.

## Integration Role
Defines declared implementation capabilities that gate which conformance tests are enabled or N/A.

## Risks
- Mismatch between declared PICS and actual implementation yields misleading PASS/N/A outcomes.
- Historic configuration (2015-era adjacent artifacts) may not match current code.

## Study Notes
- Useful baseline for understanding why many SRM/SRMP cases are disabled in `pts-opp.txt`.
