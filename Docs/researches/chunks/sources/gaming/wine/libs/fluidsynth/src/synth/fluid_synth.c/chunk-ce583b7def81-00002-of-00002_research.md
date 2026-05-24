## CHUNK Research Notes: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth.c` (bytes `262144-303324`)

### Purpose
This chunk covers mid/high-level synth control paths: channel generator overrides, AWE32 NRPN emulation/conversion, MIDI event dispatch, voice start/stop APIs, SoundFont bank offset APIs, API lock/flush boundaries, channel mode setters (legato/portamento/breath), and MIDI basic-channel group management (omni/poly/mono grouping).

### Important symbols and configuration
- `fluid_synth_set_gen()` / `fluid_synth_set_gen_LOCAL()`
  - Sets per-channel SoundFont generator offsets and pushes updates into currently active voices on that channel.
- `calc_awe32_filter_q(int data, fluid_real_t *fc)`
  - Maps AWE32 filter coefficient + cutoff to a single SF2-compatible Q (cB) via lookup + interpolation.
- `fluid_synth_process_awe32_nrpn_LOCAL(...)`
  - Core AWE32 NRPN-to-SF2 conversion logic.
  - Uses `awe32_to_sf2_gen[]` mapping table.
  - Converts units (Hz/timecents/cents/cB), handles realtime updates for some generators, special-cases `GEN_PITCH`, `GEN_FILTERFC`, `GEN_FILTERQ`.
- `fluid_synth_handle_midi_event(...)`
  - MIDI router callback dispatching by event type to synth handlers.
- `fluid_synth_start()` / `fluid_synth_stop()` / `_LOCAL`
  - Manual preset note lifecycle; `start` explicitly rejects `synth.dynamic-sample-loading = true`.
- `fluid_synth_api_enter()` / `fluid_synth_api_exit()`
  - Public API critical-section and deferred event flush boundary (`public_api_count`-gated).
- Channel behavior setters/getters
  - `fluid_synth_set/get_channel_type`, `set/get_legato_mode`, `set/get_portamento_mode`, `set/get_breath_mode`.
- Basic channel group management
  - `fluid_synth_reset_basic_channel(_LOCAL)`, `fluid_synth_check_next_basic_channel`, `fluid_synth_set_basic_channel(_LOCAL)`, `fluid_synth_get_previous_basic_channel`, `fluid_synth_get_basic_channel`.
  - Manages enabled/basic flags, group size (`mode_val`), overlap prevention.

### Dependencies
- Channel/voice internals: `fluid_channel_*`, `fluid_voice_*`.
- MIDI layer: `fluid_midi_event_*`, MIDI event constants.
- Modulation helpers: `fluid_mod_transform_source_value`, `fluid_mod_get_amount`, defaults for reverb/chorus mods.
- Numeric/audio transforms: `fluid_sec2tc`, `fluid_hz2ct`, `fluid_clip`.
- Runtime infra: settings (`fluid_settings_getint`), logging (`FLUID_LOG`), mutex/event handler (`fluid_rec_mutex_*`, `fluid_rvoice_eventhandler_flush`), list utilities for SoundFonts.

### Integration role
- Bridges incoming MIDI/NRPN control into channel state and live voice parameter changes.
- Preserves compatibility behavior with AWE32-era files/devices via explicit conversion heuristics.
- Provides public API consistency (lock/enter/exit model) around state mutations and deferred processing.
- Governs channel-group semantics for MIDI mode behavior across channel ranges.

### Risks and edge cases
- AWE32 emulation intentionally heuristic (`FILTERFC` correction `-1000Hz`, Q interpolation choice); audible mismatch risk across content.
- `awe32_to_sf2_gen[gen]` assumes valid `gen` index in shown code path; invalid upstream input could be dangerous if not validated earlier.
- Realtime updates iterate full polyphony; potential CPU cost under high voice counts/frequent NRPN.
- `fluid_synth_start()` hard-fails with dynamic sample loading to avoid null sample data; caller compatibility requirement.
- Basic-channel overlap logic is strict; misconfiguration returns failure and may be non-obvious to API consumers.

### Study notes
- The chunk reveals a clear split between API wrappers and `_LOCAL` synthesis-thread implementations.
- AWE32 support is one of the most behaviorally dense parts; good candidate for targeted regression listening tests.
- `public_api_count` indicates nested API-call protection and delayed flush semantics worth tracing with other file sections for threading guarantees.

