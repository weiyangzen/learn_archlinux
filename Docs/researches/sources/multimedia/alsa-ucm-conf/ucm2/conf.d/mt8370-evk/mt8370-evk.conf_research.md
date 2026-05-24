# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8370-evk/mt8370-evk.conf

Source group: `group-023170-161efa13b104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8370-evk/mt8370-evk.conf`

**Purpose**
- Top-level ALSA UCM2 machine profile for the MediaTek `mt8370-evk` board.
- Declares available use case(s) and applies board boot-time mixer/control defaults via `BootSequence`.

**Important symbols / configuration**
- `Syntax 4`: Uses UCM syntax version 4.
- `SectionUseCase."HiFi"`:
  - Maps the `HiFi` use case to `"/MediaTek/mt8370-evk/HiFi.conf"`.
  - User-facing comment: `"Play high quality music"`.
- `BootSequence`:
  - Applies many `cset` mixer/control writes at init.
  - Sets mux paths for headphone/lineout/capture (`HP Mux`, `LOL Mux`, `MISO*_MUX`, `ADC_L_Mux`, `PGA_L_Mux`).
  - Configures display/audio output routing (`HDMI_OUT_MUX Connect`, `DPTX_OUT_MUX Disconnect`).
  - Sets multiple ETDM clock sources to `a1sys_a2sys`.
  - Initializes gain levels (`Lineout Volume 10`, `Headset Volume 2`, `PGA1 Volume 4`).
  - Enables a large matrix of `Oxxx Iyyy Switch` routes, likely for internal interconnect paths.

**Dependencies**
- External include: `/MediaTek/mt8370-evk/HiFi.conf` must exist and be valid.
- Relies on kernel-exposed ALSA control names exactly matching all `cset` targets.
- Depends on UCM2 loader/parser supporting `Syntax 4`.

**Integration role**
- Acts as the board entrypoint in `ucm2/conf.d/...` so user-space audio policy (ALSA/PulseAudio/PipeWire through UCM) can discover and initialize this card profile.
- Boot controls establish a known baseline routing/clock state before use-case-specific operations.

**Risks / fragility**
- High coupling to exact control names; kernel driver renames will break init silently or partially.
- Hardcoded volumes and forced routing may be suboptimal for all hardware revisions or attached codecs.
- Large static switch matrix increases risk of unintended audio paths, noise, or power use if routes are broader than necessary.
- HDMI/DP TX selection is fixed (`HDMI connect`, `DPTX disconnect`), which may not match every deployment scenario.

**Study notes**
- Compare with `HiFi.conf` to see what is use-case dynamic vs always-on boot baseline.
- Validate each `Oxxx Iyyy` control against codec/AFE routing docs to understand intended graph.
- Check boot logs/UCM debug output for failed `cset` writes on kernel updates.
- Confirm whether ETDM clock source `a1sys_a2sys` is mandatory or a board-specific tuning choice.

