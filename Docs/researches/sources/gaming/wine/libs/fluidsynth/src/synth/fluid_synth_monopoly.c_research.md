# Research: sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth_monopoly.c

Source group: `group-020053-86a0c4e1d2a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_chan.c`
- **Purpose:** Implements MIDI channel lifecycle/state: initialization, CC reset behavior, preset/tuning binding, bank/program encoding, and monophonic legato list operations.
- **Important symbols/config:** `sfont_bank_prog` bitfield (`PROG/BANK/SFONT` shifts/masks), default drum channel rule (`channum==9`), bank select style handling (`GM/GS/XG/MMA`), mono list size from header.
- **Dependencies:** `fluid_synth_find_preset`, `fluid_preset_notify`, `fluid_tuning_unref`, mono note helpers used by monopoly synth logic, CC constants from MIDI headers.
- **Integration role:** Central per-channel state machine consumed by synth event handling, voice allocation, modulation, and mono/legato path.
- **Risks:**  
  - `fluid_channel_remove_monolist()` sets failure on invalid index but does not early-return; later logic may still run.  
  - Override-gen getters/setters take `gen` without local bounds checks.  
  - Complex circular-list bookkeeping is fragile to off-by-one regressions.
- **Study notes:** Trace `fluid_channel_init_ctrl()` with `is_all_ctrl_off` for MIDI RP-15 compliance and compare with downstream `fluid_voice_modulate_all()` behavior.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_chan.h`
- **Purpose:** Declares `fluid_channel_t` and macro-heavy accessors for CC, pressure, tuning, mono/legato flags, portamento, and generator cache.
- **Important symbols/config:** `FLUID_CHANNEL_SIZE_MONOLIST` (10), `INVALID_NOTE` (255), mode flags (`FLUID_CHANNEL_LEGATO_PLAYING`, breath/basic-channel masks), `sfont_bank_prog` layout docs.
- **Dependencies:** Pulls in MIDI constants/types, tuning API, generator enums.
- **Integration role:** Shared state contract between MIDI/control path (`fluid_synth_*`), modulator evaluation (`fluid_mod.c`), and voice runtime (`fluid_voice.c`).
- **Risks:** Macro API bypasses validation and type safety; many fields can be mutated directly without invariants.
- **Study notes:** Useful anchor for understanding mono detector state (`i_first/i_last/prev_note/n_notes`) before reading `fluid_synth_monopoly.c`.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_event.c`
- **Purpose:** Event object lifecycle plus setters/getters for all sequencer event types; conversion from MIDI event to sequencer event.
- **Important symbols/config:** `fluid_event_clear()` sentinel defaults (`src/dest/type/id=-1`), type-specific setters, clamping for some values (pitch/mod/pan/etc), `fluid_event_from_midi_event()`.
- **Dependencies:** `fluid_midi_event_get_*` APIs and sequencer event type constants.
- **Integration role:** Bridge layer between MIDI/router input and internal sequencer scheduling/dispatch.
- **Risks:**  
  - Event struct fields are reused for multiple meanings (`value/control/duration`), so type mismatch bugs are easy.  
  - Some setters (e.g., control change) do not clamp; relies on caller correctness.  
  - Unsupported MIDI types return `FLUID_FAILED`.
- **Study notes:** Follow `fluid_event_from_midi_event()` cases to map exact translation behavior and omissions.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_event.h`
- **Purpose:** Private event struct definition and minimal internal API declarations (`time/id/clear`).
- **Important symbols/config:** `_fluid_event_t` flat struct (no union), `fluid_note_id_t` typedef.
- **Dependencies:** Public `fluidsynth.h` for `fluid_event_t`/sequencer IDs.
- **Integration role:** Storage schema backing `fluid_event.c` setters/getters and sequencer queues.
- **Risks:** Memory footprint and semantic overloading due to non-union design (comment notes possible optimization).
- **Study notes:** Keep field aliasing map handy (`duration` used as note length and also SoundFont ID in program-select events).

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_gen.c`
- **Purpose:** Generator metadata table and helper math for generator scaling/NRPN scaling/initialization.
- **Important symbols/config:** `fluid_gen_info[]` (min/max/default/nrpn scale per generator), `fluid_gen_init`, `fluid_gen_scale`, `fluid_gen_scale_nrpn`.
- **Dependencies:** Generator enums (`GEN_*`) and channel generator cache.
- **Integration role:** Defines canonical ranges and initialization semantics used by voices and NRPN handling.
- **Risks:**  
  - Wine-specific compile path initializes `gen[i].val = 0.0` instead of SoundFont defaults (`#if 0 /* unused in Wine */`).  
  - No local bounds checks on `gen` index for lookup helpers.
