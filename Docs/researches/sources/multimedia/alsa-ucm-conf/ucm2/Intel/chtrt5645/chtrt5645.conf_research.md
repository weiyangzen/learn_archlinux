# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtrt5645/chtrt5645.conf

Source group: `group-022954-cf937aec0952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtrt5645/HiFi.conf`

**Purpose**
- Defines the `HiFi` UCM verb and device behavior for Intel Cherry Trail + RT5645 platforms.
- Adapts mic/speaker routing per machine model (`CardLongName`) and exposes playback/capture devices (Speaker, Headphones, Mic/Headset).

**Important symbols / configuration**
- `Define.MonoSpeaker`, `Define.AnalogMic`, `Define.DigitalMic` act as feature flags.
- Model-specific `If.cfg-*` blocks:
- `cfg-dmic1`: switches to `DigitalMic=DMIC1` for ASUS T100HAN/T101HA.
- `cfg-dmic2`: switches to `DigitalMic=DMIC2` for specific Lenovo/Medion/EF20EA devices.
- `cfg-mspk`: enables mono-speaker mixing for GPD/Teclast models.
- `SectionVerb`:
- sets `TQ "HiFi"`;
- includes codec enable/disable sequences;
- applies base mixer controls (`Stereo1 ADC1 Mux`, `I2S2 Func Switch`, input boosts);
- conditionally includes BYT-CR platform sequences if a control exists (`media0_in Gain 0 Switch`).
- Playback devices:
- `Speaker` (`PlaybackPriority 100`) conflicts with `Headphones`.
- `Headphones` (`PlaybackPriority 200`, `JackControl "Headphone Jack"`) conflicts with `Speaker`.
- Capture devices:
- Optional analog mic include when `AnalogMic` is enabled.
- Optional internal digital `Mic` section when `DigitalMic` is enabled, with DMIC1/DMIC2 mux selection.
- `Headset` mic (`CapturePriority 200`, `JackControl "Headset Mic Jack"`) always defined here.

**Dependencies**
- External sequence/includes:
- `/codecs/rt5645/*` (`EnableSeq`, `DisableSeq`, speaker/headphone/mic-specific confs).
- `/platforms/bytcr/PlatformEnableSeq.conf` and `PlatformDisableSeq.conf`.
- Runtime vars/controls from UCM engine: `${CardLongName}`, `${CardId}`, control-existence checks.

**Integration role**
- This is the main per-usecase routing/policy file referenced by `chtrt5645.conf`.
- Bridges generic card definition to codec/platform-specific mixer programming and per-device priorities/jack behavior.

**Risks / fragility**
- Heavy reliance on regex matches of `CardLongName`; mismatched OEM strings can silently select wrong mic path.
- Mixer control names are exact-string dependent; kernel/driver control renames break sequences.
- Hardcoded gain choices (`IN1 Boost 3`, `IN2 Boost 8`) are heuristic and may cause loudness/noise issues on variants.
- Conditional BYT platform include depends on a single probe control; false negatives/positives can alter routing.

**Study notes**
- To debug capture issues, first check resolved `Define.*` values and which `If.cfg-*` branch matched.
- Verify whether `Mic` section exists at runtime (`DigitalMic` non-empty) and whether DMIC mux chooses expected channel.
- Compare `ConflictingDevice`, priorities, and jack controls when auto-switch behavior looks wrong.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtrt5645/chtrt5645.conf`

**Purpose**
- Top-level UCM card file for this Intel SoC audio device profile.
- Declares syntax level and maps use case `HiFi` to its implementation file.

**Important symbols / configuration**
- `Syntax 4` indicates UCM syntax version requirement.
- `SectionUseCase."HiFi"` points to `/Intel/chtrt5645/HiFi.conf` with comment `Default`.
- Global includes:
- `/lib/card-init.conf`
- `/lib/ctl-remap.conf`
- `/codecs/rt5645/init.conf`

**Dependencies**
- Depends on standard UCM library includes and RT5645 codec init file.
- Delegates nearly all functional routing logic to `HiFi.conf`.

**Integration role**
- Entry point that binds this card profile into ALSA UCM and ensures init/remap/codec init run before use-case device logic.

**Risks / fragility**
- If include paths are missing or moved, profile initialization fails early.
- `HiFi` is the only declared use case here; no fallback/alternate scenario is defined in this file.

**Study notes**
- Start tracing from this file to confirm the selected use case and include load order.
- For behavior changes, edit `HiFi.conf` or included codec/platform sequence files rather than this wrapper unless adding new use cases.

