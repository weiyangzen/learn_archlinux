# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_rt5514/Google-Eve-1.0-HiFi.conf

Source group: `group-022939-6c9ed1785a26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_rt5514/Google-Eve-1.0-HiFi.conf`

**Purpose**
Defines a UCM2 `SectionDevice` named `Mic` for the Eve/RT5514 AVS profile, specifically configuring digital microphone capture routing and channel count for the HiFi use case.

**Important symbols / configuration**
- `SectionDevice."Mic"`: logical capture device exposed by this use case.
- `Comment "Digital Microphone"`: human-readable label.
- `Value.CapturePCM "hw:${CardId},1"`: binds capture to ALSA hw device index `1` on the active card.
- `Value.CaptureChannels 4`: expects a 4-channel DMIC capture stream.
- `EnableSequence` / `DisableSequence`: toggles four mixer switches:
  - `Sto1 ADC MIXL DMIC Switch`
  - `Sto1 ADC MIXR DMIC Switch`
  - `Sto2 ADC MIXL DMIC Switch`
  - `Sto2 ADC MIXR DMIC Switch`

**Dependencies**
- ALSA UCM2 parser (`Syntax 6` is declared in parent file).
- Mixer controls with exact names must exist in the kernel/codec driver topology.
- `${CardId}` substitution provided by UCM runtime.

**Integration role**
This is the device-level mic routing payload referenced by the parent use-case file (`Google-Eve-1.0.conf`), enabling/disabling DMIC paths when the `Mic` device is activated/deactivated in the HiFi profile.

**Risks / edge cases**
- Hardcoded `CapturePCM` device index `1` may break if card topology/device numbering differs.
- Fixed `CaptureChannels 4` can mismatch apps expecting mono/stereo.
- Any control-name drift in driver/topology causes sequence failure and nonfunctional capture.
- No explicit gain/mute safety here; relies on boot/default mixer state.

**Study notes**
- Verify with `amixer controls` and `amixer cget` that all four DMIC switch controls exist.
- Validate capture node and channel map via `arecord -D hw:<card>,1 -c4 ...`.
- Cross-check with board topology to confirm why both `Sto1` and `Sto2` ADC paths are enabled.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_rt5514/Google-Eve-1.0.conf`

**Purpose**
Top-level UCM2 profile entry for Google Eve 1.0 on Intel AVS + RT5514, declaring syntax, exposing the `HiFi` use case, and setting boot-time ADC capture gain.

**Important symbols / configuration**
- `Syntax 6`: UCM file format version.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/avs/avs_rt5514/Google-Eve-1.0-HiFi.conf"`
  - `Comment "Play HiFi quality Music"`
- `BootSequence`:
  - `ADC1 Capture Volume` set to `55`
  - `ADC2 Capture Volume` set to `55`

**Dependencies**
- Referenced include file must exist at the specified UCM path.
- Mixer controls `ADC1 Capture Volume` and `ADC2 Capture Volume` must be provided by the codec driver.
- UCM loader in user space (ALSA/PipeWire/PulseAudio stack) must apply boot/use-case sequences.

**Integration role**
Acts as the entry point for this machine profile: it wires in the HiFi device definitions and establishes initial ADC capture levels before device-specific enable sequences run.

**Risks / edge cases**
- Boot gain value `55` is hardware-specific; may be too low/high on variant boards, affecting SNR or clipping risk.
- `HiFi` comment emphasizes playback, but linked file includes mic capture; naming can obscure capture behavior during maintenance.
- Absolute include path must remain consistent with UCM install layout.

**Study notes**
- Confirm effective boot gain after profile load (`amixer cget`).
- Check whether additional use cases (e.g., voice call, low-power) exist elsewhere for this platform.
- Compare with sibling board configs to see if `55` is standardized or tuned per SKU.

