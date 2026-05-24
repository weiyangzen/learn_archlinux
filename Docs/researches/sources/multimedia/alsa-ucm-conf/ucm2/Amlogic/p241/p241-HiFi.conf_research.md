# Research: sources/multimedia/alsa-ucm-conf/ucm2/Amlogic/p241/p241-HiFi.conf

Source group: `group-022925-e7d0dbf07e0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Amlogic/p241/p241-HiFi.conf`

- **Purpose**: Defines the `HiFi` use-case device-level behavior for Amlogic p241 outputs, with two playback endpoints: analog line-out (`Line`) and HDMI (`HDMI`).
- **Important symbols/configuration**:
  - `SectionDevice."Line"`:
    - `EnableSequence` routes ACODEC source to `I2S`, enables AIU ACODEC output switch, then enables `ACODEC Playback Switch`.
    - `DisableSequence` reverses those controls and sets source to `DISABLED`.
    - `Value` sets `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId},0"`, stereo (`PlaybackChannels 2`), and mixer/volume control names (`ACODEC Playback Volume`, `ACODEC`).
  - `SectionDevice."HDMI"`:
    - `EnableSequence` sets `AIU HDMI CTRL SRC` to `I2S`; disable sets it to `DISABLED`.
    - `Value` sets higher `PlaybackPriority 200` and same PCM device (`hw:${CardId},0`).
- **Dependencies**:
  - ALSA UCM2 syntax (`SectionDevice`, sequences, `Value` keys).
  - ALSA controls exposed by the kernel ASoC driver for this board (`AIU ...`, `ACODEC ...` controls must exist exactly).
  - `${CardId}` substitution from UCM runtime context.
- **Integration role**:
  - Provides per-device activation/deactivation logic consumed by the parent use case (`p241.conf` -> `SectionUseCase."HiFi"`).
  - Priority values influence endpoint selection when multiple playback devices are available (HDMI preferred over Line due to `200 > 100`).
- **Risks**:
  - Control-name drift in kernel/driver updates will break sequence application.
  - Both endpoints target `hw:${CardId},0`; behavior relies on mixer routing controls rather than distinct PCM nodes.
  - Sequence ordering matters; incorrect order can produce silent output or pops.
- **Study notes**:
  - Compare these control names against `amixer controls` on real hardware.
  - Verify whether HDMI and analog can be active simultaneously or are mutually routed through the same backend.
  - Check whether priority policy matches intended default output selection in user-space policy managers.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/Amlogic/p241/p241.conf`

- **Purpose**: Top-level UCM profile for p241 (Amlogic s805x reference design), declaring `HiFi` use case and board initialization/default control states.
- **Important symbols/configuration**:
  - `Syntax 3`: UCM syntax version requirement.
  - `SectionUseCase."HiFi"` references `/Amlogic/p241/p241-HiFi.conf`.
  - `FixedBootSequence`: `AIU SPDIF SRC SEL` forced to `SPDIF` at fixed boot stage.
  - `BootSequence`: initializes codec path and behavior:
    - lane select (`AIU ACODEC I2S Lane Select 0`)
    - stereo mode
    - default playback volume (`80%`)
    - ramp settings (`Fast`, ramp switches on)
    - left/right DAC channel mapping.
  - `SectionDefaults`: disables playback/routing switches and sets ACODEC/HDMI sources to `DISABLED`.
- **Dependencies**:
  - Depends on included `p241-HiFi.conf` for actual endpoint device definitions.
  - Requires matching ALSA controls in the p241 audio driver stack.
- **Integration role**:
  - Acts as the entry profile loaded by ALSA UCM for this card.
  - Ensures deterministic startup state and safe defaults before any use-case/device activation.
  - Connects global boot/default policy with per-device runtime routing from the HiFi file.
- **Risks**:
  - Potential policy tension: `FixedBootSequence` sets SPDIF source while defaults disable ACODEC/HDMI sources; understanding order/precedence is important.
  - Hardcoded `80%` boot volume may be too high/low depending on downstream gain staging.
  - Ramp and DAC mapping assumptions may not fit all p241-derived boards.
- **Study notes**:
  - Confirm runtime ordering: `FixedBootSequence` vs `BootSequence` vs `SectionDefaults`.
  - Validate audible behavior (pop suppression, channel correctness) with current kernel.
  - Check if board variants need overrides rather than sharing this exact profile.

