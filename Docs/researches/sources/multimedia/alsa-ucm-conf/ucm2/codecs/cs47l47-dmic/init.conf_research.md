# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs47l47-dmic/init.conf

Source group: `group-023073-01fff9260411`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs47l47-dmic/init.conf`

### Purpose
UCM2 initialization fragment for the `cs47l47-dmic` codec profile. It remaps generic capture controls to codec-specific ALSA mixer controls, sets a safe boot-time default, and links mic LED behavior to capture switch state.

### Important symbols / configuration
- `LibraryConfig.remap.Config`:
  - Remaps user-facing controls on `ctl.default.map`:
    - `cs47l47 Microphone Capture Switch` → `cs47l47 FU 113 Channel Switch` (stereo via `vindex.0/1`)
    - `cs47l47 Microphone Capture Volume` → `cs47l47 FU 113 Channel Volume` (stereo via `vindex.0/1`)
- `BootSequence`:
  - `cset "name='cs47l47 FU 113 Channel Switch' 0"` initializes capture switch to off (mute) at boot/profile init.
- `Macro`:
  - `SetLED` with `LED="mic"` and `Action="attach"` binds mic LED indicator to `cs47l47 FU 113 Channel Switch`.

### Dependencies
- ALSA UCM2 parser semantics (`LibraryConfig`, `BootSequence`, `Macro`, `SetLED`).
- Existence of ALSA mixer controls with exact names:
  - `cs47l47 FU 113 Channel Switch`
  - `cs47l47 FU 113 Channel Volume`
- LED integration support in the UCM environment for `SetLED`.

### Integration role
Acts as codec-specific bootstrap config consumed by higher-level UCM verb/device definitions. It normalizes control naming for clients, ensures deterministic startup state, and provides hardware UI feedback (mic LED) tied to capture state.

### Risks
- Exact-string control name coupling: driver/control renames will break remap/boot/LED linkage silently.
- Boot default mutes capture; if upstream flow expects hot mic on init, behavior mismatch can appear.
- Stereo `vindex` assumptions require two valid channels; mono/alt topology may behave unexpectedly.

### Study notes
- `FU 113` likely references a USB/UAC feature unit ID; mapping exposes cleaner control names for policy/UI layers.
- Good check points during debugging:
  - `amixer controls` for control presence and indices.
  - Verify LED toggles when capture switch changes.
  - Confirm remapped names appear through UCM-facing control paths.

