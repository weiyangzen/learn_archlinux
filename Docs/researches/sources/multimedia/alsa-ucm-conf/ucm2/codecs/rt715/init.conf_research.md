# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt715/init.conf

Source group: `group-023101-4145016df89f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt715/init.conf`

### Purpose
Defines RT715 codec initialization actions for ALSA UCM2: baseline boot-time mixer/control values, conditional enablement of capture paths, and optional mic LED linkage.

### Important symbols / configuration
- `BootSequence`:
  - Sets DMIC boosts:
    - `rt715 DMIC3 Boost = 2`
    - `rt715 DMIC4 Boost = 2`
  - Selects ADC mux routes:
    - `rt715 ADC 24 Mux = 3`
    - `rt715 ADC 25 Mux = 4`
- `If.adcxx`:
  - `Condition.Type ControlExists` on `rt715 ADC 07 Capture Switch`.
  - If present, applies `True.BootSequence`:
    - Enables `rt715 ADC 27 Capture Switch`
    - Enables `rt715 ADC 07 Capture Switch`
    - Sets `rt715 ADC 07 Capture Volume = 58`
- `If.capturesw`:
  - `Condition.Type ControlExists` on `rt715 Capture Switch`.
  - If present, calls UCM macro:
    - `SetLED { LED="mic" Action="attach" CtlId="rt715 Capture Switch" }`

### Dependencies
- ALSA UCM2 parser/execution model (`BootSequence`, `If.*`, `Condition`, `Macro` syntax).
- Kernel/SoC control exposure must match exact control names (`cset` targets).
- Availability of `SetLED` macro support in UCM environment/policy stack.

### Integration role
- Early codec bring-up fragment for RT715-specific controls.
- Bridges mixer state to user-visible behavior (mic LED attachment) when compatible control exists.
- Defensive compatibility via `ControlExists` checks to avoid hard failure across hardware/driver variants.

### Risks / caveats
- Hardcoded numeric values (`2`, `3`, `4`, `58`) assume correct gain/routing for all deployments; may be too aggressive or incorrect on some boards.
- Name coupling is strict; control renames in driver can silently skip conditional blocks.
- LED behavior is conditional and may be absent if `rt715 Capture Switch` is not exported.

### Study notes
- This file uses capability probing (`ControlExists`) rather than board IDs to branch behavior.
- Capture path readiness is split: unconditional DMIC/ADC mux baseline + conditional capture-switch/volume enable.
- Good candidate to cross-check against codec driver control map when debugging missing capture or mic LED sync.