- **Study notes:** Compare table entries with SF2.01 section 8.1.3 when validating behavior differences.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_gen.h`
- **Purpose:** Generator info/value types and generator utility API declarations.
- **Important symbols/config:** `fluid_gen_info_t`, `fluid_gen_t` (`val/mod/nrpn` split), `enum fluid_gen_flags`.
- **Dependencies:** `fluidsynth_priv.h` types and `fluid_channel_t` forward usage.
- **Integration role:** Core representation used in channel cache and per-voice runtime generator state.
- **Risks:** Public struct fields are mutable; invariants (`flags` meaning) depend on caller discipline.
- **Study notes:** `val + mod + nrpn` composition is fundamental for reading `fluid_voice_update_param()` logic.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_mod.c`
- **Purpose:** Modulator definition helpers, source validation, source transform curves, and final modulator output computation.
- **Important symbols/config:** `fluid_mod_transform_source_value()` mapping matrix (linear/concave/convex/switch/sin, uni/bipolar, positive/negative), `fluid_mod_get_value()`, source validators.
- **Dependencies:** Channel CC/pressure/pitch access, voice key/velocity access, conversion helpers (`fluid_concave`, `fluid_convex`, trig).
- **Integration role:** Real-time control modulation engine feeding generator deltas in voice startup and controller updates.
- **Risks:**  
  - Invalid/unknown flags or sources disable modulation path (logs errors).  
  - Hardcoded special case: default velocity-to-filter mod returns `0` (behavioral compatibility deviation).  
  - Complexity in flag combinations increases regression risk.
