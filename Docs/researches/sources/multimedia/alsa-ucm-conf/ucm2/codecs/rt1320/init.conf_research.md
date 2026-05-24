# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt1320/init.conf

Source group: `group-023088-81b4dae68315`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt1320/init.conf`

### Purpose
Sets RT1320-specific UCM initialization behavior for:
- Speaker amp switch exposure/remapping
- Mic (DMIC path) switch exposure/remapping
- LED trigger attachment for speaker/mic controls

It adapts control naming/indexing based on whether the runtime config has one or two amps/mics.

### Important symbols / configuration
- `DefineMacro.rt1320spkled.If.0`  
  Attaches `speaker` LED to per-amp controls:
  - `rt1320-${__Amp} OT23 L Switch`
  - `rt1320-${__Amp} OT23 R Switch`
  Gated by regex match of `__ForAmps` against `SpeakerAmps`.

- `If.spk_init_rt1320`  
  Runs speaker init only when `"rt1320"` appears in `MultiSpeakerShadow`.  
  Invokes macro instances for amp 1 and (optionally) amp 2.

- `Define.SpeakerMixerElem` defaults to `"rt1320-1 OT23"`; may be redefined to `"rt1320 OT23"` in `If.oneAmp` / `If.twoAmps`.

- `LibraryConfig.remap.Config` speaker mappings  
  Creates virtual control `"rt1320 OT23 Playback Switch"` mapped to underlying L/R switches.
  - `If.oneAmp`: maps to `rt1320-1` L/R
  - `If.twoAmps`: maps to both `rt1320-1` and `rt1320-2` controls with vindex layout

- `Define.MicMixerElem` defaults to `"rt1320-1 FU"`.

- `DefineMacro.rt1320micled.If.0`  
  Attaches `mic` LED to `rt1320-${__Mic} FU Capture Switch`, gated by `Mics`.

- `If.mic_init_rt1320`  
  Runs only when `"rt1320"` appears in `MultiMicShadow`; initializes LED attachments and, when two mics are present, remaps to virtual `"rt1320 FU Capture Switch"` with explicit indices `vindex.0..7`.

### Dependencies
- UCM parser features: `If`, `Condition`, `Define`, `DefineMacro`, `LibraryConfig.remap.Config`.
- Runtime variables supplied externally (not defined here):  
  `SpeakerAmps`, `MultiSpeakerShadow`, `Mics`, `MultiMicShadow`, and macro vars `__ForAmps`, `__Amp`, `__ForMics`, `__Mic`.
- ALSA control namespace must contain the referenced control IDs exactly (e.g., `rt1320-1 OT23 L Switch`, `rt1320-2 FU Capture Switch`).

### Integration role
This file is a codec-local normalization layer: it translates physical RT1320 control topology (1 or 2 instances) into stable virtual mixer elements and LED hookups expected by higher-level UCM verb/device logic.

### Risks
- Regex conditions are permissive (`"1"`, `"2"`); behavior relies on upstream variable formatting being predictable.
- Remap blocks hardcode control names and indices; any kernel/control-name drift will break mapping.
- In two-amp speaker remap, both `rt1320-1` L/R are assigned to `vindex.0`, and both `rt1320-2` L/R to `vindex.1`; channel semantics depend on ALSA remap interpretation and may be non-obvious.

### Study notes
- Track where `SpeakerAmps`/`Mics` are populated to confirm expected values (`1`, `2`, or combined forms).
- Cross-check sibling codec `init.conf` patterns to validate whether this remap/index style is intentional.
- Validate final exposed controls via `amixer controls`/`cset` in one-amp vs two-amp hardware configs.

