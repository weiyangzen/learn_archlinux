# Research: `sources/base-system/bluez/doc/qualification/rfcomm-pts.rst`

## Purpose
Provides RFCOMM PTS execution results with runbook-like command prompts.

## Important symbols/config
- `:PTS version:` `8.5.2 Build 5`.
- Setup:
  - remove PTS pairing
  - set IXIT `TSPX_server_channel_iut = 10`
- Baseline pass floor: kernel `6.1`, BlueZ `5.69`.
- All listed RFCOMM DEVA/DEVB/DEVA-DEVB tests are PASS.
- Manual tool invocations center on `rctest` modes (`-n`, `-r`, `-w`) with `-U spp` and `-P 16`; includes explicit kill timing for some cases.

## Dependencies
- `rctest` availability and correct SPP channel mapping.
- PTS orchestration and device address targeting.

## Integration role
Execution proof for RFCOMM PICS claims; validates channel establishment, flow behavior, and command handling in practical runs.

## Risks
- Manual start/stop of helper process can skew results if timing deviates.
- IXIT channel mismatch is an easy failure cause.

## Study notes
- Compact but actionable: command snippets map directly to test reproductions.
