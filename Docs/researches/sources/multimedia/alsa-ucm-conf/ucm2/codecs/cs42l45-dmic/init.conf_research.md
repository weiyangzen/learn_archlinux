# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs42l45-dmic/init.conf

Source group: `group-023071-f8f9e786449b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs42l45-dmic/init.conf`

### Purpose
Codec-specific UCM init for `cs42l45-dmic`, mainly to:
- remap user-facing mic controls to underlying codec FU controls,
- set an initial capture switch state at boot,
- attach mic LED behavior to the mic switch control.

### Important symbols / configuration
- `LibraryConfig.remap.Config` + `ctl.default.map`
  - Maps `"cs42l45 Microphone Capture Switch"` to `"cs42l45 FU 113 Channel Switch"` with `.vindex.0` and `.vindex.1` (two channels).
  - Maps `"cs42l45 Microphone Capture Volume"` to `"cs42l45 FU 113 Channel Volume"` with `.vindex.0` and `.vindex.1`.
- `BootSequence`
  - `cset "name='cs42l45 FU 113 Channel Switch' 0"` sets initial switch value to `0` (disabled/off) at init time.
- `Macro`
  - `SetLED` attaches LED `"mic"` to control id `"cs42l45 FU 113 Channel Switch"` (`Action="attach"`).

### Dependencies
- ALSA UCM2 parser/features (`LibraryConfig`, `BootSequence`, `Macro`, `SetLED`).
- Mixer controls must exist with exact names:
  - `cs42l45 FU 113 Channel Switch`
  - `cs42l45 FU 113 Channel Volume`
- LED integration depends on platform/UCM LED handling for `LED="mic"`.

### Integration role
Acts as a codec-local initialization layer used by higher-level UCM profiles, normalizing control names (`Microphone Capture *`) and binding hardware control to LED policy.

### Risks
- Hardcoded control names and FU index (`113`) are brittle across driver/control-name changes.
- Assumes two-channel indexing (`vindex.0/.1`); mismatch if topology differs.
- Boot default switch `0` may cause “mic muted on startup” behavior if higher-level sequences do not re-enable it.
- LED attach silently ineffective if LED backend or control id mapping is unavailable.

### Study notes
- Confirm where this `init.conf` is included in the codec/machine UCM flow.
- Verify runtime controls with `amixer`/`alsaucm` to ensure remapped names resolve correctly.
- Check whether subsequent verb/device sequences intentionally override the boot mute state.

