# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/broxton-rt298/broxton-rt298.conf

Source group: `group-023147-8985a52da781`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/broxton-rt298/broxton-rt298.conf`

**Purpose**
- Top-level ALSA UCM2 profile entry for Intel Broxton + RT298 in I2S mode.
- Declares one use case (`HiFi`) and sets baseline mixer/routing state via `SectionDefaults`.

**Important symbols / configuration**
- `Syntax 3`: requires UCM syntax version 3 parsing.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/broxton-rt298/HiFi.conf"` delegates detailed HiFi behavior to that file.
  - `Comment` documents intended use (play/record music).
- `SectionDefaults`:
  - Large set of `cset` mixer writes initializes jack/speaker/mic/DAC/ADC mux and gain states.
  - Includes codec/media routing matrix controls like:
    - `codec0_out mo media0_in mi Switch 1`
    - `media0_out mo codec0_in mi Switch 1`
    - `media0_out mo dmic01_hifi_in mi Switch 1`
  - Several output-path switches start disabled (`HPO L/R Switch 0`, `Speaker Playback Switch 0,0`), indicating conservative default signal enable.

**Dependencies**
- ALSA UCM2 loader and parser (`Syntax 3` support).
- Matching kernel/ASoC control names; every `cset "name='...'"` must exist on target card.
- Referenced include file: `/Intel/broxton-rt298/HiFi.conf`.

**Integration role**
- Acts as entry profile under `ucm2/conf.d/...` for this hardware family.
- Provides global initial state before/alongside use-case-specific sequences in `HiFi.conf`.

**Risks**
- Control-name drift across kernel/firmware variants can break profile application.
- Default route/switch assumptions may mute expected outputs or expose wrong capture path on non-matching board wiring.
- Hardcoded volumes/mux selections may not be safe for all Broxton-RT298 device derivatives.

**Study notes**
- Cross-read `HiFi.conf` to map how defaults are overridden during enable/disable transitions.
- Verify which controls are mandatory vs optional on actual hardware (`amixer controls`).
- Validate runtime behavior with `alsaucm` use-case switching and confirm expected playback/capture routes.

