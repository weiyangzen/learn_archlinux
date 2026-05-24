# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8390-evk/mt8390-evk.conf

Source group: `group-022974-162f1b621ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8390-evk/HiFi.conf`

- **Purpose**
  - Defines the `HiFi` use-case device map for mt8390-evk: playback/capture endpoints, routing `cset` actions, jack binding, and device priorities.

- **Important symbols / configuration**
  - Conditional blocks:
    - `If.HDMI` creates `SectionDevice."HDMI1"` only if control `HDMI Jack` exists.
    - `If.DP` creates `SectionDevice."HDMI2"` only if control `DP Jack` exists.
  - Output devices:
    - `Speaker` (`LOL Mux` route), `Headphones` (`HP Mux`, `JackControl "Headphone Jack"`), HDMI/DP (`*_OUT_MUX`).
  - Input devices:
    - `Headset` mic (`PGA_L_Mux AIN1`, jack-bound), `Mic1` (`PGA_L_Mux AIN0`), `Mic2` digital, `Line1/3` inputs.
  - Priorities drive endpoint preference:
    - Playback: Headphones 500 > Speaker 400 > HDMI/DP 300 > Line2 200 > Line4 100.
    - Capture: Headset 500 > Mic1 400 > Mic2 300 > Line1 200 > Line3 100.
  - Shared variables from parent config:
    - `PlaybackPCM "hw:${CardId},${var:PlayDevN}"`, `CapturePCM "hw:${CardId},${var:CapDevN}"`, `CaptureChannels "${var:CapChanN}"`.

- **Dependencies**
  - ALSA UCM2 parser (`Syntax 4` inherited from include chain).
  - Kernel-exposed mixer controls/jack controls with exact names (`HP Mux`, `LOL Mux`, `PGA_L_Mux`, `HDMI Jack`, `DP Jack`, etc.).
  - ALSA PCM device numbering consistency (e.g., `hw:${CardId},5`, `14`, `11`, `6`).

- **Integration role**
  - Core use-case payload referenced by `init.conf` via `SectionUseCase."HiFi"`.
  - Provides runtime enable/disable sequencing and endpoint metadata consumed by ALSA use-case selection tools.

- **Risks**
  - Hard-coded control names and PCM indices are brittle across kernel/driver changes.
  - `Speaker`/`Headphones` and `Headset`/`Mic1` conflicts are explicitly handled, but missing disable sequences on some capture routes may leave stale mux state.
  - HDMI/DP share playback PCM `hw:${CardId},5`; simultaneous expectations may not hold.

- **Study notes**
  - Verify actual card controls with `amixer controls` and PCM nodes with `aplay -l` / `arecord -l`.
  - Check how UCM resolves equal priorities (`HDMI1` and `HDMI2` both 300).
  - Confirm whether capture path should also define explicit `DisableSequence` for symmetry.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8390-evk/init.conf`

- **Purpose**
  - Declares UCM syntax/use-case binding and a board boot-time mixer initialization sequence.

- **Important symbols / configuration**
  - `Syntax 4`.
  - `SectionUseCase."HiFi"` points to `/MediaTek/mt8390-evk/HiFi.conf`.
  - `BootSequence` sets:
    - Default mux/routing (`HP Mux`, `LOL Mux`, `PGA_L_Mux`, HDMI/DP mux state).
    - Clock sources for ETDM IN/OUT paths.
    - Initial gain levels (`Lineout Volume`, `Headset Volume`, `PGA1 Volume`).
    - Large switch matrix (`Oxxx Ixxx Switch on`) enabling many internal routes.

- **Dependencies**
  - Requires all listed controls to exist and accept provided enum/string values (`Connect`, `Disconnect`, `a1sys_a2sys`, `on`).
  - Depends on successful inclusion of HiFi use-case file.

- **Integration role**
  - Board-level baseline state before/while use-cases activate.
  - Acts as glue between generic UCM flow and mt8390-specific control graph.

- **Risks**
  - Long static `BootSequence` is sensitive to driver control renames and topology changes.
  - Forced-on matrix switches may increase unintended path coupling/noise if hardware revisions differ.
  - Default volumes are fixed constants; may be unsafe or too low/high for some deployments.

- **Study notes**
  - Map each `Oxxx Ixxx` switch to the SoC audio interconnect docs to understand intended signal graph.
  - Validate boot defaults against power/noise targets and jack auto-routing behavior.
  - Compare `HDMI_OUT_MUX Connect` boot default with runtime toggling (`1/0`) in `HiFi.conf` for consistency.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8390-evk/mt8390-evk.conf`

- **Purpose**
  - Top-level card profile entrypoint: defines reusable variables and includes initialization/use-case definitions.

- **Important symbols / configuration**
  - `Syntax 4`.
  - `Define` block:
    - `PlayDevN "0"`
    - `CapDevN "10"`
    - `CapChanN "1"`
  - `Include.init.File "/MediaTek/mt8390-evk/init.conf"`.

- **Dependencies**
  - Relies on include path correctness and UCM directory layout.
  - Variable values must match actual PCM device/channel capabilities.

- **Integration role**
  - Provides parameterization used by `HiFi.conf` (`var:PlayDevN`, `var:CapDevN`, `var:CapChanN`).
  - Entry profile likely selected by card name matching in ALSA UCM lookup.

- **Risks**
  - If PCM numbering changes, many routes silently break because variables are central defaults.
  - `CapChanN` fixed to mono (`1`), while some capture devices are configured as stereo elsewhere (e.g., `Mic2`, `Line1`, `Line3`); behavior depends on selected section.

- **Study notes**
  - Confirm card-name-to-profile resolution in the parent UCM tree.
  - Reconcile mono default capture with actual intended use (voice vs stereo recording).
  - Consider documenting why `CapDevN=10` is the primary analog capture node.

