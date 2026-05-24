# Research: sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth.c/chunk-ce583b7def81-00001-of-00002_research.md` |
| 2 | 262144-303324 | `Docs/researches/chunks/sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth.c/chunk-ce583b7def81-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ce583b7def81-00001-of-00002`

## `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth.c` (chunk 1/2, bytes 0–262144)

### Purpose
Core FluidSynth engine implementation for synth lifecycle, MIDI event handling, voice allocation/stealing, SoundFont management, audio rendering, effects control (reverb/chorus), and tuning/SysEx processing. This chunk covers initialization through most public control/render APIs and tuning infrastructure.

### Important symbols and configuration
- API guard macros:
  - `FLUID_API_ENTRY_CHAN`, `FLUID_API_RETURN`, `FLUID_API_RETURN_IF_CHAN_DISABLED` enforce argument checks, locking (`fluid_synth_api_enter/exit`), and channel-enabled policy.
- Global/module init:
  - `fluid_synth_initialized` atomic one-time init.
  - `fluid_synth_init()` initializes dither table, optional FPE traps, optional libinstpatch init.
- Settings registration (`fluid_synth_settings`):
  - Runtime knobs for polyphony, channels/groups, gain, sample rate, device-id, thread-safe API mutex usage, overflow scoring, bank-select style (`gm/gs/xg/mma`), LADSPA, dynamic sample loading, note-cut behavior.
- Constructor/destructor:
  - `new_fluid_synth()` builds event handler/mixer, channels, voices, loaders, FX defaults, callbacks.
  - `delete_fluid_synth()` unregisters callbacks, force-stops voices for sample refcount safety, unloads SoundFonts/loaders/timers/tunings/fx.
- MIDI/event APIs:
  - Note: `fluid_synth_noteon/off`, mono/poly/legato behaviors, same-note release/cut policy.
  - CC: `fluid_synth_cc` + large `fluid_synth_cc_LOCAL` switch handling pedals, all-notes/sounds/controllers-off, bank select, RPN/NRPN (including AWE32 path), channel mode changes.
  - SysEx: `fluid_synth_sysex` dispatches to MIDI tuning, GS DT1, XG handlers.
- Rendering:
  - Core renderer `fluid_synth_render_blocks`.
  - Output APIs: `fluid_synth_process`, `fluid_synth_write_float(_channels)`, `fluid_synth_write_s16(_channels)`, legacy `fluid_synth_nwrite_float`.
  - Dither: `init_dither`, `round_clip_to_i16`, `fluid_synth_dither_s16`.
- Voice management:
  - `fluid_synth_alloc_voice(_LOCAL)`, `fluid_synth_free_voice_by_kill_LOCAL`, `fluid_synth_kill_by_exclusive_class_LOCAL`, `fluid_synth_start_voice`.
  - Overflow priority uses configurable `synth.overflow.*`.
- SoundFont stack:
  - Load/unload/reload/select APIs (`sfload/sfunload/sfreload/add/remove/get/count`).
  - Lazy unload callback via timer if loader blocks immediate deletion.
- Effects:
  - Reverb/chorus on/off and param setters/getters, including per-FX-group control and shadow state syncing.
- Tuning:
  - Key/octave tuning activation, note retuning, channel tuning activation/deactivation, iteration/dump APIs.
  - Internal replacement helpers manage refcounts and realtime apply to active voices.

### Dependencies and coupling
- Internal modules: channels (`fluid_chan`), tunings (`fluid_tuning`), settings, SoundFont abstractions/loaders (`fluid_sfont`, `fluid_defsfont`, optional `fluid_instpatch`), voices/rvoice mixer/eventhandler, timers, atomics/mutex utilities.
- Compile-time feature gates:
  - `LIBINSTPATCH_SUPPORT`, `LADSPA`, `ENABLE_MIXER_THREADS`, `TRAP_ON_FPE`, `WITH_FLOAT`.
- Strong coupling to mixer event queue model: many state changes are enqueued to `fluid_rvoice_eventhandler` rather than applied directly.

### Integration role
This file is the main “control plane + render bridge”:
- Accepts external API calls (MIDI/events/config),
- Mutates synth/channel/voice state safely under API lock policy,
- Pushes realtime-safe mixer events,
- Produces output buffers (dry/effects, float/s16, planar/interleaved),
- Manages SoundFont/tuning resources with reference semantics.

### Risks and edge cases
- Concurrency sensitivity:
  - Correct behavior depends on `fluid_synth_api_enter/exit`; realtime vs non-realtime APIs are mixed, and some docs explicitly warn not realtime-safe.
- Resource lifetime complexity:
  - Voice/sample refcount handling is delicate in teardown and lazy unload paths.
- Known historical caveat:
  - Comment notes lazy SoundFont unload was broken in FluidSynth 1.1.4–2.1.5.
- Deprecated/broken-by-design APIs still present:
  - `fluid_synth_set_sample_rate` warned against; `fluid_synth_nwrite_float` deprecated.
- SysEx behavior deviations:
  - XG device-id matching intentionally differs from strict spec (documented in comments).
- Channel mode/global CC behavior is nontrivial; disabled channels may act as “global CC channels” in specific OmniOff/Mono grouping.

### Study notes
- For follow-up, prioritize reading:
  - `fluid_synth_api_enter/exit` implementation (thread model correctness),
  - `fluid_rvoice_eventhandler` + mixer internals (how queued updates are applied),
  - `fluid_voice_*` lifecycle/refcount interactions,
  - remainder of this file (chunk 2) for generator-offset and remaining APIs.
- If auditing behavior, test matrices should include:
  - mono/legato + sustain/sostenuto interactions,
  - RPN/NRPN (including AWE32 path),
  - SF load/unload during active voices,
  - per-group reverb/chorus with varying `nout/nfx` buffer layouts.

### Chunk 2: `chunk-ce583b7def81-00002-of-00002`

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
