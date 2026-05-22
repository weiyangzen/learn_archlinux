# Research: sources/base-system/bluez/doc/qualification/avdtp-pts.rst

## Purpose
This file captures AVDTP PTS test results and execution recipes (PTS 8.5.2 Build 5), spanning SNK/SRC roles and ACP/INT signaling and transport suites.

## Important symbols/config
- Test naming pattern: `AVDTP/<ROLE>/<ACP|INT>/<SIG|TRA>/...` plus interop case.
- Baseline versions for PASS rows: Kernel `6.1`, BlueZ `5.69`.
- Tooling/setup requirements:
- Request `avdtptest` from `bluez/android`.
- Frequent preconditions: remove PTS device, remove BlueZ cache entries, stop/restart `wireplumber`.
- Command-driven scenarios use variants like:
- `sudo avdtptest -d SINK -l`
- `sudo avdtptest -d SRC -l -p`
- `sudo avdtptest -d SRC -l -p -v 0x0100`
- `sudo avdtptest -d SRC -l -s getconf`
- Some cases rely on manual media actions in Lollypop and audible output checks.

## Dependencies
- Strongly coupled to AVDTP PICS selections in `avdtp-pics.rst`.
- Operational dependency on media/session services (WirePlumber), BlueZ cache state, and local media player behavior.

## Integration role
- Primary evidence artifact that AVDTP signaling/transport matrix is not only declared but verified.
- Supplies reproducible command recipes for CI-like manual reruns and debugging.

## Risks
- Manual and environment-sensitive checks (hear sound, play/pause on request) reduce automation reliability.
- Cache cleanup requirements indicate stateful coupling that can cause false failures if skipped.
- Typo-level note present (`Loolypop`) suggests human-authored procedural drift risk.

## Study notes
- For debugging, separate failures into signaling-path versus media-path groups using the suite segments (`SIG` vs `TRA`).
- Keep “stop wireplumber / run helper / restart wireplumber” as a strict bracket around injected test scenarios.
