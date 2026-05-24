# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/broadwell-rt286/broadwell-rt286.conf

Source group: `group-022944-997ccce1807e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/broadwell-rt286/HiFi.conf`

### Purpose
Defines the **HiFi use-case device behavior** for Intel Broadwell + RT286 in ALSA UCM2: speaker/headphone playback routing and internal/headset mic capture routing.

### Important symbols / configuration
- `SectionDevice."Speaker"` / `SectionDevice."Headphones"`:
  - Mutual exclusion via `ConflictingDevice`.
  - Playback path toggled with mixer `cset` controls (`SPO Switch`, `Speaker Playback Switch`, `Speaker Switch`, `HPO L/R Switch`, `Headphone Jack Switch`).
  - Priorities: `Headphones` (200) > `Speaker` (100), so policy should prefer headphones when both are candidates.
  - Common playback target: `PlaybackPCM "hw:${CardId}"`, mixer/master elements `DAC0` and `Master`.
  - Headphone jack awareness via `JackDev "rt286-jack"` + `JackControl "Headphone Jack"`.

- `SectionDevice."Mic"` / `SectionDevice."Headset"`:
  - Mutual exclusion via `ConflictingDevice`.
  - Input source selection through `cset "name='ADC 0 Mux'"` (`2` for internal mic, `0` for headset mic).
  - Headset-specific gain staging: `AMIC Volume` raised on enable and reset on disable.
  - Priorities: `Headset` (200) > `Mic` (100).
  - Capture target: `CapturePCM "hw:${CardId}"`, mixer/master `ADC0` and `Mic`.
  - Headset jack detection via `JackControl "Mic Jack"`.

### Dependencies
- ALSA UCM2 parser (supports `Syntax 2` from parent file).
- Kernel/codec driver exposing exact control names used in `cset`.
- Jack device/control support (`rt286-jack`, `Headphone Jack`, `Mic Jack`).
- ALSA control namespace must match this profile exactly.

### Integration role
This is the **device-level routing profile** loaded by the Broadwell-RT286 HiFi use case. It provides policy metadata (priorities, conflicts, jack controls) plus low-level mixer sequences for activation/deactivation.

### Risks
- **Control-name fragility**: any renamed/missing control breaks path activation.
- **Hardcoded mux values** (`ADC 0 Mux` numeric values) assume stable codec mapping.
- **No explicit DisableSequence for `Mic`**: relies on competing path activation; could leave stale state if used in unusual transitions.
- `hw:${CardId}` direct PCM binding may bypass higher-level abstractions depending on stack expectations.

### Study notes
- Verify runtime controls with `amixer -c <card> scontrols` and current values with `amixer cget`.
- Confirm jack events map to `rt286-jack` and intended `JackControl` names.
- Test transition matrix: speaker↔headphones and mic↔headset under plug/unplug events.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/broadwell-rt286/broadwell-rt286.conf`

### Purpose
Top-level UCM2 profile entry for this card; declares available use cases and points `HiFi` to its implementation file.

### Important symbols / configuration
- `Syntax 2`: selects UCM v2 syntax/semantics.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/broadwell-rt286/HiFi.conf"` links to device/path definitions.
  - `Comment "Play HiFi quality Music"` provides human-readable label.

### Dependencies
- Correct file layout under `ucm2/Intel/broadwell-rt286/`.
- ALSA UCM loader resolving `File` path relative to UCM search roots.

### Integration role
Acts as the **entry point manifest** for the card profile; without it, `HiFi.conf` is not discoverable as a selectable use case.

### Risks
- If path or directory naming changes, use-case loading fails.
- Only one use case is declared (`HiFi`); no alternate scenario profiles (e.g., voice/low-power) here.

### Study notes
- Validate loading with ALSA tools (`alsaucm` list/open verbs).
- Check distro packaging keeps this file and `HiFi.conf` together to avoid broken references.

