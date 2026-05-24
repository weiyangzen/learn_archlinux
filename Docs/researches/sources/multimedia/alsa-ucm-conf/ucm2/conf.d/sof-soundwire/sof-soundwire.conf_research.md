# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-soundwire/sof-soundwire.conf

Source group: `group-023201-d7203c473078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-soundwire/sof-soundwire.conf`

**Purpose**
- Top-level ALSA UCM2 profile for SOF + SoundWire cards.
- Declares `HiFi` use case, derives codec/topology capabilities from `${CardComponents}`, conditionally loads codec init snippets, and sets boot-time mixer/DSP behavior.

**Important symbols / configuration**
- `Syntax 7`: uses modern UCM syntax/features.
- `SectionUseCase."HiFi"` -> `/sof-soundwire/HiFi.conf`: main playback/capture use case entry.
- Base `Define` defaults (`SpeakerCodec1`, `HeadsetCodec1`, `MicCodec1`, channel/amp/mic counts, IEC61937 PCM list) are empty/safe fallbacks.
- `DefineRegex` parses card metadata:
  - speaker/headset/mic codec tags (`spk:`, `hs:`, `mic:`),
  - speaker config (`cfg-spk`, `cfg-amp`),
  - mic array count (`cfg-mics`),
  - IEC61937-enabled HDMI PCM IDs,
  - `MultiCodec` detection for specific Realtek parts (`rt712/713/721/722/1320`).
- Compatibility/normalization logic:
  - `If.old_multi_spk` merges older dual `spk:` kernel tags into `cs42l43-spk+cs35l56`.
  - `If.multi_*` shadow+clear per-function codec vars when one multi-function codec handles speaker/mic/headset.
- Conditional codec init includes:
  - speaker (`If.spk_init`), headset (`If.hs_init`), mic (`If.mic_init`) with regex-gated codec allowlists.
- Control/boot setup:
  - LED detach for `rt715` mic path.
  - `ControlExists`-guarded `cset` enable for `PGA2`/`PGA5` capture switches.
  - DMIC NHLT export via `-nhlt-dmic-info` when mic array count present.
- HDMI IEC61937 handling:
  - includes HDMI PCM macros and persists config if PCM 5/6/7 listed.
- SOF DSP post-processing setup:
  - imports DSP variables (`/Intel/sof-hda-dsp/dsp.conf`),
  - defines DRC/EQ/beamformer boot macros for `PostMixerSpeaker`, `MicArray`, and `Dmic0`.

**Dependencies**
- Included UCM fragments:
  - `/sof-soundwire/HiFi.conf`
  - `/common/ctl/led.conf`
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/common/pcm/hdmi.conf`
  - `/Intel/sof-hda-dsp/dsp.conf`
  - codec-specific `/codecs/<codec>/init.conf` resolved at runtime.
- Runtime assumptions:
  - `${CardComponents}` string contains standardized tokens.
  - ALSA controls may or may not exist (handled with `ControlExists`).
  - external helper `-nhlt-dmic-info` is available in boot sequence environment.

**Integration role**
- Acts as the orchestration layer between kernel-reported card composition and codec/DSP-specific UCM fragments.
- Bridges hardware discovery (`CardComponents`) into deterministic UCM variable values and conditional include paths.
- Central point for HDMI IEC61937 persistence and default SOF processing chain boot setup.

**Risks**
- Regex-driven parsing is brittle to token format drift in `${CardComponents}`.
- Codec allowlists (`If.spk_init/hs_init/mic_init`) can miss new parts, causing silent lack of init.
- Dynamic include paths depend on exact codec naming (`/codecs/${var:...}/init.conf`).
- Boot-time `cset` assumptions may vary by firmware/control map despite `ControlExists` guards.
- External DMIC info command failure path is not described here.

**Study notes**
- Trace variable lifecycle: `Define` defaults -> `DefineRegex` extraction -> `If.multi_*` rewrites -> codec includes.
- Verify how `MultiSpeakerShadow`/`MultiMicShadow` are consumed in included `multi_init` files.
- Cross-read `/sof-soundwire/HiFi.conf` and codec `init.conf` files to see actual device/verb controls affected.
- Confirm kernel `CardComponents` examples to validate regex coverage and backward-compatibility branch behavior.

