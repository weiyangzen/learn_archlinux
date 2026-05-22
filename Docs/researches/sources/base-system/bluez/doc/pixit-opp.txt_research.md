# File Research: sources/base-system/bluez/doc/pixit-opp.txt

## Purpose
Defines OPP PIXIT parameters for executing PTS 6.2.0 conformance tests.

## Important Symbols / Config
- Includes auth/password defaults, class-of-device, RFCOMM channel, L2CAP PSM.
- `TSPX_bd_addr_iut` placeholder indicates required substitution with IUT Bluetooth address.
- Timing/behavior flags such as `TSPX_time_guard`, `TSPX_use_implicit_send`.

## Dependencies
- Consumed directly by PTS harness; complements `pics-opp.txt` capability declarations.

## Integration Role
Provides environment-specific knobs needed to run reproducible OPP qualification test suites.

## Risks
- Hardcoded default credentials and addresses are unsafe outside lab use.
- Stale channel/PSM values can invalidate results if implementation changed.

## Study Notes
- Treat this as test-lab config artifact, not runtime BlueZ configuration.
