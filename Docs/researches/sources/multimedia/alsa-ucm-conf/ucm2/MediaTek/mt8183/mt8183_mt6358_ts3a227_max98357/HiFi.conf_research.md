# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8183/mt8183_mt6358_ts3a227_max98357/HiFi.conf

Source group: `group-022964-d783438d7195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8183/mt8183_mt6358_ts3a227_max98357/HiFi.conf`

- **Purpose**
  - Defines the `HiFi` use-case device behaviors (speaker, internal mic, optional headphones, optional headset mic) for this mt8183/mt6358 machine profile.
  - Encodes per-device routing via ALSA mixer control writes (`cset`) on enable/disable.

- **Important symbols / configuration**
  - `SectionDevice."Speaker"`:
    - `PlaybackPCM "hw:${CardId},0"`
    - Enables/disables `I2S3_CH1/CH2 <- DL1_CH1/CH2`.
  - `SectionDevice."Mic"` (internal):
    - `CapturePCM "hw:${CardId},5"`
    - Uses DMIC path: `MTKAIF_DMIC=1`, `Mic Type Mux=2`, `UL3_CH1/CH2 <- ADDA_UL_CH1/CH2`.
  - `If.krane` conditional:
    - Reads `${sys:firmware/devicetree/base/compatible}` and matches `google,krane`.
    - On `False` (not krane), exposes:
      - `SectionDevice."Headphones"`: routes ADDA DL channels to HP muxes.
      - `SectionDevice."Headset"`: capture path with `Mic Type Mux=1`, `PGA`/`ADC` muxing and gain.
  - Explicit comment states krane has no headphone jack.

- **Dependencies**
  - ALSA UCM2 parser/runtime.
  - Kernel ASoC driver must expose all referenced control names exactly.
  - Device-tree compatible string availability for the `If.krane` gate.
  - PCM node mapping (`hw:${CardId},0` playback, `hw:${CardId},5` capture) must match machine driver.

- **Integration role**
  - Consumed by the top-level card config as the `HiFi` behavior file.
  - UCM-aware audio stacks (e.g., PipeWire/Pulse/ALSA use-case manager clients) select these `SectionDevice` blocks to apply routes.

- **Risks**
  - Shared controls across devices (`UL3_CH1 ADDA_UL_CH1`, `Mic Type Mux`) can be clobbered if multiple captures are toggled without coordination.
  - Hard-coded PCM indices may break if card topology changes.
  - Conditional relies on substring match in DT compatible; unexpected compatible formatting could expose wrong jack devices.

- **Study notes**
  - Verify mixer graph with `amixer controls/contents` and test each enable/disable sequence for symmetry.
  - Headset capture appears mono-oriented (`UL3_CH1` only), while internal mic path enables CH1+CH2; confirm intended channel behavior.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8183/mt8183_mt6358_ts3a227_max98357/mt8183_mt6358_ts3a227_max98357.conf`

- **Purpose**
  - Top-level UCM profile entry for this sound card.
  - Declares syntax level and binds the default `HiFi` use case file.
  - Applies boot-time mixer initialization.

- **Important symbols / configuration**
  - `Syntax 6`.
  - `SectionUseCase."HiFi"` -> `File "HiFi.conf"`, `Comment "Default"`.
  - `BootSequence` presets:
    - Speaker path enabled (`I2S3_CH1/CH2 DL1_CH1/CH2 = 1`).
    - Headphone path mostly disabled but `Headphone Volume` initialized to `17`.
    - Internal mic path enabled (`MTKAIF_DMIC=1`, `Mic Type Mux=2`, UL3 CH1/CH2 on).
    - Headset mic path disabled (`PGA/ADC mux 0`, `PGA Volume 0`, `UL3_CH1 ... 0`).

- **Dependencies**
  - Depends on `HiFi.conf` in same directory.
  - Same dependency on kernel-exposed ALSA control names and valid card PCM/control topology.
  - UCM runtime honoring boot sequence at profile load.

- **Integration role**
  - Entry point selected for this machine name; anchors use-case resolution and initial hardware state before per-device toggles.
  - Provides a baseline that subsequent `SectionDevice` actions in `HiFi.conf` modify.

- **Risks**
  - Boot enables always-on speaker/internal-mic routes, which may affect power, privacy expectations, or startup pop/noise behavior.
  - Boot sequence sets and then later use-case toggles overlapping controls; order-dependent issues are possible.
  - If any listed control is absent/renamed in kernel updates, profile init may partially fail.

- **Study notes**
  - Validate boot-time side effects on real hardware (power draw, default capture availability, speaker activity).
  - Check whether enabling internal mic at boot is policy-intended or should be deferred until active capture use case.

