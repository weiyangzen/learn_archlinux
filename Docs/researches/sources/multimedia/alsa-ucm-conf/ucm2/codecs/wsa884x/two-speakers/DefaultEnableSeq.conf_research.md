# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa884x/two-speakers/DefaultEnableSeq.conf

Source group: `group-023113-07be0b2ae5b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa884x/two-speakers/DefaultEnableSeq.conf`

**Purpose**
- Defines a baseline `EnableSequence` for WSA884x two-speaker path setup (left/right speaker chains).

**Important symbols / configuration**
- `EnableSequence [...]`: UCM verb/device sequence executed on enable.
- Per-channel controls set to `1`: `COMP`, `BOOST`, `DAC`.
- Per-channel controls forced to `0`: `VISENSE`, `WSA MODE`.

**Dependencies**
- ALSA UCM2 parser/executor and `cset` control-write mechanism.
- Kernel codec driver exposing exact mixer control names:
  - `SpkrLeft ...`, `SpkrRight ...` controls.

**Integration role**
- Acts as a reusable/default bring-up sequence for this codec profile.
- Likely paired with higher-level verb/device configs that include this file when enabling speaker playback.

**Risks**
- Hard-coded control names are brittle across driver/control-name variations.
- No matching `DisableSequence` here; safe teardown must be handled elsewhere.
- Forcing `VISENSE=0`/`WSA MODE=0` may be invalid for hardware variants requiring sensing or alternate mode.

**Study notes**
- Compare with `SpeakerSeq.conf`: same core path enable, but that file adds `PBR` and volume.
- Confirm what `WSA MODE=0` maps to in codec docs before changing defaults.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa884x/two-speakers/SpeakerSeq.conf`

**Purpose**
- Full speaker playback on/off sequence for two-speaker configuration.

**Important symbols / configuration**
- `EnableSequence`:
  - Enables `COMP`, `BOOST`, `DAC`, `PBR` for left/right.
  - Disables `VISENSE`; sets `WSA MODE=0`.
  - Sets both `SpkrLeft PA Volume` and `SpkrRight PA Volume` to `12`.
- `DisableSequence`:
  - Explicitly disables `COMP`, `BOOST`, `DAC`, `PBR`, `VISENSE` on both channels.

**Dependencies**
- Same ALSA UCM2 + mixer control-name dependency as above.
- Requires `PBR` controls to exist (not present in `DefaultEnableSeq.conf`), so profile assumes a richer control set.

**Integration role**
- Primary operational sequence for speaker device activation/deactivation.
- Provides deterministic gain/state on enable rather than inheriting prior mixer state.

**Risks**
- Fixed PA volume (`12`) may be too loud/quiet across board calibrations.
- Disable path does not reset `WSA MODE`/PA volume; stale state can persist between transitions.
- Sequence ordering can matter for pop/noise or fault behavior; changing order may regress audio stability.

**Study notes**
- Investigate intended semantics of `PBR` and whether it is mandatory for all boards using this profile.
- Validate volume `12` against platform thermal/speaker protection tuning.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa884x/two-speakers/init.conf`

**Purpose**
- Defines control remapping so two mono PA volume controls appear as one stereo user-facing control.

**Important symbols / configuration**
- `LibraryConfig.remap.Config`.
- `ctl.default.map`.
- Virtual control `"name='Speakers Volume'"`:
  - Left channel maps to `"name='SpkrLeft PA Volume'".vindex.0 0`.
  - Right channel maps to `"name='SpkrRight PA Volume'".vindex.1 0`.

**Dependencies**
- UCM library support for `LibraryConfig.remap`.
- Presence of both PA volume controls with those exact names.

**Integration role**
- Improves UX/API consistency: clients can manipulate one stereo control instead of two mono controls.
- Complements `SpeakerSeq.conf`, which initializes both underlying controls to the same value.

**Risks**
- Remap silently breaks if control names/indexing differ on another board/driver revision.
- If L/R ranges or TLV scales differ, merged stereo control can behave unevenly.

**Study notes**
- Verify that both PA controls share identical min/max/step and dB scale.
- Check how desktop mixers/PipeWire/PulseAudio expose this remapped control in practice.

