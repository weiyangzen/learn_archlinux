# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/bdw-rt5677/bdw-rt5677.conf

Source group: `group-022943-e5ed36107c82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bdw-rt5677/HiFi.conf`

**Purpose**
- Defines the `HiFi` UCM verb for Intel Broadwell + RT5677, including default playback/capture routing and per-device toggles (`Speaker`, `Headphones`, `Mic`, `Headset`).
- Encodes the mixer state transitions `alsaucm` applies when enabling/disabling devices.

**Important symbols / configuration**
- `LibraryConfig.remap.Config`: remaps `IN1 Boost`/`IN2 Boost` control names to `... Capture Volume` variants for control compatibility.
- `SectionVerb.EnableSequence`: large baseline init sequence.
- Key playback routing controls:
  - `PDM1 L/R Mux`, `DAC12 SRC Mux`, `Stereo DAC MIXL/MIXR ... Switch`, `DAC1 Mux`.
  - Default path enables speaker (`Speaker Switch on`) and disables headphone path (`OUT1/OUT2 Playback Switch off`, `Headphone Switch off`).
- Key capture routing controls:
  - DMIC path setup (`Stereo1 DMIC Mux`, `Stereo1 ADC2 Mux`, `Remote DMICs Switch`, mono VAD chain controls).
  - `IF1 ADC1 Swap Mux L/R` default and capture gain controls (`ADC1 Capture Volume`, `STO1 ADC Boost Volume`, `Mono ADC Boost Volume`).
- Device sections:
  - `Speaker` and `Headphones` are mutually exclusive (`ConflictingDevice`).
  - `Mic` and `Headset` are mutually exclusive.
  - `Headphones` has jack behavior: `JackControl "Headphone Jack"` and `JackHWMute "Speaker"`.
  - `Headset` uses `JackControl "Mic Jack"` and switches capture from DMIC to headset mic.

**Dependencies**
- ALSA UCM2 runtime (`alsaucm`) and card ID substitution (`hw:${CardId}`).
- Kernel/ASoC machine driver exposing exact control names used in `cset`.
- Jack detection controls (`Headphone Jack`, `Mic Jack`) must exist for jack-driven behavior.

**Integration role**
- This is the functional policy file for the card’s `HiFi` use case; higher-level policy/desktop audio selects devices, and UCM applies these sequences to ALSA controls.
- Coordinates both normal audio I/O and voice/VAD-related DMIC/mono ADC settings in one verb.

**Risks**
- Highly brittle to mixer-control renames or codec topology changes; a single missing control can break verb/device activation.
- Complex switch choreography (especially `Stereo DAC MIX*` cross-routing and ADC source toggles) can cause channel swap/regression if partially applied.
- Gain defaults (`DAC* Volume 175`, capture boosts) may not be safe for all hardware revisions/noise environments.

**Study notes**
- Verify runtime state with `amixer -c <card> contents` before/after enabling each UCM device.
- Test transitions specifically:
  - `Speaker -> Headphones -> Speaker`
  - `Mic -> Headset -> Mic`
- Confirm jack controls fire as expected and that `JackHWMute "Speaker"` actually mutes speaker on headphone insertion.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bdw-rt5677/bdw-rt5677.conf`

**Purpose**
- Card-level UCM entrypoint for `bdw-rt5677`; declares syntax version and maps use cases to files.

**Important symbols / configuration**
- `Syntax 4`: requires UCM syntax v4 parser behavior.
- `SectionUseCase."HiFi"` points to `/Intel/bdw-rt5677/HiFi.conf` with comment `"Default"`.
- Includes shared library snippets:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`

**Dependencies**
- UCM loader resolving include paths and use-case file path.
- Shared include files must be present in the expected UCM lib location.

**Integration role**
- Minimal dispatcher/config root for this card profile; delegates all real routing logic to `HiFi.conf` and shared include infrastructure.

**Risks**
- If include files are missing or incompatible with syntax v4 expectations, card initialization/remap behavior may fail before device-specific logic runs.
- Only one use case (`HiFi`) is declared; no alternate scenario support is defined here.

**Study notes**
- Treat this file as the composition layer; most debugging belongs in `HiFi.conf` and shared include files.
- If load fails early, validate include resolution and syntax compatibility first.

