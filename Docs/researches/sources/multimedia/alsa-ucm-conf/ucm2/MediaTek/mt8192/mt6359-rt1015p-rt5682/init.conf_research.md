# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8192/mt6359-rt1015p-rt5682/init.conf

Source group: `group-022965-d6ce299fb4ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8192/mt6359-rt1015p-rt5682/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM verb and per-device enable/disable behavior for playback/capture endpoints on this MT8192+RT1015P/RT5682 card profile.

**Important symbols/config**
- `SectionVerb`:
  - `EnableSequence [ disdevall "" ]`: clears/disables previously active devices before use-case activation.
  - `Value { TQ "HiFi" }`: use-case label/quality tag.
- `SectionDevice."Speaker"`:
  - Toggle: `Speakers Switch`
  - PCM: `PlaybackPCM "hw:${CardId},0"`
  - `PlaybackPriority 100`
- `SectionDevice."Headphones"`:
  - Toggle: `Headphone Jack Switch`
  - PCM: `hw:${CardId},3`
  - `JackControl "Headphone Jack"`
  - `PlaybackMixerElem "DAC1"`
  - `PlaybackPriority 200`
- `SectionDevice."Mic"` (internal):
  - Toggle: `MTKAIF_DMIC Switch`
  - PCM: `CapturePCM "hw:${CardId},10"`
  - `CapturePriority 100`
- `SectionDevice."Headset"` (external mic):
  - Multi-control ADC/record mix path setup (`STO1 ADC`, `RECMIX1L CBJ`, `Stereo1 ADC MIX*`)
  - PCM: `CapturePCM "hw:${CardId},11"`
  - `JackControl "Headset Mic Jack"`
  - `CapturePriority 200`

**Dependencies**
- ALSA UCM2 parser (`Syntax 4` from top-level file).
- Kernel/ASoC controls with exact names used in `cset`.
- Runtime substitution of `${CardId}`.

**Integration role**
This is the operational routing policy for the `HiFi` use-case referenced by the card-level UCM file.

**Risks**
- Control-name fragility: any driver/control rename breaks sequences.
- Fixed PCM indices (`0/3/10/11`) assume stable DAI/PCM mapping.
- Priority choices may bias default route unexpectedly if multiple devices qualify.

**Study notes**
- Validate control existence via `amixer controls`.
- Confirm PCM-device mapping via `aplay -l` / `arecord -l`.
- Check jack event behavior for `Headphone Jack` and `Headset Mic Jack`.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8192/mt6359-rt1015p-rt5682/init.conf`

**Purpose**
Applies card boot-time mixer/routing setup (`BootSequence`) so speaker, headphone, internal mic, and headset mic signal paths are pre-wired.

**Important symbols/config**
- Speaker route:
  - `I2S3_CH1 DL1_CH1`, `I2S3_CH2 DL1_CH2`, `I2S3_HD_Mux`
- Headphone route:
  - `I2S9_CH1 DL3_CH1`, `I2S9_CH2 DL3_CH2`, `I2S9_HD_Mux`
- Internal mic route:
  - `UL1_CH1 ADDA_UL_CH1`, `UL1_CH2 ADDA_UL_CH2`, `UL_SRC_MUX DMIC`
- Headset mic route:
  - `UL2_CH1 I2S8_CH1`, `UL2_CH2 I2S8_CH2`, `I2S8_HD_Mux`
  - `Stereo1 ADC L1 Mux`, `Stereo1 ADC R1 Mux`
  - `CBJ Boost Volume 3`

**Dependencies**
- Same control-name dependency on MT8192/codec drivers.
- Included by top-level UCM through `Include.init.File "init.conf"`.

**Integration role**
Provides baseline mux/channel state before per-device `EnableSequence` in `HiFi.conf` toggles endpoint-specific switches.

**Risks**
- Hardcoded gain (`CBJ Boost Volume 3`) may trade off noise/headroom on some hardware revisions.
- Forcing `UL_SRC_MUX DMIC` may conflict if analog mic default is expected elsewhere.
- If boot sequence fails partially, later device enables may behave inconsistently.

**Study notes**
- Check whether boot sequence is one-time at profile load or re-run on reinit in your distro’s UCM manager path.
- Verify capture noise and clipping under headset mic with current boost value.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8192/mt6359-rt1015p-rt5682/mt8192_mt6359_rt1015p_rt5682.conf`

**Purpose**
Top-level UCM profile descriptor for this sound card; declares syntax, use-cases, and includes shared/init fragments.

**Important symbols/config**
- `Comment "MT8192 MT6359 RT1015P RT5682 sound card"`
- `Syntax 4`
- `SectionUseCase."HiFi"`:
  - `File "HiFi.conf"`
  - `Comment "Default"`
- Includes:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`
  - `Include.init.File "init.conf"`

**Dependencies**
- Local files: `HiFi.conf`, `init.conf`
- Global/shared UCM includes in `/lib/` path.

**Integration role**
Entry point loaded by ALSA UCM for this card profile; wires together shared initialization/remapping and the default `HiFi` behavior.

**Risks**
- Absolute include paths (`/lib/...`) are packaging/layout-sensitive across distros.
- Only one use-case (`HiFi`) is defined; no alternate low-power/voice modes here.

**Study notes**
- Confirm card-name-to-UCM directory matching in runtime (UCM lookup depends on card identification).
- If deployment differs, verify shared include file locations and compatibility with `Syntax 4`.

