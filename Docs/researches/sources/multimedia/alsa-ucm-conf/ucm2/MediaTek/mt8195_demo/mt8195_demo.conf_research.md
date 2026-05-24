# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195_demo/mt8195_demo.conf

Source group: `group-022968-b6d5b558fdbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195_demo/HiFi.conf`

- **Purpose:** Defines the `HiFi` use-case behavior for mt8195_demo: global enable/disable mixer routing plus logical UCM devices for playback/capture endpoints.
- **Important symbols/configuration:**
  - `SectionVerb` with mirrored `EnableSequence` / `DisableSequence`.
  - Route gates via `cset` controls: `HDMI_OUT_MUX`, `DPTX_OUT_MUX`, and many `Oxxx Ixxx Switch` links toggled on/off.
  - Device map:
    - `SectionDevice."HDMI"` → `PlaybackPCM "hw:${CardId},5"` (priority 250).
    - `SectionDevice."Headphones"` → PCM `0`, 2ch, volume control `Headset Volume` (priority 300).
    - `SectionDevice."Mic1"` → capture PCM `10`, mono, `PGA1 Volume` (priority 300).
    - `Line1` capture PCM `11` (2ch), `Line2` playback PCM `6` (8ch), `Mic2` capture PCM `14` (8ch).
- **Dependencies:** ALSA UCM2 parser, kernel driver exposing these exact mixer control names, and PCM device numbering matching `hw:${CardId},N`.
- **Integration role:** This is the per-usecase endpoint/routing definition loaded by the card-level UCM file; priorities influence endpoint selection by policy managers (e.g., higher-priority headphones/mic vs others).
- **Risks:**
  - Highly brittle control naming (`Oxxx Ixxx Switch` opaque topology IDs).
  - Hardcoded PCM indices can break with driver/card profile changes.
  - Enable/disable symmetry must stay consistent; drift can leave stale routes/power use.
- **Study notes:** The large switch list likely represents FE↔BE DAI link activation requirements; useful to cross-check with machine driver DAPM graph and `amixer contents`.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195_demo/mt8195_demo.conf`

- **Purpose:** Top-level UCM card profile for mt8195_demo; declares syntax version, registers `HiFi` use case, and applies boot-time mixer initialization.
- **Important symbols/configuration:**
  - `Syntax 2`.
  - `SectionUseCase."HiFi"` includes `/MediaTek/mt8195_demo/HiFi.conf`.
  - `BootSequence` initializes gains/muxes (`Headset Volume`, `Lineout Volume`, `HP Mux`, `LOL Mux`, `MISO*_MUX`, `ADC_L_Mux`, `PGA_L_Mux`), then pre-enables HDMI/DP and many `Oxxx Ixxx Switch` links.
  - Inline comment explains why: driver uses PCM FE/BE routing and needs BE linkage before userspace audio server startup.
- **Dependencies:** Depends on included `HiFi.conf`, ALSA control namespace provided by mt8195 driver, and userspace startup order (boot sequence before PA/PipeWire usage).
- **Integration role:** Entry point file for the card; ensures baseline routing state exists so higher-level audio policy/services can open PCM devices successfully.
- **Risks:**
  - Boot-time forced routing may mask real endpoint demand and increase always-on paths.
  - If control names or mux enums change, boot init can silently fail and block audio startup.
  - Duplicated switch enables here and in `HiFi` verb can create maintenance drift.
- **Study notes:** Review whether all pre-enabled links are still required with current audio stack; candidate cleanup is minimizing BootSequence to only mandatory preconditions.

