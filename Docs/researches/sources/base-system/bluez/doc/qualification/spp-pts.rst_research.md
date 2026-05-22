# Research: sources/base-system/bluez/doc/qualification/spp-pts.rst

## Purpose
This file records SPP qualification test outcomes run with Bluetooth PTS, including setup prerequisites, pass status, and minimal known-good kernel/BlueZ versions without backports.

## Important Symbols / Config
- PTS tool version: `8.5.2 Build 5`.
- Setup prerequisite: remove paired PTS device from Bluetooth devices before testing.
- Result table columns: test name, result, kernel baseline, BlueZ baseline, execution notes.
- All listed tests are `PASS` with baseline `Kernel 6.1` and `BlueZ 5.69`:
  - `SPP/DEVA/APP/BV-01-C`
  - `SPP/DEVB/APP/BV-02-C`
  - `IOPT/CL/SPP-DEVA/SFC/BV-24-I`
- Command-level procedural dependencies called out in notes:
  - `rctest -n -U spp <BD_ADDR>` for DEVA flows.
  - `python ./test-profile -u spp -s -C 10` for DEVB flow.
  - Explicit instruction to kill `rctest` when requested by PTS.

## Dependencies
- Depends on BlueZ test tooling (`rctest`, `test-profile`) and a controllable Bluetooth pairing state.
- Depends on BR/EDR SPP functionality in both kernel and BlueZ userland.
- Consumes/validates declarations from the ICS/PICS file (`spp-pics.rst`) by providing execution evidence.

## Integration Role
- Acts as traceable test evidence in qualification documentation.
- Connects declared support (PICS) to observed pass results under specific software baselines.
- Provides operational runbook hints for reproducing PTS passes in CI/lab settings.

## Risks / Gaps
- Coverage is narrow (3 listed cases); this may not represent full optional/edge-case SPP behavior.
- Baseline statement (“oldest version without backport known to pass”) can age quickly and be misread as complete compatibility guarantee.
- Manual steps (`remove device`, `kill rctest upon request`) introduce reproducibility risk if not automated.
- No explicit failure logs, timing constraints, controller model, or radio environment details are captured.

## Study Notes
- Use this file as a reproducibility and provenance artifact, not as a comprehensive conformance report.
- For future maintenance, pair each test row with archived PTS logs and exact DUT configuration metadata.
- When upgrading kernel/BlueZ, re-run these exact procedures first to protect historical qualification continuity.
