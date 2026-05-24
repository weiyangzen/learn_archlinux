# Research: sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/SDP4430/VoiceCall.conf

Source group: `group-022989-2eecc86a9d9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/SDP4430/FMAnalog.conf`
- **Purpose:** Defines the `FM_Analog_Radio` capture path for SDP4430, focused on analog FM input via headset-related analog capture routing.
- **Important symbols/config:** `SectionVerb` toggles upstream mic/capture path (`AMIC_UL PDM Switch`, `MUX_UL00/01`, `Capture Volume`); `SectionDevice."Headset"` sets `Analog Left/Right Capture Route=2`, preamp gain, and `CapturePCM "hw:${CardId}"`.
- **Dependencies:** ALSA UCM parser, valid mixer control names on the `abe-twl6040` card, runtime substitution of `${CardId}`.
- **Integration role:** Included by top-level `SDP4430.conf` as `SectionUseCase."FM_Analog_Radio"`.
- **Risks:** Hard-coded mux/volume values are board-profile specific; if control names or enum meanings differ across kernel/codec revisions, this use case can fail silently or route wrong source.
- **Study notes:** Compare route value `2` here vs route `0` in `Record.conf` to understand source selection differences (likely distinct analog input pins).

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/SDP4430/HiFi.conf`
- **Purpose:** Main high-fidelity playback use case for SDP4430.
- **Important symbols/config:** Enables multimedia downlink chain (`DL1 Mixer Multimedia`, `DL1 PDM Switch`, `DL1 Media Playback Volume`, `SDT DL Volume`) plus headset playback switches/volume. Device block also configures headset and sets `PlaybackPCM "hw:${CardId}"`.
- **Dependencies:** Same ALSA control-name dependency; expected PCM mapping for default playback device.
- **Integration role:** Referenced by `SectionUseCase."HiFi"` in `SDP4430.conf`.
- **Risks:** Headset controls are configured both in `SectionVerb` and `SectionDevice."Headset"`; duplication can be harmless but increases drift risk if one block is edited later.
- **Study notes:** Commented optional `Value` section shows intended tuning/PCM override pattern for UCM extensions.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/SDP4430/HiFiLP.conf`
- **Purpose:** Low-power HiFi playback variant.
- **Important symbols/config:** Verb enables the same DL1 multimedia chain as `HiFi.conf`; sets `Value { TQ "Music" }`. Device routes headset playback but uses `PlaybackPCM "hw:${CardId},6"`.
- **Dependencies:** Requires PCM device `,6` to exist and represent low-power path on this platform.
- **Integration role:** Mapped as `SectionUseCase."HiFi_Low_Power"` in `SDP4430.conf`.
- **Risks:** If PCM index 6 is absent or repurposed, low-power playback selection breaks even though mixer controls succeed.
- **Study notes:** Key distinction from `HiFi.conf` is PCM endpoint choice and explicit TQ declaration in active `Value`.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/SDP4430/Record.conf`
- **Purpose:** General recording use case (non-call capture).
- **Important symbols/config:** Verb enables analog mic uplink path (`AMIC_UL PDM Switch`, `MUX_UL00/01`, `Capture Volume`) and sets `TQ "Music"`. Headset device sets analog capture routes to `0`, preamp gain, `CapturePCM "hw:${CardId}"`.
- **Dependencies:** Correct mux enum values and analog route values on TWL6040 controls.
- **Integration role:** Used by `SectionUseCase."Record"` in `SDP4430.conf`.
- **Risks:** Capture gain constants (`Capture Volume 4`, preamp `2`) may clip/noise depending on connected mic sensitivity.
- **Study notes:** Contrast with `FMAnalog.conf` route value `2`; this file likely targets a different physical capture source despite similar uplink mixer setup.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/SDP4430/SDP4430.conf`
- **Purpose:** Top-level UCM profile index for SDP4430; binds use-case names to per-use-case config files.
- **Important symbols/config:** `SectionUseCase` entries for `Record`, `HiFi`, `HiFi_Low_Power`, `Voice`, `Voice_Low_Power`, `Voice_Call`, `Voice_Call_IP`, `FM_Analog_Radio`.
- **Dependencies:** File paths under `/OMAP/abe-twl6040/SDP4430/` must resolve; referenced conf files must parse.
- **Integration role:** Entry point selected by ALSA UCM for this card; determines exposed scenario names to policy/audio frameworks.
- **Risks:** `Voice_Low_Power` points to `Voice.conf` (not a dedicated LP file), so name may imply behavior not actually distinct; same for `Voice_Call` and `Voice_Call_IP` both mapping to one file.
- **Study notes:** This file is the scenario catalog; behavioral details live entirely in referenced files.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/SDP4430/Voice.conf`
- **Purpose:** Voice-quality playback profile (non-call playback scenario).
- **Important symbols/config:** Uses `DL1 Mixer Voice` path with sidetone playback enabled, `DL1 Voice Playback Volume`, `SDT DL Volume`, and `TQ "Voice"`. Headset device plays via `PlaybackPCM "hw:${CardId},2"`.
- **Dependencies:** Availability of PCM subdevice `,2` for voice path and matching mixer controls.
- **Integration role:** Referenced by both `Voice` and `Voice_Low_Power` use cases in top-level config.
- **Risks:** If `,2` is unavailable or routed differently on variant kernels, voice scenario may fail or use unintended backend.
- **Study notes:** Despite “low power” use-case name upstream, this file has no explicit LP-specific toggles.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/OMAP/abe-twl6040/SDP4430/VoiceCall.conf`
- **Purpose:** Full-duplex voice-call profile combining capture and playback.
- **Important symbols/config:** Verb enables uplink (`AMIC_UL PDM`, `MUX_VX0/1`, `Capture Volume`, `Capture Mixer Voice Capture`) and downlink voice path (`DL1 Mixer Voice`, `DL1 PDM Switch`, `DL1 Voice Playback Volume`, `SDT DL Volume`), plus sidetone capture/playback; `TQ "Voice"`. Headset device enables both analog capture routing and headset playback; both `CapturePCM` and `PlaybackPCM` point to `hw:${CardId},2`.
- **Dependencies:** Correct VX mux enums, duplex PCM `,2`, and all listed controls present on card.
- **Integration role:** Shared by `Voice_Call` and `Voice_Call_IP` use cases in `SDP4430.conf`.
- **Risks:** `DisableSequence` appears inconsistent: `DL1 Voice Playback Volume` is reset twice while `Capture Mixer Voice Capture` is not explicitly reset, suggesting potential residual mixer state after teardown.
- **Study notes:** This is the most stateful file; teardown correctness is critical because call profiles touch both UL and DL chains simultaneously.

