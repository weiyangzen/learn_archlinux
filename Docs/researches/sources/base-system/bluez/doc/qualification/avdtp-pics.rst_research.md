# Research: sources/base-system/bluez/doc/qualification/avdtp-pics.rst

## Purpose
This file is the AVDTP ICS/PICS capability declaration. It defines Source/Sink and Initiator/Acceptor behaviors, supported signaling commands/responses, version coverage, and protocol-level error-handling preferences.

## Important symbols/config
- Core symbol namespace: `TSPC_AVDTP_*`.
- Roles selected: Source + Sink + Initiator + Acceptor (all four).
- Version selection:
- Source and Sink both claim `AVDTP 1.3`.
- Withdrawn 1.0 and 1.2 options are unselected.
- Capability profile:
- Basic transport selected.
- Reporting/recovery/multiplexing/robust-header-compression unselected.
- Delay reporting unselected (despite 1.3 eligibility).
- Signaling support:
- Discovery/get-capabilities/set-config/get-all-capabilities mostly selected.
- Reconfigure and content-security signaling not selected.
- Message fragmentation selected across roles.
- Error handling:
- Reporting capability error selected.
- General reject includes signal ID selected.
- Reject corrupted messages unselected.
- L2CAP preferences and upper tester interface are unselected.

## Dependencies
- Central dependency for A2DP signaling semantics (set/open/start/suspend/abort flows).
- Shares constraint coupling with profile versions and with PTS coverage in `avdtp-pts.rst`.

## Integration role
- Acts as the transport and control substrate declaration for media streaming profiles in this repository.
- Defines what command/response pairs should be testable in both source and sink operational modes.

## Risks
- Full role enablement with selective feature disablement can create complex conditional behavior paths.
- Unselected delay reporting and security signaling may conflict with peer expectations in broader ecosystems.
- Reconfigure disabled: any runtime reconfiguration feature added later must also update qualification claims/tests.

## Study notes
- The most important review axis is command/response symmetry between initiator and acceptor tables.
- Keep 1.3-specific conditional clauses (`C.1/C.2/C.3`) synchronized with version declarations to avoid invalid PICS states.
