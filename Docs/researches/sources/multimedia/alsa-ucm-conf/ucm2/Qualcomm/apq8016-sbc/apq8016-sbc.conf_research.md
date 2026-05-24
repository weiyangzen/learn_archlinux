# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/apq8016-sbc/apq8016-sbc.conf

Source group: `group-022990-21729f3d2f62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/apq8016-sbc/HDMI.conf`

- **Purpose**
  - Defines a minimal UCM2 verb/device profile for HDMI playback on Qualcomm DB410c (`apq8016-sbc`).
  - Exposes one verb (`HiFi`) and one output device (`HDMI`).

- **Important symbols / configuration**
  - `SectionVerb` → `TQ "HiFi"`: ties this file to the HiFi-quality intent label.
  - `SectionDevice."HDMI"`:
    - `PlaybackPriority 200`
    - `PlaybackPCM "hw:${CardId}"` (uses runtime ALSA card ID substitution).

- **Dependencies**
  - ALSA UCM2 parser (`Syntax 3` is declared in top-level file, not here).
  - ALSA control/PCM availability for the selected `${CardId}`.
  - Loaded by `apq8016-sbc.conf` via `SectionUseCase."HDMI"`.

- **Integration role**
  - Serves as the HDMI-specific use case endpoint in the board-level UCM graph.
  - Likely chosen when user/policy selects HDMI output profile.

- **Risks / gotchas**
  - No `EnableSequence`/`DisableSequence`: assumes HDMI path is already routable by driver defaults.
  - `PlaybackPCM "hw:${CardId}"` (no subdevice index) may be fragile if card exposes multiple PCM nodes and default node is not HDMI.

- **Study notes**
  - Compare with other Qualcomm UCM HDMI profiles to confirm whether missing route controls are intentional.
  - Validate runtime with `alsaucm` profile switch + `aplay -D` on target hardware.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/apq8016-sbc/HiFi.conf`

- **Purpose**
  - Main analog audio routing profile for DB410c HiFi use case: speaker/headphones/earpiece playback and multiple capture sources.

- **Important symbols / configuration**
  - **Playback devices**
    - `Speaker` (`PlaybackPriority 200`, PCM `hw:${CardId},1`)
      - Conflicts with `Headphones`, `Earpiece`.
      - Enables `SPK DAC Switch`, routes `RX3 MIX1 INP1`, sets `RX3 Digital Volume 128` (commented as 0 dB).
    - `Headphones` (`PlaybackPriority 300`, same PCM)
      - Conflicts with `Speaker`, `Earpiece`.
      - Sets RX mixes, `RDAC2 MUX`, enables `HPHL/HPHR`, sets `RX1/RX2 Digital Volume 128`.
    - `Earpiece` (`PlaybackPriority 100`, same PCM), conflict declarations only (no sequences).
  - **Capture devices** (all use `CapturePCM "hw:${CardId},2"`)
    - `Handset` (`CapturePriority 400`): ADC2/AMIC path with explicit `ADC2 MUX INP2`.
    - `Mic1` (`300`): ADC1/AMIC path.
    - `Mic2` (`200`): ADC2/AMIC path + `ADC2 MUX INP2`.
    - `Mic3` (`100`): DMIC path (`DEC1 MUX DMIC1`, `CIC1 MUX DMIC`).

- **Dependencies**
  - Strong dependency on exact ALSA kcontrol names (`cset "name='...'"`); these must exist in machine driver.
  - UCM conflict arbitration and priority resolution.
  - PCM device numbering assumptions: playback on `,1`, capture on `,2`.

- **Integration role**
  - Implements the concrete signal routing and gain programming behind top-level `HiFi` use case.
  - Provides policy hints (priorities/conflicts) for selecting active endpoint combinations.

- **Risks / gotchas**
  - Control-name drift in kernel/codec driver will break profile activation.
  - Several disable paths reset volumes to `0`; abrupt mute/unmute behavior is possible.
  - `Earpiece` lacks explicit enable/disable sequence; behavior depends on external defaults or missing config.
  - Shared `DEC1` resource across mics implies potential contention if policy allows rapid source switching.

- **Study notes**
  - Map each kcontrol to codec/SoC DAPM routes for maintainability.
  - Confirm whether priorities align with intended UX (e.g., headphones preferred over speaker).
  - Test conflict enforcement by toggling devices via `alsaucm` and observing mixer state transitions.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/apq8016-sbc/apq8016-sbc.conf`

- **Purpose**
  - Board-level UCM entry point that declares syntax version and available use cases.

- **Important symbols / configuration**
  - `Syntax 3`: UCM syntax level requirement.
  - `SectionUseCase."HiFi"` → `File "/Qualcomm/apq8016-sbc/HiFi.conf"`.
  - `SectionUseCase."HDMI"` → `File "/Qualcomm/apq8016-sbc/HDMI.conf"`.

- **Dependencies**
  - Correct file layout under UCM root (`/Qualcomm/apq8016-sbc/...`).
  - ALSA UCM loader selecting this card/profile.

- **Integration role**
  - Dispatch/manifest file: binds human-facing use case names to detailed per-use-case configs.
  - Defines the two primary audio modes for this board: analog HiFi and HDMI output.

- **Risks / gotchas**
  - If referenced file paths move or are renamed, entire profile discovery fails.
  - No fallback/default use case logic here; behavior depends on UCM consumer policy.

- **Study notes**
  - Verify package install paths match absolute UCM include paths used here.
  - Cross-check with other board configs for optional `SectionDefaults`/boot-time behavior patterns.

