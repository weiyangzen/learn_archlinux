# Research: sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp5x/acp5x.conf

Source group: `group-022922-ee6dc1b05959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp5x/HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp5x/HiFi.conf)

- Purpose: Defines the `HiFi` UCM use-case behavior for ACP5x devices, including global verb init and per-endpoint playback/capture device routing.
- Important symbols/configuration:
  - `Macro.apcmremap.CtlRemapMonoToStereoVolSw` and `Macro.dpcmremap...` create stereo-facing controls from L/R mono controls for analog and digital PCM paths.
  - `SectionVerb.EnableSequence` sets baseline DSP/capture state (`ADC Phase Switch`, `BIQ Coefficients`, PCM sources to `DSP`).
  - `SectionDevice."Headphones"` and `SectionDevice."Speaker"` are mutually exclusive via `ConflictingDevice`; they use different PCMs (`hw:${CardId},0` vs `hw:${CardId},1`) and mixer/master elements.
  - `SectionDevice."Mic"` and `SectionDevice."Headset"` are mutually exclusive capture endpoints with priorities (`200` vs `300`) and jack-aware headset mic control.
- Dependencies:
  - ALSA UCM runtime with expected control names (`cset` targets must exist).
  - `${CardId}` expansion from UCM context.
  - Prior inclusion of ctl remap/card-init support files in parent config.
- Integration role: This is the concrete use-case file selected by `acp5x.conf` for supported hardware; policy daemons (PipeWire/PulseAudio via ALSA UCM) consume these sections to expose/profile audio endpoints.
- Risks:
  - Hard-coded control names and magic BIQ coefficients are fragile across kernel/topology/control-name changes.
  - Fixed PCM device indices (`0`, `1`) can break if driver PCM enumeration changes.
  - Conflicting-device policy assumes strict one-output/one-input mode; concurrent paths are intentionally blocked.
- Study notes:
  - Verify control existence and values with `amixer -c <card> controls` / `contents`.
  - Compare against `HiFi-upstream.conf` for OLED/driver-variant differences.
  - Treat BIQ coefficient block as board tuning data; document provenance if you find vendor tuning docs.

## FILE: [sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp5x/acp5x.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp5x/acp5x.conf)

- Purpose: Top-level ACP5x card selector and bootstrap config; gates which `HiFi` file is active based on hardware identity and control availability.
- Important symbols/configuration:
  - `Syntax 6` sets UCM syntax level.
  - `DefineMacro.CtlRemapMonoToStereoVolSw` provides generic ctl-remap mapping (`LibraryConfig.remap.Config`) from mono L/R controls to one stereo control surface.
  - `If.jupiter` and `If.galileo` check DMI `product_name` (`Jupiter` / `Galileo`) and only then expose `SectionUseCase."HiFi"`.
  - `If.galileo` has `If.upstream` with `ControlExists` on `Left Analog PCM Volume` to choose `HiFi-upstream.conf` vs `HiFi.conf`.
  - `BootSequence` applies startup gain defaults (playback, analog/digital PCM, mic, PGA).
  - Includes shared libs: `/lib/card-init.conf` and `/lib/ctl-remap.conf`.
- Dependencies:
  - Sysfs DMI path `${sys:devices/virtual/dmi/id/product_name}`.
  - ALSA controls referenced in `BootSequence`.
  - Presence of referenced use-case files and included library config files.
- Integration role: Entry point for UCM profile activation on Steam Deck-family hardware; determines which per-use-case file and control schema are used before runtime endpoint switching.
- Risks:
  - Hardware gating is strict; unmatched `product_name` yields no configured use-case here.
  - `ControlExists` heuristic may mis-detect on renamed controls, selecting wrong `HiFi` variant.
  - Boot-time volume defaults are policy-heavy and may conflict with distro/user audio policy expectations.
- Study notes:
  - Confirm DMI product string on target machines (`cat /sys/devices/virtual/dmi/id/product_name`).
  - Track why `Digital Playback Volume` is set twice in `BootSequence` (intentional final level vs legacy artifact).
  - Map macro usage call-sites in selected `HiFi*` files to ensure remap behavior is actually consumed.

