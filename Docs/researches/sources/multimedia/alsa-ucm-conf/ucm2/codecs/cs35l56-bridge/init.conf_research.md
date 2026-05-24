# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs35l56-bridge/init.conf

Source group: `group-023065-7bab91f033cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs35l56-bridge/init.conf`

### Purpose
Defines CS35L56 bridge codec startup behavior for ALSA UCM2: force speaker outputs off at boot and bind those speaker controls to a speaker LED indicator.

### Important symbols / configuration
- `FixedBootSequence [...]`
  - Runs two mixer control writes:
  - `cset "name='AMPL Speaker Switch' 0"`
  - `cset "name='AMPR Speaker Switch' 0"`
  - Effect: both left/right speaker switches are explicitly disabled during fixed boot init.
- `Macro [...]`
  - Two `SetLED` actions:
  - `LED="speaker"`, `Action="attach"`, `CtlId="AMPL Speaker Switch"`
  - `LED="speaker"`, `Action="attach"`, `CtlId="AMPR Speaker Switch"`
  - Effect: speaker LED state is attached to these ALSA controls.

### Dependencies
- ALSA UCM2 parser/execution model (`FixedBootSequence`, `Macro`, `SetLED` primitives).
- Existence of mixer controls named exactly:
  - `AMPL Speaker Switch`
  - `AMPR Speaker Switch`
- LED integration support for `SetLED` in the UCM environment.

### Integration role
This is codec-specific initialization data under `ucm2/codecs/cs35l56-bridge`, likely included by higher-level card/profile configs. It provides safe default audio state plus UI/hardware indicator linkage.

### Risks
- Name mismatch in control IDs breaks `cset` and/or LED attachment.
- Forcing switches to `0` at boot may conflict with platforms expecting persistent speaker-on state.
- Dual attachment to one `speaker` LED may create ambiguous behavior depending on LED policy implementation.

### Study notes
- Verify where this file is included from card-level UCM profiles to confirm execution timing.
- Check UCM `SetLED` semantics: whether multiple `CtlId` attachments are OR/AND/last-wins.
- Confirm matching control names in runtime mixer (`amixer scontrols`) for target hardware.