- **Study notes:** Read together with `fluid_voice_modulate()` to understand when modulation recomputes are incremental vs full.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_mod.h`
- **Purpose:** Modulator struct and external modulation API declarations.
- **Important symbols/config:** `_fluid_mod_t` fields (`dest/src1/src2/flags/trans/amount`), linked-list `next` note.
- **Dependencies:** Conversion helpers and core private types.
- **Integration role:** Shared modulator data model for SoundFont loaders and voice runtime.
- **Risks:** `next` not used in voice array path; mixed usage patterns can confuse ownership/lifetime expectations.
- **Study notes:** Keep SoundFont spec section references (2.04 §8.2) in mind for source/destination semantics.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth.h`
- **Purpose:** Internal synth struct, global enums/constants, and internal function prototypes.
- **Important symbols/config:** bank styles (`GM/GS/XG/MMA`), default reverb/chorus constants, synth state, `fromkey_portamento`, channel/voice arrays, overflow policy struct.
- **Dependencies:** Most synth subsystems (`voice`, `chorus`, `ladspa`, router, event handler).
- **Integration role:** Central integration header tying channel state, voice engine, effects, timers, tuning tables, and event processing.
- **Risks:** Very large mutable struct with mixed-thread ownership; correctness depends on documented locking/thread conventions.
- **Study notes:** Track fields used by mono path specifically: `fromkey_portamento`, `min_note_length_ticks`, `overflow`.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_synth_monopoly.c`
- **Purpose:** Implements monophonic-playing behavior, legato/staccato detection usage, and portamento decision flow on note on/off.
- **Important symbols/config:** `fluid_synth_get_fromkey_portamento_legato()`, `fluid_synth_noteon_mono_LOCAL`, `fluid_synth_noteoff_mono_LOCAL`, staccato vs legato paths.
- **Dependencies:** Channel mono-list APIs, CC states (portamento, breath, legato), voice noteon/noteoff helpers, preset noteon.
- **Integration role:** Specialized control path for mono mode and legato pedal semantics; orchestrates reusing voices vs retriggering.
- **Risks:**  
  - Logic is stateful and order-sensitive (note list + breath + pedals + portamento mode).  
  - Uses synth-global `fromkey_portamento` scratch state; requires serialized API behavior.
- **Study notes:** Best read with the large ASCII flow comments plus corresponding channel helpers for add/search/remove semantics.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_tuning.c`
- **Purpose:** Microtuning object lifecycle, duplication, reference counting, naming, and pitch table mutation.
- **Important symbols/config:** default 12-TET initialization (`pitch[i]=i*100`), atomic `refcount`, `set_octave`, `set_all`, `set_pitch`.
- **Dependencies:** allocation/logging helpers and atomic utilities.
- **Integration role:** Supplies per-channel/per-voice pitch sources used by pitch calculations and alternate tunings.
- **Risks:** `fluid_tuning_unref(count)` subtracts arbitrary count; misuse could underflow logical ownership.
- **Study notes:** Follow channel-side tuning attach/detach (`fluid_channel_init`, tuning setters) to ensure refcount correctness.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_tuning.h`
- **Purpose:** Tuning struct definition and API for microtonal pitch tables.
- **Important symbols/config:** `pitch[128]` in cents, bank/prog identifiers, getter macros.
- **Dependencies:** private core types/atomics.
- **Integration role:** Data contract for tuning storage in synth and usage in channel/voice pitch computations.
- **Risks:** Direct macro access exposes internals (no bounds checks on `_key` macro use).
- **Study notes:** Distinguish between absolute pitch table (`set_all`) and octave-derivative form (`set_octave`).

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_voice.c`
- **Purpose:** Core voice engine: allocation/init/start/stop, generator-to-runtime parameter translation, modulators, envelopes/LFO/filter setup, noteoff states, legato/portamento updates, overflow handling.
- **Important symbols/config:**  
  - Dual `rvoice`/`overflow_rvoice` model with event-queue update macros.  
  - `fluid_voice_update_param()` large switch mapping generators to DSP params.  
  - `fluid_voice_modulate()` selective recompute by changed control.  
  - `fluid_voice_update_portamento()` and `fluid_voice_update_multi_retrigger_attack()`.
- **Dependencies:** channel state, modulator engine, conversion math, filters/ADSR/LFO/rvoice APIs, synth-level routing/effects mapping.
- **Integration role:** Converts SoundFont + channel + controller state into real-time DSP voice behavior and lifecycle.
- **Risks:**  
  - High complexity and heavy state coupling across many generators/modulators.  
  - Thread coordination via `can_access_rvoice` flags is delicate.  
  - Several behaviors are Wine-conditional (`#if 0` sections), potentially diverging from upstream FluidSynth.
- **Study notes:** For debugging audio behavior, trace order: `fluid_voice_init` -> `fluid_gen_init` -> mod loop -> `fluid_voice_update_param` list -> runtime controller modulation.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/synth/fluid_voice.h`
- **Purpose:** Voice struct definition, status enums, overflow-priority model, and voice API declarations.
- **Important symbols/config:** `fluid_voice_status`, `fluid_overflow_prio_t` scoring components, `_AVAILABLE` and `_SAMPLEMODE` macros.
- **Dependencies:** generator/modulator/filter/envelope/LFO/rvoice headers.
- **Integration role:** Primary interface between synth scheduler/allocator and per-voice DSP/runtime state.
- **Risks:** Exposes many mutable internals; misuse can violate runtime/thread assumptions.
- **Study notes:** Keep status semantics straight: `is_on` vs `is_playing` vs sustained/sostenuto states materially affect noteoff and voice stealing behavior.

