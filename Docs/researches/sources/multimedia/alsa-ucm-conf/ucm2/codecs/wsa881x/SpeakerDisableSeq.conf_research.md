# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa881x/SpeakerDisableSeq.conf

Source group: `group-023110-ad4109f9d2dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa881x/DefaultEnableSeq.conf`

**Purpose**
- Defines a baseline `EnableSequence` for the WSA881x codec path, turning on core left/right speaker signal-chain switches.

**Important symbols/config**
- ALSA UCM command pattern: `cset "name='<control>' <value>"`.
- Enables (`1`): `COMP`, `BOOST`, `DAC` for both `SpkrLeft` and `SpkrRight`.
- Keeps `VISENSE` disabled (`0`) on both channels.

**Dependencies**
- Requires ALSA mixer controls with exact names:
  - `SpkrLeft/Right COMP Switch`
  - `SpkrLeft/Right BOOST Switch`
  - `SpkrLeft/Right DAC Switch`
  - `SpkrLeft/Right VISENSE Switch`
- Depends on UCM2 parser/executor and a kernel codec driver exposing these controls.

**Integration role**
- Likely reused as a generic/default “power-up” step in higher-level UCM verb/device profiles for this codec.

**Risks**
- Hard dependency on control-name stability; rename/mismatch breaks sequence.
- `VISENSE` forced off may disable diagnostics/feedback features where expected.

**Study notes**
- Check where this file is included/referenced by codec/card-level UCM profiles.
- Confirm whether `VISENSE` is intentionally disabled for all hardware variants.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa881x/SpeakerDisableSeq.conf`

**Purpose**
- Defines `DisableSequence` to fully shut down both speaker channels.

**Important symbols/config**
- Sets all listed switches to `0` for left/right:
  - `COMP`, `BOOST`, `DAC`, `VISENSE`.

**Dependencies**
- Same control-name dependency as enable sequences.
- Assumes these controls are safe to power down in this direct order.

**Integration role**
- Used when speaker route is deactivated (device switch, suspend, route change), ensuring amp/DAC path is off.

**Risks**
- No conditional checks; failure of one control set may leave partial state.
- Direct off toggles could cause pop/click on some hardware if ramp/mute is required elsewhere.

**Study notes**
- Verify whether pop-suppression is handled in other UCM steps or codec firmware.
- Compare disable ordering with vendor recommendations for WSA881x.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa881x/SpeakerEnableSeq.conf`

**Purpose**
- Speaker-specific `EnableSequence` that powers the chain and sets output gain.

**Important symbols/config**
- Same switch enables as default file (`COMP/BOOST/DAC=1`, `VISENSE=0` both channels).
- Adds gain controls:
  - `SpkrLeft PA Volume` = `12`
  - `SpkrRight PA Volume` = `12`

**Dependencies**
- Requires additional mixer controls:
  - `SpkrLeft PA Volume`, `SpkrRight PA Volume`.
- Depends on codec volume scale semantics (value `12` must be valid for this control range).

**Integration role**
- This is the active speaker-route bring-up sequence; compared to `DefaultEnableSeq`, it includes explicit PA volume programming.

**Risks**
- Hardcoded PA volume may be too loud/quiet across devices, tunings, or regions.
- No explicit mute/ramp sequence before gain set; potential transient noise risk if not handled elsewhere.

**Study notes**
- Confirm PA volume range and dB mapping for WSA881x to interpret `12`.
- Check whether profile-level logic overrides volume later (PulseAudio/PipeWire/ACP interactions).

