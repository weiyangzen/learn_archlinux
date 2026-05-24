# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_max98927/Google-Eve-1.0.conf

Source group: `group-023140-8b896cfe2bef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_max98927/Google-Eve-1.0.conf`

- **Purpose**
  - UCM2 machine profile entry for a Google Eve variant using `avs_max98927`.
  - Declares one use case (`HiFi`) and an initial `BootSequence` of mixer control writes.

- **Important symbols / configuration**
  - `Syntax 6`: parsed with UCM syntax version 6 rules.
  - `SectionUseCase."HiFi"`:
    - Includes `File "/Intel/avs/avs_max98927/Google-Eve-1.0-HiFi.conf"`.
    - Comment indicates music playback intent.
  - `BootSequence` sets left/right channel routing and amp parameters:
    - DAI mux (`Left/Right DAI Sel Mux`)
    - Analog speaker volume (`3`)
    - Digital volume (`60`)
    - Speaker switches (`on`)
    - Boost voltage (`0`)
    - Current limit (`7`)

- **Dependencies**
  - ALSA UCM2 loader and parser.
  - Intel AVS + MAX98927 control interface exposing these exact `cset` control names.
  - The referenced include file must exist and define the rest of the HiFi path.

- **Integration role**
  - Acts as board-specific top-level policy in `conf.d`, delegating detailed use-case graph to the included `...-HiFi.conf`.
  - `BootSequence` provides power-on safe/default amplifier state before normal use-case operations.

- **Risks**
  - Any missing/renamed kcontrol breaks initialization.
  - Hardcoded gain/current values can cause distortion, clipping, thermal, or loudness imbalance if hardware tuning differs.
  - Left/right symmetry assumes identical channel wiring.

- **Study notes**
  - Compare with its paired `Google-Eve-1.0-HiFi.conf` to understand full playback path.
  - Validate what numeric `Current Limit 7` maps to on this codec/driver implementation.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_max98927/HP-Soraka-1.0.conf`

- **Purpose**
  - UCM2 machine profile entry for HP Soraka variant on `avs_max98927`.
  - Exposes `HiFi` use case and applies board-specific boot mixer defaults.

- **Important symbols / configuration**
  - `Syntax 6`.
  - `SectionUseCase."HiFi"` includes:
    - `File "/Intel/avs/avs_max98927/HP-Soraka-1.0-HiFi.conf"`.
  - `BootSequence`:
    - DAI mux left/right selection.
    - Speaker volume set higher than Eve (`5`).
    - Digital volume lower than Eve (`56`).
    - Speaker switches enabled.
    - Current limit explicitly unit-formatted (`3.00A`) for both channels.
    - No boost-voltage controls present in this file.

- **Dependencies**
  - Same core dependencies: ALSA UCM2 + AVS/MAX98927 exposed kcontrols.
  - Relies on presence of `HP-Soraka-1.0-HiFi.conf`.

- **Integration role**
  - Board tuning layer for Soraka, likely adapting gain/current behavior to its speaker/power envelope.
  - Delegates detailed stream/device setup to the included HiFi config.

- **Risks**
  - Unit-form control values (`3.00A`) require exact driver-accepted format.
  - Per-board tuning drift: copying values across devices could underdrive or overstress speakers.
  - Omitted boost controls may be intentional or may leave defaults unmanaged, depending on driver defaults.

- **Study notes**
  - Contrast with Eve profile to identify hardware-dependent tuning strategy (volume/current/boost differences).
  - Verify if boost control absence is covered in included HiFi file or left to firmware defaults.

