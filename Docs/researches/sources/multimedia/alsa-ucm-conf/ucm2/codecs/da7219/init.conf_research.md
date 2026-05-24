# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/da7219/init.conf

Source group: `group-023076-d3c9049d1c93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/da7219/init.conf`

### Purpose
Defines DA7219 codec boot-time ALSA UCM mixer initialization (`BootSequence`) to establish safe/default playback and capture routing, gain levels, and switch states.

### Important symbols / configuration
- `BootSequence [ ... ]`: Ordered list of `cset` control writes run at init.
- Playback path setup:
  - Enables digital playback path:  
    - `Playback Digital Volume = 111`
    - `Playback Digital Switch = 1`
  - Routes DAC outputs from digital audio interface:
    - `Out DACL Mux = DAIL`
    - `Out DACR Mux = DAIR`
  - Enables output filter/mixer switches:
    - `Mixer Out FilterL/R ... Switch = 1`
    - `ST Mixer Out FilterL/R ... Switch = 1`
- Jack/mic default state:
  - `Headphone Jack Switch = off`
  - `Headset Mic Switch = off`
- Capture path setup:
  - `Mic Volume = 5`
  - `Capture Digital Volume = 111`
  - `Capture Digital Switch = 1`
  - `Mixin Volume = 10`, `Mixin Switch = 1`
  - `Mixer In Mic Switch = 1`
  - ADC feed/routing:
    - `Out DAIL Mux = ADC`
    - `Out DAIR Mux = ADC`
- Transition behavior:
  - `Gain Ramp Rate = 1` (controls gain-change slew/ramp behavior).

### Dependencies
- ALSA UCM2 framework parsing/executing `BootSequence`.
- DA7219 kernel driver exposing exact control names used in `cset`.
- `alsactl`/control API compatibility with string values like `on/off`, mux labels (`DAIL`, `DAIR`, `ADC`).

### Integration role
Acts as codec-level baseline init in `ucm2/codecs/da7219`, likely consumed by higher-level card/profile UCM configs so they can assume known mixer state before enabling specific use cases (speaker, headset, capture scenarios).

### Risks
- Control-name fragility: any driver/control rename breaks init silently or partially.
- Fixed gain defaults (`111`, `10`, `5`) may be hardware/platform dependent; could cause low SNR or clipping on some boards.
- Defaulting jack/mic switches to `off` may require later use-case files to explicitly re-enable, or audio appears “dead.”
- Conflicting route intent: playback set to DAI while later mux to ADC on `Out DAI*` controls suggests dependence on control semantics/order; misunderstanding can cause wrong loopback/capture behavior.

### Study notes
- Verify DA7219 control map in kernel docs/driver to confirm meaning/range of `111`, `10`, `5`.
- Trace which UCM use-case files override these defaults and in what order.
- Check whether `Out DAIL/DAIR Mux` controls are playback-output or digital-interface source selectors (naming is easy to misread).
- If debugging audio bring-up, replay `BootSequence` stepwise with `amixer cset` and inspect control state diffs.

