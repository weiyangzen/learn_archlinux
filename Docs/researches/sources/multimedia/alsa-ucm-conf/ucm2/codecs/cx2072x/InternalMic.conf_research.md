# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/cx2072x/InternalMic.conf

Source group: `group-023074-b9570a8f153d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [DisableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/cx2072x/DisableSeq.conf)
- Purpose: Global teardown sequence for cx2072x UCM; turns off I2S-side DAC/ADC routing.
- Important symbols/config: `DisableSequence` with `cset` controls for `I2S DAC1L/R Switch` and `I2S ADC1L/R Switch` set to `off`.
- Dependencies: ALSA UCM parser and kernel-exposed mixer controls with exact names.
- Integration role: Likely used by higher-level verb/device shutdown to leave codec in a quiet/safe baseline.
- Risks: Control-name mismatch causes partial disable; missing one side (`L`/`R`) can leave channel asymmetry or unintended power use.
- Study notes: This file only handles digital path gating, not endpoint switches (`Headphone`, `Ext Spk`, mic ports).

### [EnableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/cx2072x/EnableSeq.conf)
- Purpose: Global bring-up baseline; first mutes endpoint devices, then enables I2S ADC/DAC paths.
- Important symbols/config: `EnableSequence`; explicit `off` for `Ext Spk`, `Headphone`, `Headset Mic`, `Int Mic`, then `on` for `I2S DAC1L/R` and `I2S ADC1L/R`.
- Dependencies: Same ALSA control naming contract; assumes endpoint device files will re-enable needed analog paths later.
- Integration role: Establishes deterministic startup state before per-device `EnableSequence` runs.
- Risks: If per-device sequence is skipped/fails, audio path may be logically enabled at I2S but silent at endpoint.
- Study notes: Sequence order suggests anti-pop/anti-leak policy (disable endpoints first).

### [HeadPhones.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/cx2072x/HeadPhones.conf)
- Purpose: Defines playback device profile for headphone output.
- Important symbols/config: `SectionDevice."Headphones"`, conflict with `"Speaker"`, enables `Headphone Switch` + `PortA Out En Switch`; `PlaybackPriority 200`; `PlaybackPCM "hw:${CardId}"`; `JackControl "Headphone Jack"`.
- Dependencies: Requires jack detection control named `Headphone Jack` and output port control `PortA Out En Switch`.
- Integration role: Preferred playback route over speakers due to higher priority and explicit conflict.
- Risks: Jack control absence may break auto-switch behavior; conflict rules rely on UCM policy engine honoring priorities/conflicts.
- Study notes: Priority design implies “headphones win” when both are candidate playback endpoints.

### [HeadsetMic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/cx2072x/HeadsetMic.conf)
- Purpose: Capture profile for external headset microphone.
- Important symbols/config: `SectionDevice."Headset"`; conflicts with `"Mic"`; enables `Headset Mic Switch`; sets `ADC1 Mux` to `PortD Switch`; enables `PortD In En Switch`; `CapturePriority 200`; `JackControl "Headset Mic Jack"`.
- Dependencies: Functional ADC mux control and valid `PortD` analog input path.
- Integration role: High-priority external mic route with explicit mux selection to avoid ambiguous capture source.
- Risks: If `ADC1 Mux` value differs across hardware revisions, capture can fail silently or use wrong source.
- Study notes: Mux-setting step is the key differentiator versus simple on/off toggles.

### [InternalMic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/cx2072x/InternalMic.conf)
- Purpose: Capture profile for built-in microphone.
- Important symbols/config: `SectionDevice."Mic"`; conflicts with `"Headset"`; enables `Int Mic Switch`; sets `ADC1 Mux` to `PortC Switch`; enables `PortC In En Switch`; `CapturePriority 100`.
- Dependencies: Internal path on `PortC` and same ADC mux mechanism as headset mic.
- Integration role: Fallback/default mic when headset mic is unavailable, reflected by lower priority.
- Risks: Incorrect mux/port mapping can cause low level, noise, or selecting disconnected input.
- Study notes: No `JackControl` here, consistent with always-present internal mic behavior.

### [Speaker.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/cx2072x/Speaker.conf)
- Purpose: Playback profile for built-in speakers.
- Important symbols/config: `SectionDevice."Speaker"`; conflicts with `"Headphones"`; enables `Ext Spk Switch` + `PortG Out En Switch`; `PlaybackPriority 100`; `PlaybackPCM "hw:${CardId}"`.
- Dependencies: Speaker amplifier/path controls (`Ext Spk`, `PortG`) must exist and be correctly wired.
- Integration role: Default/secondary playback endpoint, superseded by headphones when available.
- Risks: Misconfigured port enable can produce no sound or route to wrong analog output.
- Study notes: Combined with `Headphones` priority, this encodes standard jack-preferred playback policy.

**Cross-file synthesis**
- Purpose pattern: `EnableSeq`/`DisableSeq` handle global digital routing; device files handle analog endpoint selection and policy.
- Key integration contract: Exact ALSA control names, valid mux values, and consistent conflict/priority semantics are critical.
- Main risk surface: Driver control-name drift or board-variant routing differences can break UCM behavior without syntax errors.

