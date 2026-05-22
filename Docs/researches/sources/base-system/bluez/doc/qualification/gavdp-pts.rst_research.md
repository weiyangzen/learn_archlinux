# Research: sources/base-system/bluez/doc/qualification/gavdp-pts.rst

## Purpose
This file records PTS test outcomes for GAVDP, mapping test IDs to PASS status, minimum kernel/BlueZ baselines, and operator hints.

## Important symbols/config
- Document metadata: `:PTS version: 8.5.2 Build 5`.
- Setup: remove PTS device from local Bluetooth device list.
- Test rows (4 total), all `PASS`:
  - `GAVDP/ACP/APP/CON/BV-01-C`
  - `GAVDP/ACP/APP/TRC/BV-02-C`
  - `GAVDP/INT/APP/CON/BV-01-C`
  - `GAVDP/INT/APP/TRC/BV-02-C`
- Baseline versions: kernel `6.1`, BlueZ `5.69`.
- Notes include pairing-from-IUT requirements and wait points (disconnect/suspend prompts).

## Dependencies
- PTS harness and remote test peer.
- BlueZ A/V stack behavior for initiator/acceptor app procedures.

## Integration role
- Minimal but explicit compliance evidence for claimed GAVDP profile capabilities.
- Companion evidence to `gavdp-pics.rst` declaration.

## Risks
- Small test count may not cover all optional/edge feature combinations.
- Manual timing steps (“wait for disconnect”, “wait on suspend”) can cause flaky reruns.

## Study notes
- Compact qualification snapshot, focused on app connection and transfer-control behavior.
- Useful for quick sanity checks after GAVDP-related changes in BlueZ.
