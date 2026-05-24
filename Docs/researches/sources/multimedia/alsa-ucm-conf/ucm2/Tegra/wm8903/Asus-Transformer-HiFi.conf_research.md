# Research: sources/multimedia/alsa-ucm-conf/ucm2/Tegra/wm8903/Asus-Transformer-HiFi.conf

Source group: `group-023024-efd6e2f92652`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/wm8903/Acer-A500-HiFi.conf`

**Purpose**
Defines the Acer A500 HiFi use-case behavior: default codec/machine-control setup (`SectionVerb`) plus runtime device routes for speaker, headphones, internal mic, and headset mic.

**Important symbols/configuration**
- `SectionVerb.EnableSequence` sets baseline WM8903 gains/routing and Tegra board switches (`Int Spk Switch`, `Int Mic Switch`).
- Playback devices:
  - `SectionDevice."Speaker"` toggles `Line Out` path.
  - `SectionDevice."Headphones"` toggles `Headphone` path and binds `JackControl "Headphone Jack"`.
- Capture devices:
  - `SectionDevice."Mic"` uses `IN1L/IN1R`, higher PGA gain, enables `DRC`.
  - `SectionDevice."Headset"` uses `IN2L/IN2R`, lower gain, disables `DRC`, binds `JackControl "Mic Jack"`.

**Dependencies**
- ALSA UCM2 engine and card variable expansion (`hw:${CardId}`).
- Kernel-exposed mixer controls for WM8903 + Tegra machine driver; exact `cset` names must match control names.

**Integration role**
Referenced by `Acer-A500.conf` as the `HiFi` use-case payload; this file carries almost all board-specific routing logic.

**Risks**
- Conflicting-device naming inconsistency:
  - `"Mic"` conflicts with `"HeadsetMic"` (not defined here).
  - `"Headset"` conflicts with `"InternalMic"` (not defined here).
  This may weaken mutual-exclusion logic in policy layers.
- No explicit `DisableSequence` blocks: settings may persist across transitions and rely on next enable path to clean up.

**Study notes**
- DRC tuning is explicitly part of internal mic path, suggesting board-specific voice conditioning.
- Speaker path is implemented via `Line Out` rather than `Speaker` mixer element, unlike some other WM8903 boards.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/wm8903/Acer-A500.conf`

**Purpose**
Top-level UCM profile entry for Acer A500; declares syntax version and maps the `HiFi` use case to its detailed file.

**Important symbols/configuration**
- `Syntax 4`
- `SectionUseCase."HiFi"` with:
  - `File "/Tegra/wm8903/Acer-A500-HiFi.conf"`
  - Comment string for policy/UI display.

**Dependencies**
- UCM parser supporting syntax v4.
- Correct relative path resolution to the HiFi include file.

**Integration role**
Acts as the board profile root consumed by ALSA use-case manager; delegates all route details to the included HiFi file.

**Risks**
- Single-use-case profile: no alternate verb/use-case (e.g., voice/call mode) defined here.

**Study notes**
- Minimal wrapper pattern; most behavior is intentionally centralized in `*-HiFi.conf`.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/wm8903/Asus-Transformer-HiFi.conf`

**Purpose**
Defines per-device playback/capture routing for ASUS Transformer boards using WM8903 under the HiFi use-case.

**Important symbols/configuration**
- Playback:
  - `Speaker` and `Headphones` are mutually exclusive.
  - Uses both codec control (`Speaker Switch`) and board switch (`Int Spk Switch`) for speaker path.
  - `PlaybackPriority`: speaker `200`, headphones `100`.
- Capture:
  - `Mic1` (internal): enables `Int Mic Switch`, sets `ADC Input DMIC`.
  - `Mic2` (external): enables jack path, sets `ADC Input ADC`, configures left-channel differential mic chain (`Left Input Mux`/`Inverting Mux`/`Mode Mux`/`PGA`).
  - `CapturePriority`: internal `200`, external `100`.
- Includes explicit `DisableSequence` for cleanup on route deactivation.

**Dependencies**
- WM8903 control set and Tegra machine controls (`Int Mic Switch`, `Mic Jack Switch`).
- Jack detection controls (`Headphone Jack`, `Mic Jack`) for policy-driven switching.

**Integration role**
Referenced by `Asus-Transformer.conf` `HiFi` section; supplies runtime endpoint behavior on top of boot defaults.

**Risks**
- External mic setup appears left-channel-centric; if hardware expects stereo or right-path config, capture behavior may be asymmetric by design.
- Priority choices favor internal mic/speaker over jack devices unless higher-level policy overrides.

**Study notes**
- Cleaner lifecycle handling than Acer profile due to paired enable/disable sequences.
- Mixed use of codec-level and board-level switches reflects machine-driver-specific wiring.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/wm8903/Asus-Transformer.conf`

**Purpose**
Top-level ASUS Transformer UCM profile: applies boot-time baseline control state and registers the `HiFi` use case include.

**Important symbols/configuration**
- `Syntax 4`
- `BootSequence` preloads codec behavior:
  - Enables HPF (`HPF Switch`, `HPF Mode Voice 1`), enables DRC, maxes `Digital Capture Volume` to `127`.
  - Initializes headphone/lineout/speaker switches and volumes.
  - Sets board switches (`Int Spk`, `Int Mic`, `Mic Jack`) to known defaults.
  - Default capture source `ADC Input DMIC`.
  - Speaker mixer DAC routes (`Left Speaker Mixer DACL`, `Right Speaker Mixer DACR`).
- `SectionUseCase."HiFi"` includes `Asus-Transformer-HiFi.conf`.

**Dependencies**
- UCM v4 runtime.
- Exact control name availability in WM8903 + Tegra kernel stack.

**Integration role**
Provides deterministic startup state before per-device HiFi routing is activated by policy.

**Risks**
- Aggressive boot defaults (e.g., capture volume `127`) can increase noise/clipping risk depending on input path and hardware gain staging.
- Boot defaults may briefly conflict with user policy until the selected device section runs.

**Study notes**
- Strong separation of concerns: baseline in `BootSequence`, endpoint switching in HiFi include.
- Useful reference for understanding expected initial machine state on this platform.

