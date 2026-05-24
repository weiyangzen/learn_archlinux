# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8550/HDK/SM8550-HDK.conf

Source group: `group-023007-53aa94b93a51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8550/HDK/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM verb and device-level routing/control policy for SM8550 HDK playback/capture endpoints (speaker, headphones, top/headset/bottom mics).

**Important symbols / configuration**
- `SectionVerb.EnableSequence` primes core DMA/audio paths:
  - RX/TX mixer links for `MultiMedia1/2/3` to codec DMA endpoints.
- `Include.wsae.File` adds external default speaker-amp enable sequence.
- `Value.TQ "HiFi"` labels this verb as high-fidelity use case.

Per-device blocks:
- `SectionDevice."Speaker"`
  - 2-channel playback, `PlaybackPCM "hw:${CardId},1"`, mixer `default:${CardId}`.
  - Priority `100`.
  - Includes separate enable/disable sequences for LPASS WSA macro and WSA884x speaker path.
- `SectionDevice."Headphones"`
  - Playback on `hw:${CardId},0`, higher priority `200`.
  - Mixer element `HP Digital`, jack-aware behavior:
    - `JackControl "Headphone Jack"`
    - `JackHWMute "Speaker"` (auto-mute speaker on HP insert).
- `SectionDevice."Mic1"` (Top mic)
  - Capture `hw:${CardId},2`, `CaptureMixerElem "ADC1"`, priority `200`.
  - Notes route via TX SWR input 0.
- `SectionDevice."Mic2"` (Headset mic)
  - Capture `hw:${CardId},2`, `CaptureMixerElem "ADC2"`, priority `150`.
  - `JackControl "Mic Jack"` and mutes `Top`/`Bottom` on jack use.
- `SectionDevice."Mic3"` (Bottom mic)
  - Capture `hw:${CardId},2`, priority `100`.
  - Comment says ADC4 route, but `CaptureMixerElem` is set to `ADC1` (potential inconsistency).

**Dependencies**
- Heavy include-based composition from codec/macro snippets:
  - `/codecs/wsa884x/...`
  - `/codecs/wcd938x/...`
  - `/codecs/qcom-lpass/{wsa-macro,rx-macro,tx-macro}/...`
- Relies on `${CardId}` substitution and ALSA control names existing in kernel codec drivers.

**Integration role**
- Acts as the concrete use-case implementation referenced by card-level `SM8550-HDK.conf`.
- Encodes endpoint policy (priorities, PCM devices, jack muting) that UCM consumers (PulseAudio/PipeWire/ALSA UCM clients) use for profile selection and route setup.

**Risks**
- Route/control name drift in kernel/codec drivers will break `cset` or mixer element lookup.
- Include file path mismatch or missing codec snippets causes partial/nonfunctional routes.
- `Mic3` comment vs `CaptureMixerElem` mismatch may indicate copy/paste bug or board-specific quirk needing validation.

**Study notes**
- Verify actual DAPM/controls with `amixer -c <card> controls` and route behavior with jack insertion tests.
- Cross-check `Mic3` against board schematic and upstream commits for intended ADC mapping.
- Understand priority semantics in UCM2: higher values can win competing route selection.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8550/HDK/SM8550-HDK.conf`

**Purpose**
Top-level UCM profile entry for the SM8550 HDK card: declares syntax, use-case mapping, boot-time control defaults, and global init includes.

**Important symbols / configuration**
- `Syntax 4`: uses UCM syntax version 4.
- `SectionUseCase."HiFi"` points to `/Qualcomm/sm8550/HDK/HiFi.conf`.
- `BootSequence` sets baseline analog gains/volumes:
  - speaker PA left/right, headphone left/right, ADC1/2/4 volumes.
- Init includes:
  - generic libs: `/lib/card-init.conf`, `/lib/ctl-remap.conf`
  - codec/macro init chains for WSA884x, WCD938x, and LPASS WSA/RX macros.

**Dependencies**
- Depends on `HiFi.conf` for actual route/device definitions.
- Depends on included init files for card bring-up and control remapping.
- Assumes listed control names (`SpkrLeft PA Volume`, `ADC4 Volume`, etc.) exist and are writable.

**Integration role**
- Entry point loaded by ALSA UCM for this board/card.
- Establishes startup gain defaults before runtime use-case/device activation.
- Bridges generic UCM library init + Qualcomm codec-specific init + use-case file.

**Risks**
- Hardcoded gain defaults may be too loud/quiet across hardware revisions.
- Missing/renamed controls cause boot sequence errors and inconsistent audio state.
- Relative initialization order across includes may matter; changes can introduce subtle bring-up regressions.

**Study notes**
- Validate safe gain defaults against distortion/noise and regulatory acoustic limits.
- Confirm include execution order and idempotency of init snippets.
- When debugging startup issues, inspect `alsaucm` logs and replay boot `cset` commands manually.

