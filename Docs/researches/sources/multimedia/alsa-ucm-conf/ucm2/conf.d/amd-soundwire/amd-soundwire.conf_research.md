# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/amd-soundwire/amd-soundwire.conf

Source group: `group-023134-1312b3b84a01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/amd-soundwire/amd-soundwire.conf`

**Purpose**
- Top-level ALSA UCM2 card profile for AMD SoundWire systems.
- Defines `HiFi` use case, discovers attached codecs/mic topology from `CardComponents`, conditionally includes codec init fragments, and sets boot-time mixer/DSP/HDMI behaviors.

**Important symbols and configuration**
- `Syntax 7`: UCM syntax version gate.
- `SectionUseCase."HiFi"` -> `/sof-soundwire/HiFi.conf`: primary playback/capture use case.
- Base includes:
  - `/common/ctl/led.conf`
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
- `Define` defaults (empty/safe baseline): `SpeakerCodec1`, `HeadsetCodec1`, `MicCodec1`, channel/amp/mic counts, IEC61937 PCM list.
- `DefineRegex` parses `${CardComponents}` into runtime vars:
  - speaker codec/channels/amps (`spk:`, `cfg-spk:`, `cfg-amp:`)
  - headset codec (`hs:`)
  - mic codec/count (`mic:`, `cfg-mics:`)
  - HDMI IEC61937 devices (`iec61937-pcm:`)
  - multi-codec detection (`MultiCodec` matches `rt712|rt713|rt721|rt722|rt1320`).
- Compatibility shim: `If.old_multi_spk` normalizes older dual-`spk:` kernel tags into `cs42l43-spk+cs35l56`.
- Multi-codec flow:
  - `If.multi_init` includes `/codecs/${MultiCodec1}/init.conf` and shadows original speaker/mic vars.
  - `If.multi_speaker`, `If.multi_mic`, `If.multi_headset` clear per-function codec vars when handled as multi-codec.
- Per-function codec init includes:
  - speaker: `If.spk_init`
  - headset: `If.hs_init`
  - mic: `If.mic_init`
- Special mic LED detach for `rt715`: `If.mic_init_rt715` with `SetLED ... Action="detach"`.
- PGA capture enable on boot if controls exist:
  - `PGA2.0 2 Master Capture Switch`
  - `PGA5.0 5 Master Capture Switch`
- DMIC array metadata dump when mic count present:
  - `exec "-nhlt-dmic-info -o ${LibDir}/dmics-nhlt.json"`.
- HDMI include/macros:
  - `/common/pcm/hdmi.conf`
  - `HdmiDevice` macros for PCM devs 5/6/7
  - save HDMI IEC61937 config when list contains 5/6/7.
- DSP processing setup via `/Intel/sof-hda-dsp/dsp.conf`:
  - speaker DRC/IIR/FIR boot setup
  - mic-array IIR/DRC/TDFB setup
  - DMIC0 array IIR/DRC/TDFB setup.

**Dependencies**
- Relies on UCM include tree: `common`, `lib`, `codecs/*`, `Intel/sof-hda-dsp/*`, `sof-soundwire/HiFi.conf`.
- Relies on kernel-exposed `CardComponents` string format and ALSA control names.
- Uses external helper `-nhlt-dmic-info`.

**Integration role**
- Acts as orchestration layer between hardware discovery (`CardComponents`), codec-specific init fragments, HDMI policy, control defaults, and SOF DSP post-processing boot macros.
- Bridges older/newer kernel component tagging patterns to keep one profile functional across platform generations.

**Risks / fragility points**
- Regex-driven parsing is sensitive to kernel `CardComponents` format changes.
- Hardcoded codec/control name lists may miss new devices or revised control labels.
- Conditional emptying of codec vars in multi-codec path can suppress per-codec init if matching logic is wrong.
- Boot `cset` assumes specific controls exist; guarded checks reduce but do not eliminate behavior drift.
- `-nhlt-dmic-info` runtime availability affects DMIC metadata generation.

**Study notes**
- Trace evaluation order: defaults -> regex extraction -> compatibility shim -> multi-codec handling -> per-codec init -> boot/control/DSP macros.
- Validate with real `${CardComponents}` samples to confirm regex captures and multi-codec branch behavior.
- Inspect referenced codec `init.conf` files to understand final mixer/control programming.
- For debugging missing audio paths, check whether relevant codec var was cleared by multi-codec conditions.

