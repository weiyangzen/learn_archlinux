# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sa8775p/lemans-evk/LEMANS-EVK.conf

Source group: `group-023001-20ca12e1fefb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sa8775p/lemans-evk/HiFi.conf`

### Purpose
Defines the `HiFi` UCM verb and two endpoint devices (`Speaker`, `Mic`) for the Qualcomm `sa8775p` Lemans EVK profile. It establishes basic playback/capture routing and mixer setup.

### Important symbols / configuration
- `SectionVerb`:
  - `TQ "HiFi"`: user-facing/use-case label.
  - `EnableSequence`:
    - `cset "name='PRIMARY_MI2S_RX Audio Mixer MultiMedia1' 1"`
    - `cset "name='MultiMedia2 Mixer TERTIARY_MI2S_TX' 1"`
  - These mixer writes enable RX/TX paths needed by this use case.
- `SectionDevice."Speaker"`:
  - `PlaybackPriority 100`
  - `PlaybackPCM "hw:${CardId},0"`
  - `PlaybackMixer "default:${CardId}"`
  - `PlaybackMixerElem "Speakers"`
- `SectionDevice."Mic"`:
  - `CapturePriority 100`
  - `CapturePCM "hw:${CardId},1"`

### Dependencies
- ALSA UCM2 parser semantics (config structure + `cset` command handling).
- Runtime presence of ALSA controls exactly matching quoted mixer control names.
- `${CardId}` substitution from ALSA card context.
- Hardware topology exposing PCM devices `0` (playback) and `1` (capture).

### Integration role
This is the operational use-case file referenced by board-level UCM entry config. When `HiFi` is activated, these controls and device mappings become active for user-space audio policy/tools.

### Risks
- Fragile control-name coupling: control renames in kernel/topology break `EnableSequence`.
- Hardcoded PCM indices may mismatch future topology revisions.
- No explicit disable/deinit sequence shown here; residual route state may persist depending on higher-level orchestration.
- Only one playback and one capture device path defined; limited routing flexibility.

### Study notes
- Verify control names with `amixer controls` on target image.
- Confirm PCM mapping with `aplay -l` / `arecord -l`.
- Check how this profile is composed with shared Qualcomm UCM fragments (if any) for power/clock management behavior not visible here.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sa8775p/lemans-evk/LEMANS-EVK.conf`

### Purpose
Top-level board UCM descriptor for Lemans EVK; declares available use case(s) and links them to implementation files.

### Important symbols / configuration
- `Syntax 4`: selects UCM syntax version 4.
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/sa8775p/lemans-evk/HiFi.conf"`
  - `Comment "HiFi quality Music"`

### Dependencies
- Correct file path resolution within UCM root.
- UCM engine supporting `Syntax 4`.
- Presence and validity of referenced `HiFi.conf`.

### Integration role
Acts as entrypoint profile for the sound card/board. Audio stack discovers this file, then loads `HiFi.conf` when the `HiFi` use case is selected.

### Risks
- If pathing/layout changes, use case load fails entirely.
- Minimal use-case set (only `HiFi`) may be insufficient for other board scenarios (voice, low-power, etc.).
- No fallback/default alternatives defined here.

### Study notes
- Validate install location matches declared absolute UCM path.
- Confirm card-to-profile binding in ALSA UCM lookup naming conventions for this platform.
- Compare with other Qualcomm board root configs to assess missing verbs/devices.

