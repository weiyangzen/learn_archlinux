# Research: sources/base-system/bluez/doc/qualification/a2dp-pics.rst

## Purpose
This file is the A2DP Profile ICS/PICS declaration used for Bluetooth qualification. It states exactly which Source/Sink roles, versions, codecs, transport features, and signaling behaviors are claimed by the BlueZ test target.

## Important symbols/config
- Core symbol namespace: `TSPC_A2DP_*` (table-indexed capability flags).
- Roles: both `Source` and `Sink` are selected.
- Versioning:
- Source major version selects withdrawn `A2DP 1.3`; Source patch version selects `1.3.2`.
- Sink major version selects withdrawn `A2DP 1.3`; Sink patch version selects `1.3.2`.
- Source feature highlights:
- Mandatory stream setup/start/release paths selected.
- SBC encoder selected; 44.1 kHz selected, 48 kHz not selected.
- Delay reporting not selected for source side.
- Sink feature highlights:
- Acceptor-heavy behavior selected; initiator paths mostly not selected.
- SBC decoder selected; both 44.1 kHz and 48 kHz selected.
- Delay reporting selected for sink side.
- AVDTP interface alignment:
- SetConfiguration selected (initiator+acceptor contexts where required).
- Reconfigure not selected.
- Optional codecs (MPEG/ATRAC/AAC/USAC) are broadly unselected.

## Dependencies
- Depends on AVDTP/GAVDP semantics and role terms.
- Used alongside qualification test matrices (`a2dp-pts.rst`) to keep claimed capabilities aligned with executed tests.
- Conditional tags (`C.x`) encode inter-parameter constraints and version gating.

## Integration role
- Acts as the qualification claim contract for A2DP behavior in this tree.
- Upstream PTS campaign selection and expected testcase scope derive from these selected flags.
- Influences cross-profile behavior with AVDTP (e.g., delay reporting, set/reconfigure command coverage).

## Risks
- Version declaration risk: selecting withdrawn 1.3/1.3.2 may require strict legacy qualification rationale and can drift from modern profile baselines.
- Capability mismatch risk: unselected source delay reporting vs selected sink delay reporting can cause asymmetric expectations in interop scripts.
- Test coverage risk: many optional codec branches are excluded, so regressions may hide if downstream users enable them later.

## Study notes
- Read this as a machine-checkable capability matrix, not prose guidance.
- Track all `C.x` conditions: most semantics are in constraints rather than in raw `x` markers.
- For any changed media feature, update both source and sink sections plus related PTS evidence.
