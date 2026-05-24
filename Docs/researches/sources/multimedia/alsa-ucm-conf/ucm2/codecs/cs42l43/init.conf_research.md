# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs42l43/init.conf

Source group: `group-023066-9aff3ff449d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/cs42l43/init.conf`

### Purpose
Defines ALSA UCM2 codec-specific initialization/remap behavior for `cs42l43`, mainly:
- Remapping user-facing headset mic controls to internal decimator controls.
- Applying a conditional boot-time speaker digital volume default.

### Important symbols / configuration
- `LibraryConfig.remap.Config`
- `ctl.default.map`
- `"cs42l43 Headset Microphone Capture Switch"` → `"cs42l43 Decimator 1 Switch"` (`vindex.0 0`)
- `"cs42l43 Headset Microphone Capture Volume"` → `"cs42l43 Decimator 1 Volume"` (`vindex.0 0`)
- `If.0.Condition`
- `Type String`
- `Empty "${var:-@OutMix>0dB}"`
- `True.BootSequence`
- `cset "name='cs42l43 Speaker Digital Volume' 128"`

### Dependencies
- ALSA UCM2 parser semantics (`LibraryConfig`, `If`, `Condition`, `BootSequence`, `cset`).
- Presence of matching mixer kcontrols in driver/userspace (`cs42l43 ...` control names must exist exactly).
- A variable expansion/evaluation path for `${var:-@OutMix>0dB}` used by the `Empty` condition.

### Integration role
- Acts as early codec policy glue between generic UCM UI control names and hardware-exposed controls.
- Ensures headset mic capture controls presented to higher layers route to decimator 1.
- Sets an explicit speaker digital volume baseline at boot when the condition evaluates true.

### Risks / fragility
- Control-name coupling is strict; kernel/driver rename breaks remap silently at runtime behavior level.
- Conditional expression is non-obvious; misread/mis-set variable behavior could skip or force volume init unexpectedly.
- Hardcoded digital volume (`128`) may be platform-dependent and could cause loudness/safety issues if scale assumptions differ.
- No visible fallback if target controls are missing.

### Study notes
- Verify actual TLV/volume scale for `Speaker Digital Volume` to interpret what `128` means on this codec.
- Check where `var` is expected to be set in surrounding UCM profiles to understand when `If.0` triggers.
- Cross-check sibling codec `init.conf` files for shared patterns and intended default-volume conventions.
- Validate at runtime with `amixer`/`alsaucm` that remapped controls affect decimator 1 as intended.

