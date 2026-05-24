# Research: sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/Pandaboard/Pandaboard.conf

Source group: `group-022988-1fd0c5db2364`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/Pandaboard/FMAnalog.conf`
- Purpose: Defines an FM analog radio capture use case for PandaBoard, with a `Headset` capture device path.
- Important symbols/config: `SectionVerb` sets uplink routing (`MUX_UL00=9`, `MUX_UL01=10`), enables `AMIC_UL PDM Switch`, and sets `Capture Volume=4`; `SectionDevice."Headset"` sets analog capture routes to `2` and preamp gain `2`; `TQ "Music"`.
- Dependencies: ALSA UCM parser; mixer controls must exist in the OMAP/ABE + TWL6040 kernel driver (`cset name='...'` exact-string dependency); `hw:${CardId}` PCM exposure.
- Integration role: Referenced by `Pandaboard.conf` as `FM_Analog_Radio`.
- Risks: Uses `AMIC_UL PDM Switch`, which is commented as removed in other file(s), so this profile may fail on newer kernels.
- Study notes: Compare `Analog * Capture Route` value `2` here vs `0` in `Record.conf` to understand FM input mux differences.

### `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/Pandaboard/HiFi.conf`
- Purpose: Main high-fidelity playback profile.
- Important symbols/config: Enables DL1 multimedia path (`DL1 Mixer Multimedia`, `DL1 PDM Switch`), sidetone playback, `DL1 Media Playback Volume 90,90`, `SDT DL Volume 120`; headset playback enabled both at verb and device level; `PlaybackPCM "hw:${CardId}"`; `TQ "Music"`.
- Dependencies: Same strict mixer-control-name dependency; PCM device index defaults to base node (`hw:${CardId}`).
- Integration role: Bound to use case `HiFi` in `Pandaboard.conf`.
- Risks: Headset controls are applied in both verb and device sections (redundant toggling); can be harmless but increases state-coupling and debugging complexity.
- Study notes: Commented `PlaybackVolume`/`PlaybackSwitch` hints that dynamic per-device UCM value controls were considered but not used.

### `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/Pandaboard/HiFiLP.conf`
- Purpose: Low-power variant of HiFi playback.
- Important symbols/config: Same core DL1 multimedia + sidetone + volume path as `HiFi.conf`; device sets `PlaybackPCM "hw:${CardId},6"` for LP endpoint.
- Dependencies: Requires PCM subdevice `,6` to exist and map to low-power path in platform audio topology.
- Integration role: Used by `HiFi_Low_Power` in `Pandaboard.conf`.
- Risks: If `hw:${CardId},6` is missing/renumbered, use case fails despite mixer setup being valid.
- Study notes: Good candidate for runtime comparison with HiFi (power/latency/quality tradeoff likely driven by PCM endpoint, not mixer values).

### `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/Pandaboard/Pandaboard.conf`
- Purpose: Top-level UCM card manifest mapping use-case names to per-profile files.
- Important symbols/config: `SectionUseCase` entries for `Record`, `HiFi`, `HiFi_Low_Power`, `Voice`, `Voice_Low_Power`, `Voice_Call`, `Voice_Call_IP`, `FM_Analog_Radio`.
- Dependencies: All referenced file paths must exist and remain consistent with UCM directory layout.
- Integration role: Entry point loaded for PandaBoard card; determines which verb files userspace can activate.
- Risks: `Voice_Low_Power` points to `Voice.conf` (no distinct LP tuning); `Voice_Call_IP` points to same file as `Voice_Call` (no separate IP-call path), so naming may overpromise specialization.
- Study notes: This file is the first place to inspect when a use case appears missing from `alsaucm list`.

### `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/Pandaboard/Record.conf`
- Purpose: Generic music-quality capture profile.
- Important symbols/config: Uplink mux settings (`MUX_UL00=9`, `MUX_UL01=10`), `Capture Volume=4`; `AMIC_UL PDM Switch` intentionally commented out with kernel-compat note; headset capture route set to `0`; `CapturePCM "hw:${CardId}"`; `TQ "Music"`.
- Dependencies: Mixer controls for UL mux and analog routes must exist; relies on kernels where AMIC PDM control may be removed.
- Integration role: Target of `Record` use case.
- Risks: Behavior may differ across kernel generations because AMIC switch is skipped; profile assumes mux-only path is sufficient.
- Study notes: Explicit compatibility comments make this file a reference baseline for modern-kernel-safe capture settings.

### `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/Pandaboard/Voice.conf`
- Purpose: Voice-quality playback profile (downlink-focused).
- Important symbols/config: Uses `DL1 Mixer Voice` and `DL1 Voice Playback Volume` instead of multimedia controls; keeps sidetone playback and DL1 PDM enabled; device PCM is `hw:${CardId},2`; `TQ "Voice"`.
- Dependencies: Requires voice-specific DL1 mixer controls and PCM `,2` endpoint.
- Integration role: Used for `Voice` and also reused by `Voice_Low_Power`.
- Risks: `Voice_Low_Power` reuse implies no explicit low-power differentiation.
- Study notes: Distinction from HiFi is mainly control namespace (`Voice` vs `Multimedia`) and PCM endpoint selection.

### `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/Pandaboard/VoiceCall.conf`
- Purpose: Full-duplex voice-call profile (simultaneous capture + playback).
- Important symbols/config: Enables capture chain (`AMIC_UL PDM Switch`, `Sidetone Mixer Capture`, `MUX_VX0/1`, `Capture Volume`, `Capture Mixer Voice Capture`) and playback chain (`DL1 Mixer Voice`, `DL1 PDM Switch`, `DL1 Voice Playback Volume`, headset outputs); both capture/playback PCM set to `hw:${CardId},2`; `TQ "Voice"`.
- Dependencies: Broadest control dependency set across all files; requires stable full-duplex voice endpoint on PCM `,2`.
- Integration role: Shared by `Voice_Call` and `Voice_Call_IP`.
- Risks: Disable sequence appears inconsistent: `DL1 Voice Playback Volume` is reset twice while `Capture Mixer Voice Capture` is not explicitly reset, suggesting a likely maintenance bug or omission.
- Study notes: Highest regression risk profile; prioritize this file when debugging call-path leaks, sidetone artifacts, or teardown-state issues.

