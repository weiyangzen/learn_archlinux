# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/kaanapali/MTP/Kaanapali-MTP.conf

Source group: `group-022993-674f477eb4a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/kaanapali/MTP/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM verb and device-level routing/policy for Kaanapali MTP audio paths (speaker, headphones, internal mic, headset mic).

**Important symbols / configuration**
- `SectionVerb.EnableSequence`: enables core LPASS DMA mixer links:
  - RX path: `RX_CODEC_DMA_RX_0 <- MultiMedia1`, `WSA_CODEC_DMA_RX_0 <- MultiMedia2`
  - TX/VA path: `MultiMedia3 -> TX_CODEC_DMA_TX_3`, `MultiMedia4 -> VA_CODEC_DMA_TX_0`
- Verb-level codec includes:
  - `/codecs/wcd939x/DefaultEnableSeq.conf`
  - `/codecs/wsa883x/DefaultEnableSeq.conf`
- `SectionDevice."Speaker"`:
  - Playback `hw:${CardId},1`, priority `100`, stereo
  - Includes qcom-lpass `wsa-macro` + `wsa883x` speaker enable/disable sequences
- `SectionDevice."Headphones"`:
  - Playback `hw:${CardId},0`, priority `200`, stereo
  - `PlaybackMixerElem "HP Digital"`
  - Jack policy: `JackControl "Headphone Jack"`, `JackHWMute "Speaker"`
- `SectionDevice."Mic"` (internal DMIC):
  - Capture `hw:${CardId},3`, priority `100`
  - Enables/disables `DMIC0` and `DMIC1` via `va-macro`
- `SectionDevice."Headset"` (external mic):
  - Capture `hw:${CardId},2`, priority `200`
  - `CaptureMixerElem "ADC2"`
  - Jack policy: `JackControl "Mic Jack"`, `JackHWMute "Mic"`

**Dependencies**
- Strong dependency on included sequence fragments under:
  - `/codecs/wcd939x/`
  - `/codecs/wsa883x/`
  - `/codecs/qcom-lpass/{rx-macro,tx-macro,va-macro,wsa-macro}/`
- Requires ALSA controls with exact names used in `cset` statements.

**Integration role**
- This is the functional use-case body loaded by top-level card config (`Kaanapali-MTP.conf`).
- Encodes path selection, PCM device mapping, and jack-driven mute behavior for runtime policy.

**Risks**
- Control-name fragility: any kernel/control rename breaks route activation.
- PCM index assumptions (`0/1/2/3`) are board-driver dependent.
- Priority ordering may unintentionally prefer headset/headphone routes if jack state handling is inconsistent.
- `JackHWMute "Mic"` semantics can be confusing; behavior depends on UCM/jack implementation details not shown here.

**Study notes**
- Verify `cset` control existence with `amixer -c <card> controls`.
- Confirm PCM-device mapping against `aplay -l` / `arecord -l`.
- Trace included fragments to understand full power/clock/mux sequencing.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/kaanapali/MTP/Kaanapali-MTP.conf`

**Purpose**
Top-level UCM profile for the Kaanapali MTP card; declares syntax, exposes `HiFi` use case, and applies boot/init includes.

**Important symbols / configuration**
- `Syntax 4`: expects UCM v2 syntax level 4 parsing behavior.
- `SectionUseCase."HiFi"` points to `/Qualcomm/kaanapali/MTP/HiFi.conf`.
- `BootSequence` sets startup speaker PA gains:
  - `SpkrLeft PA Volume = 12`
  - `SpkrRight PA Volume = 12`
- Global includes:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/codecs/wcd939x/init.conf`
  - `/codecs/wsa883x/init.conf`
  - `/codecs/qcom-lpass/wsa-macro/init.conf`

**Dependencies**
- Depends on generic UCM library includes plus Qualcomm codec/macro init files.
- Requires matching codec stack (wcd939x + wsa883x + qcom-lpass macros) in deployed UCM tree.

**Integration role**
- Entry-point card profile loaded by ALSA UCM for this hardware variant.
- Delegates runtime route behavior to `HiFi.conf` and centralizes boot-time control baseline.

**Risks**
- Boot PA volume hardcoding may be too loud/quiet across SKU tuning variants.
- Missing or mismatched include files causes profile load failure.
- `Syntax 4` compatibility depends on userspace ALSA/UCM version.

**Study notes**
- Validate effective boot gains on real hardware to avoid clipping/distortion.
- Compare with sibling board configs to identify reused vs board-specific init patterns.
- If bring-up fails, first check include path resolution and UCM syntax support.

