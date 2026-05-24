# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98357a/avs_max98357a-HiFi.conf

Source group: `group-022935-58c062d01f63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98357a/avs_max98357a-HiFi.conf`

### Purpose
Defines the **HiFi device-level behavior** for this AVS + MAX98357A setup, specifically a `Speaker` output path.

### Important symbols / configuration
- `SectionDevice."Speaker"`: names the output device exposed to UCM.
- `Value.PlaybackPCM "hw:${CardId},1"`: routes playback to PCM device `1` on the active ALSA card.
- `EnableSequence` / `DisableSequence`:
  - `cset "name='Spk Switch' on"`
  - `cset "name='Spk Switch' off"`
  These toggle a mixer control when the device is activated/deactivated.

### Dependencies
- ALSA UCM2 parser support for this section format.
- Runtime substitution for `${CardId}`.
- ALSA control named exactly `Spk Switch` must exist on the target card.
- PCM node `hw:<card>,1` must exist and be valid for speaker playback.

### Integration role
This file is the **device implementation** referenced by the parent use-case file. It provides the concrete PCM endpoint and power/control sequencing for speaker playback.

### Risks
- Hardcoded PCM index (`1`) may break if topology/device numbering differs across firmware/boards.
- Exact control-name match (`Spk Switch`) is brittle; naming changes in driver/topology will fail activation.
- No fallback or conditional logic if control/PCM is missing.

### Study notes
- Verify with `amixer -c <card> controls` that `Spk Switch` exists.
- Validate path activation using `alsaucm` (`set _verb HiFi`, enable `Speaker`) and confirm mixer toggling + audio output.
- Check whether board variants reuse this file or need per-board overrides.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98357a/avs_max98357a.conf`

### Purpose
Top-level UCM verb definition for this card profile; declares the `HiFi` use case and points to its implementation file.

### Important symbols / configuration
- `Syntax 6`: UCM syntax version requirement.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/avs/avs_max98357a/avs_max98357a-HiFi.conf"`
  - `Comment "Play HiFi quality Music"`

### Dependencies
- UCM parser compatibility with syntax version `6`.
- Referenced file must exist at the specified UCM path.
- Correct card-to-profile selection by ALSA/UCM discovery logic.

### Integration role
Acts as the **entry manifest** for this profile: it exposes the `HiFi` verb and delegates actual device routing/control logic to `avs_max98357a-HiFi.conf`.

### Risks
- Only one verb (`HiFi`) is defined; no alternate modes (e.g., low-power/voice) in this profile.
- Absolute-style UCM file path must remain consistent with repository/install layout.

### Study notes
- Confirm installed path resolution under `/usr/share/alsa/ucm2/...`.
- Use `alsaucm listcards` / `alsaucm -c <card> list _verbs` to ensure `HiFi` appears and loads this file successfully.

