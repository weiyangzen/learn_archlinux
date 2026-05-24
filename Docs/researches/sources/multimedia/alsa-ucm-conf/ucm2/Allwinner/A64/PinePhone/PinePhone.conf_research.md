# Research: sources/multimedia/alsa-ucm-conf/ucm2/Allwinner/A64/PinePhone/PinePhone.conf

Source group: `group-022923-9c997444f0c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Allwinner/A64/PinePhone/HiFi.conf`
- **Purpose:** Defines the `HiFi` verb behavior for PinePhone media playback/capture, with modem-facing AIF2 path disabled to keep normal local audio routing.
- **Important symbols/config:**
  - `SectionVerb/EnableSequence` turns off `AIF2 Digital DAC Playback Switch` and `AIF2 ADC Mixer ADC Capture Switch`.
  - Playback devices: `Speaker`, `Earpiece`, `Headphones` with per-device `EnableSequence`/`DisableSequence`, `PlaybackMixerElem`, `PlaybackPriority`, `PlaybackPCM`.
  - Capture devices: `Mic`, `Headset` with `ConflictingDevice`, `CapturePriority`, `CaptureVolume`, `CaptureSwitch`; headset adds `JackControl`.
  - Earpiece temporarily sets `AIF1 DA0 Stereo Playback Route` to `Mix Mono` and restores to `Stereo` on disable.
- **Dependencies:** ALSA UCM2 engine, control names exposed by the PinePhone codec/SoC driver, shared `${CardId}` PCM (`hw:${CardId},0`), jack detection controls.
- **Integration role:** Loaded by PinePhone top-level UCM as the “music/high-fidelity” use case; coexists with global boot/default mixer setup from `PinePhone.conf`.
- **Risks:** Control-name drift in kernel/codec drivers can break sequences; mono/stereo route toggling may conflict if multiple playback endpoints are active; priority values influence auto-selection and can cause surprising endpoint picks.
- **Study notes:** Compare with `VoiceCall.conf` to isolate telephony-specific deltas (AIF2 enable and priorities); verify actual active controls using `amixer` when debugging route issues.

### `sources/multimedia/alsa-ucm-conf/ucm2/Allwinner/A64/PinePhone/PinePhone.conf`
- **Purpose:** Top-level PinePhone UCM profile (`Syntax 2`) that registers use cases and sets card-wide boot/default routing and gain baselines.
- **Important symbols/config:**
  - `SectionUseCase."HiFi"` and `SectionUseCase."Voice Call"` map verbs to separate files.
  - `FixedBootSequence` establishes stable routing topology (AIF1/AIF2/AIF3 paths, DAC reversal, mono speaker route, earpiece/headphone sources).
  - `BootSequence` sets initial playback/capture gains (`AIF*`, `DAC`, endpoint volumes, mic boost).
  - `SectionDefaults` forces playback/capture switches off by default for safe idle state.
- **Dependencies:** Included verb files (`HiFi.conf`, `VoiceCall.conf`), ALSA control API (`cset`), PinePhone hardware topology assumptions (mono speaker, modem on AIF2).
- **Integration role:** Entry point UCM card profile; establishes invariant mixer state before per-verb/per-device sequences apply.
- **Risks:** Hardcoded volume levels may be too loud/quiet across hardware revisions; assumptions like mono route and AIF2 mapping are device-specific; ordering mistakes between fixed boot, boot, and per-verb enable can produce subtle route regressions.
- **Study notes:** Treat this file as policy baseline; troubleshoot by checking whether issue is baseline routing (`FixedBootSequence`) vs use-case behavior (verb files).

### `sources/multimedia/alsa-ucm-conf/ucm2/Allwinner/A64/PinePhone/VoiceCall.conf`
- **Purpose:** Defines `Voice Call` verb for telephony path, explicitly enabling modem PCM interface and narrowband call characteristics.
- **Important symbols/config:**
  - `SectionVerb/EnableSequence` enables `AIF2` playback/capture links and forces `AIF2 ADC Stereo Capture Route` to `Mix Mono`.
  - `SectionVerb/Value` sets `PlaybackRate 8000` (typical narrowband voice-call rate).
  - Device blocks mirror HiFi structure but priorities differ to favor call endpoints (notably `Earpiece` priority 500; mic 200).
  - Same capture conflict model: `Mic` vs `Headset`; headset/headphones include jack controls.
- **Dependencies:** Same ALSA control namespace as HiFi; modem audio path on AIF2 must exist and be functional.
- **Integration role:** Telephony-specific override layer used when call verb is selected; relies on global boot routing from `PinePhone.conf` then activates call path.
- **Risks:** Forcing 8 kHz playback can degrade non-call audio if verb misapplied; mono mix routing may affect perceived channel balance; device-priority differences from HiFi can change automatic endpoint selection behavior.
- **Study notes:** Key diff from HiFi is AIF2 activation + rate constraint + endpoint priority tuning; verify modem path toggles first when call audio fails.

