# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8250/Qualcomm-RB5-WSA8815-Speakers-DMIC0.conf

Source group: `group-023006-c6fd43c9dc93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8250/HDMI.conf`

**Purpose**
Defines the UCM verb/device setup for HDMI playback on Qualcomm SM8250 RB5, with a simple enable/disable mixer path and one output device.

**Important symbols/configuration**
- `SectionVerb`
  - `EnableSequence`: `cset "name='TERT_MI2S_RX Audio Mixer MultiMedia1' 1"`
  - `DisableSequence`: same control set to `0`
  - `Value.TQ "HiFi"`: tags verb quality/use profile.
- `SectionDevice."HDMI"`
  - `Comment "HDMI Digital Stereo Output"`
  - `PlaybackPCM "hw:${CardId}"`
  - `PlaybackPriority 200` (higher than many internal paths, likely preferred when available)

**Dependencies**
- ALSA UCM2 parser/features (`SectionVerb`, `SectionDevice`, `cset`, variable expansion `${CardId}`).
- Kernel/ASoC control must expose mixer control `TERT_MI2S_RX Audio Mixer MultiMedia1`.

**Integration role**
Acts as one selectable use-case branch (HDMI) referenced by the SM8250 top-level RB5 UCM file. It provides routing and PCM target for digital output.

**Risks**
- Hardcoded mixer control string is brittle across kernel/audio driver naming changes.
- `PlaybackPCM "hw:${CardId}"` assumes correct default device/subdevice mapping; mismatch can route to wrong node or fail open.
- Minimal sequencing (single `cset`) may be insufficient if platform routing requirements evolve.

**Study notes**
- Verify control existence via `amixer -c <card> controls`.
- Confirm actual ALSA device mapping (`aplay -l`) to validate no explicit device index is needed for HDMI on this card.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8250/HiFi.conf`

**Purpose**
Defines main `HiFi` audio path for RB5: speaker playback plus DMIC0 capture, including Qualcomm LPASS macro and WSA881x codec enable/disable sequences.

**Important symbols/configuration**
- `SectionVerb`
  - Enables:
    - `WSA_CODEC_DMA_RX_0 Audio Mixer MultiMedia2` -> `1`
    - `MultiMedia3 Mixer VA_CODEC_DMA_TX_0` -> `1`
  - Includes default codec enable: `Include.wsae.File "/codecs/wsa881x/DefaultEnableSeq.conf"`
  - Disables same two controls to `0`.
  - `Value.TQ "HiFi"`.
- `SectionDevice."Speaker"`
  - Includes layered enable/disable sequences from:
    - `/codecs/qcom-lpass/wsa-macro/...`
    - `/codecs/wsa881x/...`
  - `PlaybackPCM "hw:${CardId},1"`
  - `PlaybackPriority 100`
- `SectionDevice."Mic"`
  - Includes DMIC0 control sequences from `/codecs/qcom-lpass/va-macro/...`
  - `CapturePCM "hw:${CardId},2"`
  - `CapturePriority 100`

**Dependencies**
- External include files under `/codecs/wsa881x`, `/codecs/qcom-lpass/wsa-macro`, `/codecs/qcom-lpass/va-macro`.
- Mixer controls for WSA and VA DMA paths must exist and match exact names.
- ALSA card exposes PCM device indices `,1` (playback) and `,2` (capture).

**Integration role**
Primary internal audio use-case for RB5, wiring both playback and capture endpoints. It is the core “everyday” profile contrasted with HDMI-specific profile.

**Risks**
- Strong coupling to include-file availability and naming; missing include breaks route setup.
- Device index assumptions (`1`, `2`) can drift with driver changes.
- Sequencing order across LPASS and codec includes may be order-sensitive; regressions can appear as no-audio or pop/click issues.

**Study notes**
- Trace included sequence files to understand full control graph (not visible in this snippet).
- Validate runtime transitions (`alsaucm set _verb HiFi`, then device enable/disable) and watch mixer diffs.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8250/Qualcomm-RB5-WSA8815-Speakers-DMIC0.conf`

**Purpose**
Top-level UCM profile declaration (`Syntax 3`) that registers available use-cases for this RB5 hardware variant.

**Important symbols/configuration**
- `Syntax 3`: indicates UCM syntax version.
- `SectionUseCase."HiFi"`
  - `File "/Qualcomm/sm8250/HiFi.conf"`
  - Comment: hi-fi music profile.
- `SectionUseCase."HDMI"`
  - `File "/Qualcomm/sm8250/HDMI.conf"`
  - Comment: HDMI output profile.

**Dependencies**
- Correct presence/path of referenced files:
  - `/Qualcomm/sm8250/HiFi.conf`
  - `/Qualcomm/sm8250/HDMI.conf`
- UCM loader resolving these paths within installed `ucm2` hierarchy.

**Integration role**
Entry-point manifest for this board+codec configuration; exposes selectable verbs/use-cases to user space (`alsaucm`, PulseAudio/PipeWire policy layers).

**Risks**
- Any rename/move of referenced files breaks profile loading.
- Only two use-cases are declared; if additional hardware paths exist but unlisted, they remain inaccessible via UCM policy.

**Study notes**
- Confirm installed card name matches this profile selection logic in ALSA UCM discovery.
- Useful pivot file for mapping board variant naming to actual route definitions.

