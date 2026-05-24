# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-RB3Gen2/QCS6490-RB3Gen2.conf

Source group: `group-022996-d8c433b49fb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-RB3Gen2/HiFi.conf`

### Purpose
Defines the `HiFi` UCM verb and two device profiles (`Speaker`, `Mic1`) for QCS6490 RB3Gen2, including mixer routing and codec/macro enable/disable sequences.

### Important symbols / configuration
- `SectionVerb.Value.TQ "HiFi"`: human-facing verb label.
- `SectionVerb.EnableSequence`:
  - Enables playback path: `WSA_CODEC_DMA_RX_0 ... MultiMedia1`.
  - Enables capture TX path: `MultiMedia2 Mixer VA_CODEC_DMA_TX_0`.
- `Include.wsae.File "/codecs/wsa883x/DefaultEnableSeq.conf"`: default external codec enable staging.
- `SectionDevice."Speaker"`:
  - Uses both LPASS WSA macro and `wsa883x` codec speaker enable/disable includes.
  - `PlaybackPCM "hw:${CardId},0"`, mixer `default:${CardId}`, element `"Speakers"`.
  - `PlaybackPriority 100`.
- `SectionDevice."Mic1"`:
  - Enables/disables two digital mic lines via VA macro (`DMIC0`, `DMIC1`).
  - `CapturePCM "hw:${CardId},1"`.
  - `CapturePriority 100`.

### Dependencies
- External include files under:
  - `/codecs/wsa883x/...`
  - `/codecs/qcom-lpass/wsa-macro/...`
  - `/codecs/qcom-lpass/va-macro/...`
- ALSA controls referenced by literal `cset` names must exist in the target kernel/audio topology.

### Integration role
Acts as the operational per-usecase profile consumed by the card-level UCM file; binds logical devices to concrete PCM indices and vendor-specific power/routing sequences.

### Risks
- Hardcoded control names are fragile across kernel/firmware/topology changes.
- Assumes PCM device numbering (`0` playback, `1` capture) is stable.
- Missing include files or renamed mixer elements will break device activation.

### Study notes
- Verify control names with `amixer controls` on target hardware.
- Confirm included sequence files for pop-noise handling, gain defaults, and power ordering.
- Check whether both `DMIC0/1` are intentionally always paired for `Mic1`.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-RB3Gen2/QCS6490-RB3Gen2.conf`

### Purpose
Top-level UCM card definition for QCS6490 RB3Gen2; declares syntax version, exposes `HiFi` use case, and pulls shared init/remap fragments.

### Important symbols / configuration
- `Syntax 4`: parser/feature level requirement.
- `SectionUseCase."HiFi"` points to `/Qualcomm/qcs6490/QCS6490-RB3Gen2/HiFi.conf`.
- Global includes:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/codecs/wsa883x/init.conf`
  - `/codecs/qcom-lpass/wsa-macro/init.conf`

### Dependencies
- UCM core library includes (`/lib/...`) for generic card init and control remapping.
- Codec/macro init fragments for WSA path setup before usecase activation.

### Integration role
Entry point loaded by ALSA UCM for this card; wires shared initialization to the concrete `HiFi` behavior file.

### Risks
- Any path mismatch in includes/usecase file prevents profile load.
- Shared init/remap behavior may change globally and affect this board unexpectedly.

### Study notes
- Compare with sibling Qualcomm board configs to identify board-specific vs shared policy.
- Inspect included `init.conf` files to understand baseline state before `HiFi` device sequences run.

