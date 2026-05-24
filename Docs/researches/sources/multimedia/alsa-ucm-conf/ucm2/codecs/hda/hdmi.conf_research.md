# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/hda/hdmi.conf

Source group: `group-023078-bfc0239fde9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/hda/hdmi.conf`

**Purpose**
- Defines reusable UCM macro `DefineMacro.HDMI` to conditionally create an HDMI/DP playback device section for HDA codecs.
- Encapsulates jack detection naming, PCM selection, and IEC958 switch enable/disable behavior per HDMI output number.

**Important symbols / configuration**
- Macro args: `Number`, `Device`, `Priority`.
- `If.1` (`RegexMatch` on `${var:-__Device}` with `(^$|0)`):
  - `True`: `__Suffix=""`
  - `False`: `__Suffix=",pcm=${var:__Device}"`
- `If.2` (`ControlExists`):
  - Requires mixer control `iface=CARD,name='HDMI/DP${var:__Suffix} Jack'`.
  - If present, emits `SectionDevice."HDMI${var:__Number}"`.
- Device section behavior:
  - `EnableSequence`: `IEC958 Playback Switch` at `index=${eval:($__Number-1)} on`
  - `DisableSequence`: same control `off`
  - `Value`:
    - `PlaybackPriority=${var:__Priority}`
    - `PlaybackPCM=hw:${CardId},${var:__Device}`
    - `JackControl=HDMI/DP${var:__Suffix} Jack`

**Dependencies**
- ALSA UCM2 macro/condition system (`DefineMacro`, `If`, `ControlExists`, `RegexMatch`, `eval`).
- HDA card exposing matching controls:
  - `HDMI/DP... Jack`
  - `IEC958 Playback Switch` with expected index mapping.

**Integration role**
- Acts as a shared codec-level template likely invoked by higher-level UCM files to instantiate multiple HDMI outputs consistently.
- Bridges card control naming conventions to user-visible playback devices.

**Risks / edge cases**
- Regex `(^$|0)` may be broader than intended depending on match semantics (could treat any value containing `0` as “default”).
- `index=${eval:($__Number-1)}` assumes numbering starts at 1; bad input can produce invalid index.
- Hard-coded control names are fragile across vendor/kernel naming differences.
- Device creation is gated entirely by `ControlExists`; missing/renamed jack control suppresses section even if PCM exists.

**Study notes**
- Verify where this macro is invoked and what values are passed for `Number/Device/Priority`.
- Confirm actual card control names via `amixer controls`/`amixer contents`.
- Check UCM parser behavior for `RegexMatch` (full-match vs substring) to validate `__Suffix` branching.

