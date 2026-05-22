# Research: sources/base-system/bluez/doc/qualification/spp-pics.rst

## Purpose
This file is a Bluetooth SIG qualification checklist mapping for the Serial Port Profile (SPP), aligned to TCRL 2023-1 and ICS set `SPP.ICS.p9`. It records which SPP capability flags are declared as supported for BlueZ qualification evidence.

## Important Symbols / Config
- Declared profile version: `TSPC_SPP_0_2 = x` (SPP v1.2 mandatory).
- Transport scope: `TSPC_SPP_0a_1 = x` (BR/EDR supported), `TSPC_SPP_0a_2` unset (LE excluded).
- Roles: both `TSPC_SPP_1_1` (Device A) and `TSPC_SPP_1_2` (Device B) selected.
- Service support:
  - `TSPC_SPP_2_1` selected (standalone SPP profile supported).
  - `TSPC_SPP_2_1a` and `TSPC_SPP_2_1b` selected for Device A/B.
- Application procedures selected: `TSPC_SPP_3_1`, `TSPC_SPP_3_2`, `TSPC_SPP_3_3`.
- Optional link-mode continuity cases not selected: `TSPC_SPP_3_4` (Sniff), `3_5` (Hold), `3_7` (Master/Slave switch).
- SDP dependency attributes selected: `TSPC_SPP_4_1`, `4_2`, `4_5`, `4_6`.

## Dependencies
- Depends on Bluetooth Core/Profile condition markers in notes (`C.1`, `C.2`, `C.3`, `C.4`) to determine whether each item is mandatory/optional/excluded.
- Implicitly depends on SDP record registration behavior and RFCOMM/SPP stack behavior in BlueZ userland and kernel BR/EDR support.
- Used alongside qualification execution artifacts (for example PTS result documents like `spp-pts.rst`).

## Integration Role
- Serves as qualification declaration input: it states intended supported SPP feature matrix before/alongside test execution.
- Bridges implementation capabilities to SIG conformance artifacts by tying concrete TSPC identifiers to selected support.
- Helps constrain what PTS test cases are expected to pass and what scenarios are explicitly out of scope.

## Risks / Gaps
- Document title typo (`Serial Port Pofile`) may be harmless but reduces artifact polish for audit reviews.
- Some table rows begin with `+ Parameter Name` instead of `| Parameter Name`, which may render inconsistently in strict reStructuredText processors.
- Not selecting optional link policy continuity tests (`Sniff/Hold/Master-Slave switch`) could leave behavior unvalidated in power-management/topology edge cases.
- LE is excluded for this profile declaration, so any downstream assumption of LE-SPP-like behavior would be unsupported by this qualification matrix.

## Study Notes
- Treat this file as the normative “declared capability” sheet for SPP qualification, not as runtime code documentation.
- Cross-check each selected `TSPC_*` item with exact PTS cases and logs to ensure evidence coverage is complete.
- The final note allows multiple SerialPort SDP records; this matters for multi-service deployments and should be considered in interoperability testing.
