# Research: `sources/base-system/bluez/doc/qualification/hsp-pts.rst`

## Purpose
Records BlueZ Headset Profile (HSP, Audio Gateway role) PTS qualification outcomes and exact operator steps needed to reproduce passing runs.

## Important symbols/config
- `:PTS version:` `8.5.3 Build 4`.
- Baseline pass floor: kernel `6.1`, BlueZ `5.69`.
- Setup requirements: remove paired PTS device; `PipeWire >= 1.1.81`.
- Frequent manual preconditions: use PulseAudio Volume Control (`pavucontrol`), set `PTS-HFP` profile to Headset Head Unit, play media via Lollypop.
- Covered tests: `HSP/AG/IAC/BV-01-I`, `HSP/AG/ACR/BV-01-I`, `HSP/AG/ACT/BV-01-I`, `HSP/AG/ACT/BV-02-I`, and `IOPT/CL/HSP-AG/SFC/BV-16-I` (all PASS).

## Dependencies
- BlueZ + Linux kernel behavior.
- PipeWire/PulseAudio control path and desktop media playback.
- PTS harness and manual interaction timing.

## Integration role
Acts as qualification evidence for HSP AG behavior in this BlueZ tree; complements ICS/PICS docs by proving executable test completion and documenting the real-world desktop stack used.

## Risks
- Heavy manual UI flow can introduce operator variance.
- Audio routing assumptions (`PTS-HFP` selected, playback active) are easy to miss and can create false failures.

## Study notes
- This file is test-results oriented (not capability declaration).
- It implicitly validates integration across BlueZ, PipeWire policy, and user-space profile switching.
