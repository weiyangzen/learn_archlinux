# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8395-evk/mt8395-evk.conf

Source group: `group-022977-7573092d3762`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8395-evk/HiFi.conf`

- **Purpose**: Defines HiFi use-case devices for the `mt8395-evk` card, including playback (speaker/headphones/HDMI/DP/line out) and capture (headset mic/analog mic/digital mic/PCM inputs), plus per-device enable/disable mixer routes.
- **Important symbols/config**:
  - `If.HDMI` and `If.DP` gate device creation on `ControlExists` (`HDMI Jack`, `DP Jack`).
  - `SectionDevice` entries map logical endpoints to PCM nodes like `hw:${CardId},0/2/5/7/8/14/15`.
  - `EnableSequence` / `DisableSequence` use `cset` to drive muxes and switches (`HDMI_OUT_MUX`, `DPTX_OUT_MUX`, `PGA_L_Mux`, `MISO1_MUX`, etc.).
  - `ConflictingDevice` enforces exclusivity (`Speaker` vs `Headphones`, `Headset` vs `Mic1`).
  - `PlaybackPriority` / `CapturePriority` define endpoint preference order; `JackControl` ties routing to jack-detect controls.
- **Dependencies**: Relies on ALSA UCM2 parser semantics, kernel-exposed ALSA kcontrols with exact names, and PCM device numbering matching the board driver.
- **Integration role**: This is the main per-use-case routing file referenced by `mt8395-evk.conf` (`SectionUseCase."HiFi"`). It provides runtime endpoint policy after global boot mixer init.
- **Risks**:
  - Hardcoded kcontrol names and PCM indices are brittle across kernel/codec driver changes.
  - Shared capture PCM (`hw:${CardId},15`) for `Headset` and `Mic1` depends on mux correctness; route mistakes can produce silent/wrong-source capture.
  - Conditional HDMI/DP devices only appear if jack controls exist; UI/device lists may vary by platform build.
- **Study notes**:
  - Check whether `CaptureChannels 3` for `Headset`/`Mic1` is intentional for this DSP/AFE path.
  - Compare `EnableSequence` values (`1`/`0`) with boot defaults (`Connect`/`Disconnect`) for the same mux controls to confirm accepted enum/value forms.

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8395-evk/mt8395-evk.conf`

- **Purpose**: Top-level UCM profile file that declares syntax version, registers the `HiFi` use case, and applies board-wide boot-time mixer initialization.
- **Important symbols/config**:
  - `Syntax 4` selects UCM syntax level.
  - `SectionUseCase."HiFi"` points to `/MediaTek/mt8395-evk/HiFi.conf`.
  - `BootSequence` sets initial muxes, volumes, input selections, and many matrix-like switch controls (`Oxxx Ixxx Switch`).
- **Dependencies**: Requires all referenced mixer controls to exist and accept the provided values (`Audio Playback`, `Open`, `UL1_CH1`, `Connect`, `Disconnect`, numeric volumes, `on`).
- **Integration role**: Acts as profile entrypoint; initializes safe/default routing state before per-device enable/disable actions from `HiFi.conf`.
- **Risks**:
  - Very large `BootSequence` means high sensitivity to control renames/removals.
  - Default-enabling many `Oxxx Ixxx` switches may increase unintended signal paths/noise if hardware topology differs.
  - Fixed gain defaults (`Lineout Volume 10`, `Headset Volume 2`, `PGAx Volume 4`) may not be optimal for all board revisions.
- **Study notes**:
  - Validate boot defaults against `HiFi.conf` device transitions to ensure no contradictory routes linger.
  - Audit whether every `BootSequence` control is strictly required at boot versus better scoped to device-specific sequences.

