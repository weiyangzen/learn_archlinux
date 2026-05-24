# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/glymur/GLYMUR-CRD.conf

Source group: `group-022992-bbe1e403eb57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/glymur/GLYMUR-CRD.conf`

**Purpose**
Defines the top-level UCM card profile for Qualcomm `glymur`, exposing a single `HiFi` use case and wiring shared init/remap snippets.

**Important symbols/configuration**
- `Syntax 4`: UCM syntax version requirement.
- `SectionUseCase."HiFi"`: maps user-facing HiFi mode to `/Qualcomm/glymur/HiFi.conf`.
- `Include.card-init.File "/lib/card-init.conf"`
- `Include.ctl-remap.File "/lib/ctl-remap.conf"`
- `Include.wsa-init.File "/codecs/wsa884x/four-speakers/init.conf"`
- `Include.wsam-init.File "/codecs/qcom-lpass/wsa-macro/four-speakers/init.conf"`

**Dependencies**
- Depends on shared library snippets under `/lib`.
- Depends on codec/macro init sequences for `wsa884x` and `qcom-lpass/wsa-macro`.
- Depends on `HiFi.conf` for actual verb/device behavior.

**Integration role**
Acts as the card entrypoint that ALSA UCM loads first; delegates detailed routing/sequences to included fragments and the HiFi use-case file.

**Risks**
- Any missing include file breaks profile load/activation.
- Tight coupling to specific Qualcomm codec path layout; porting across boards may fail without matching include tree.
- Only one declared use case (`HiFi`), so no fallback/alternate mode here.

**Study notes**
- Confirm include files exist in deployed rootfs with exact paths.
- Review `card-init.conf` and `ctl-remap.conf` for board-wide side effects.
- Verify whether additional use cases are intentionally omitted.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/glymur/HiFi.conf`

**Purpose**
Implements the `HiFi` verb and device-level playback/capture behavior for Qualcomm X1E80100-class setup, including speaker and internal mic paths.

**Important symbols/configuration**
- `SectionVerb`:
- `EnableSequence` sets mixer controls:
- `WSA_CODEC_DMA_RX_0 Audio Mixer MultiMedia1 = 1`
- `MultiMedia2 Mixer VA_CODEC_DMA_TX_0 = 1`
- Includes speaker enable sequences from `wsa884x` and `wsa-macro`.
- `Value { TQ "HiFi" }`
- `SectionDevice."Speaker"`:
- Includes speaker enable/disable sequences and `SpeakerSeq.conf`.
- `PlaybackChannels 4`
- `PlaybackPriority 100`
- `PlaybackPCM "hw:${CardId},0"`
- `PlaybackMixer "default:${CardId}"`
- `PlaybackMixerElem "Speakers"`
- `SectionDevice."Mic"`:
- Includes `va-macro` DMIC0/DMIC1 enable/disable sequences.
- `CapturePriority 100`
- `CapturePCM "hw:${CardId},1"`

**Dependencies**
- External sequence files under:
- `/codecs/wsa884x/four-speakers/...`
- `/codecs/qcom-lpass/wsa-macro/...`
- `/codecs/qcom-lpass/va-macro/...`
- Runtime ALSA controls must expose exact `cset` control names.

**Integration role**
Provides concrete verb/device routing used when `GLYMUR-CRD.conf` selects HiFi. It bridges UCM policy to SoC codec/macro-specific control programming.

**Risks**
- Hard-coded control names are fragile across kernel/driver naming changes.
- Fixed PCM indices (`0` playback, `1` capture) assume stable card topology.
- `PlaybackChannels 4` requires app/audio stack compatibility; mismatch can cause downmix/route issues.
- Sequence ordering across included files may be sensitive; changes can impact bring-up/pop/no-audio behavior.

**Study notes**
- Validate control names via `amixer -c <card>` on target hardware.
- Inspect included enable/disable seq files to understand exact power/route transitions.
- Check whether mono/stereo fallback devices are needed for clients not handling 4-channel playback.

