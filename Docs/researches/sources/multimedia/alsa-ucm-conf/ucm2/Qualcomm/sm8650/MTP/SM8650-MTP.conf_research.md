# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8650/MTP/SM8650-MTP.conf

Source group: `group-023008-9ed390cfaa86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8650/MTP/HiFi.conf`

### Purpose
Defines the `HiFi` verb behavior and a `Speaker` playback device profile for the SM8650 MTP UCM2 setup.

### Important symbols / configuration
- `SectionVerb`
  - `EnableSequence`: sets mixer control  
    - `cset "name='WSA_CODEC_DMA_RX_0 Audio Mixer MultiMedia2' 1"`
  - `Include.wsae.File`: pulls shared enable sequence from WSA884x two-speaker codec config.
  - `Value.TQ "HiFi"`: labels target quality/use-case name.
- `SectionDevice."Speaker"`
  - `Include.wcdspk1e.File`: speaker enable sequence (qcom LPASS wsa-macro).
  - `Include.wcdspk1d.File`: speaker disable sequence.
  - `Include.wsaspkd.File`: additional speaker sequence from WSA884x two-speaker profile.
  - `Value`:
    - `PlaybackChannels 2`
    - `PlaybackPriority 100`
    - `PlaybackPCM "hw:${CardId},1"`
    - `PlaybackMixer "default:${CardId}"`

### Dependencies
- External include files under:
  - `/codecs/wsa884x/two-speakers/...`
  - `/codecs/qcom-lpass/wsa-macro/...`
- Uses `${CardId}` substitution from UCM context.
- Requires matching ALSA controls/PCM endpoints (`WSA_CODEC_DMA_RX_0...`, `hw:...,1`).

### Integration role
Acts as the concrete runtime behavior for the `HiFi` use-case referenced by board-level `SM8650-MTP.conf`, wiring generic use-case selection to hardware-specific mixer and speaker routing sequences.

### Risks
- Control name mismatch (`WSA_CODEC_DMA_RX_0...`) can break enable path.
- Hardcoded `PlaybackPCM` device index `1` may fail if card topology differs.
- Multiple include chains increase coupling to codec macro file layout and naming stability.

### Study notes
- Trace included `DefaultEnableSeq.conf`, `SpeakerEnableSeq.conf`, `SpeakerDisableSeq.conf`, and `SpeakerSeq.conf` to understand full power/routing order.
- Validate whether `PlaybackPriority 100` competes with other device sections in the same card profile.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8650/MTP/SM8650-MTP.conf`

### Purpose
Top-level UCM2 card profile for SM8650 MTP: declares syntax level, exposes `HiFi` use-case, and imports shared card/codec initialization fragments.

### Important symbols / configuration
- `Syntax 4`: UCM syntax version requirement.
- `SectionUseCase."HiFi"`
  - `File "/Qualcomm/sm8650/MTP/HiFi.conf"`
  - `Comment "HiFi quality Music."`
- Global includes:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`
  - `Include.wsa-init.File "/codecs/wsa884x/two-speakers/init.conf"`
  - `Include.wsam-init.File "/codecs/qcom-lpass/wsa-macro/init.conf"`

### Dependencies
- Depends on `HiFi.conf` in same board directory.
- Depends on shared library includes under `/lib` and codec init includes under `/codecs/...`.
- Runtime expects these include paths to exist in installed alsa-ucm-conf layout.

### Integration role
Serves as board entrypoint: maps the user-visible `HiFi` use-case to its detailed implementation and ensures card/control remap plus codec init layers are loaded before/with use-case activation.

### Risks
- Missing or relocated include files will break profile load.
- If shared init/remap semantics change upstream, board behavior can change without edits here.
- Only one use-case shown (`HiFi`), so absence of fallback/alternate paths may limit functionality on variant hardware.

### Study notes
- Review `/lib/card-init.conf` and `/lib/ctl-remap.conf` to understand global control normalization.
- Compare with other SM8650 board profiles to see expected additional use-cases/devices and whether this file is intentionally minimal.

