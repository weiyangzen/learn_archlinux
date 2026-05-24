# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195-sof/mt6359-rt1019-rt5682/init.conf

Source group: `group-022967-001e18f407f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195-sof/mt6359-rt1019-rt5682/HiFi.conf`
- **Purpose:** Defines the `HiFi` use-case verb and per-device enable/disable control sequences for playback/capture endpoints on this MT8195+MT6359+RT1019+RT5682 topology.
- **Important symbols/configuration:**
  - `SectionVerb` sets `Value.TQ "HiFi"` and runs `disdevall ""` to reset device state before use-case activation.
  - Playback devices:
    - `Speaker`: toggles `Ext Spk Switch`, uses `PlaybackPCM "hw:${CardId},16"`, priority `100`.
    - `Headphones`: toggles `Headphone Switch`, optional extra HP controls via `If.is_rt5682i_hp` + `ControlExists("HPOL Playback Switch")`, uses PCM `17`, priority `200`, `JackControl "Headphone Jack"`.
  - Capture devices:
    - `Headset`: enables RT5682 capture path controls and uses `CapturePCM ...19`, priority `200`, `JackControl "Headset Mic Jack"`.
    - `Mic` (internal): toggles `MTKAIF_DMIC`, uses `CapturePCM ...18`, priority `100`.
- **Dependencies:** ALSA UCM2 parser (`Syntax 4` from top-level file), matching kcontrol names exposed by kernel codecs/machine driver, `${CardId}` substitution from UCM runtime.
- **Integration role:** Main operational routing/policy layer used by the card’s `HiFi` use case; complements `init.conf` boot-time mixer setup.
- **Risks:** Hard dependency on exact control names; missing/renamed controls can break endpoint activation. Priority values (`Headphones`/`Headset` at `200`) influence auto-selection behavior and may cause unexpected default device choice if jack events are noisy.
- **Study notes:** The `If.is_rt5682i_hp` guard is a portability pattern for codec variants; compare with other MediaTek UCM profiles to see how optional HP paths are conditionally enabled.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195-sof/mt6359-rt1019-rt5682/init.conf`
- **Purpose:** Applies codec/mixer boot-time defaults specific to RT1019 + RT5682(i/s) so runtime use cases start from a known-good graph.
- **Important symbols/configuration:**
  - Conditional block `If.is_rt5682i` with `ControlExists` check on `DAC L Mux`; when true, sets `DAC L/R Mux` to `IF1`.
  - Global `BootSequence` sets DAC/ADC mixer switches, ADC mux assignments, channel swap (`IF1 01 ADC Swap Mux 2`), and disables unwanted loop/mix paths (`DAC1 MIX* Stereo ADC Switch 0`, `Stereo1 ADC MIX* ADC2 Switch 0`).
- **Dependencies:** Requires all referenced kcontrols to exist on the loaded codec driver; invoked via top-level include chain.
- **Integration role:** Early hardware state initialization before `HiFi.conf` per-device toggles; reduces runtime sequence complexity and avoids stale mixer state.
- **Risks:** Potential syntax/typo risk in snippet: `Control "name='DAC L Mux"` appears quote-truncated; if present in real file, condition parsing may fail. Fixed-value mux/switch assumptions may not fit all board revisions.
- **Study notes:** This file encodes board bring-up policy; useful to map each control to RT5682 datasheet signal paths when debugging no-audio/no-capture issues.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195-sof/mt6359-rt1019-rt5682/sof-mt8195-mt6359-rt1019-rt5682.conf`
- **Purpose:** Card-level UCM entrypoint for this sound card; declares syntax level, use-case mapping, and includes shared/init fragments.
- **Important symbols/configuration:**
  - `Syntax 4` selects UCM grammar/features.
  - `SectionUseCase."HiFi"` maps to `HiFi.conf`.
  - Includes:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/MediaTek/mt8195-sof/init.conf` (shared MT8195 SOF init)
    - board-specific `/MediaTek/mt8195-sof/mt6359-rt1019-rt5682/init.conf`
- **Dependencies:** Include file availability in installed `alsa-ucm-conf` tree; correct card name matching by ALSA to load this profile.
- **Integration role:** Composition root tying common library init/remap and board-specific sequencing into a single loadable UCM profile.
- **Risks:** Broken include paths or packaging mismatches will prevent full profile load. Behavior depends on both shared and board-specific init ordering.
- **Study notes:** This file is best read as the dependency graph root; trace includes in order to understand final control state before/after use-case activation.

