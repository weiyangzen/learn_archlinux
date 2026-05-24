# Research: sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice_mixer.h

Source group: `group-020051-dae0ef9300ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice_mixer.c`

**Purpose**
- Implements the real-time voice mixer for FluidSynth’s rvoice path: renders active voices into aligned internal buffers, applies FX (reverb/chorus, optional LADSPA), and exposes mixed output buffers.
- Owns lifecycle for mixer state, voice list management, per-thread worker buffers, and FX unit instances.

**Important symbols / configuration**
- `fluid_rvoice_mixer_t`: central state (voice array, active count, FX units, buffer sets, threading primitives, callback handler).
- `fluid_mixer_buffers_t`: per-mixer/per-thread buffer bundle (`left/right`, `fx_left/fx_right`, `local_buf`, finished-voice staging).
- `fluid_mixer_fx_t`: per-FX-unit state (`reverb`, `chorus`, shadow params, on/off flags).
- Compile-time gates:
  - `ENABLE_MIXER_THREADS`: enables custom worker-thread voice rendering.
  - `LADSPA`: enables LADSPA host buffer plumbing and processing hook.
  - `WITH_PROFILING`: profiling probes and some threading/OpenMP behavior differences.
- Heuristic: `VOICES_PER_THREAD 8` avoids thread overhead at low voice counts.
- Key runtime toggles: `with_reverb`, `with_chorus`, `mix_fx_to_out`, per-group `reverb_on`/`chorus_on`.

**Dependencies**
- Voice synthesis/mapping: `fluid_rvoice.h` (`fluid_rvoice_write`, per-voice buffer mapping/amplitudes).
- DSP FX engines: `fluid_rev.h`, `fluid_chorus.h`.
- Optional plugin FX: `fluid_ladspa.h`.
- System/platform primitives: `fluid_sys.h` (threads, condvars, atomics, alloc/alignment/macros).
- Synth channel constants/macros from synth-private headers (`SYNTH_REVERB_CHANNEL`, `SYNTH_CHORUS_CHANNEL`, `FLUID_BUFSIZE`, etc.).

**Integration role**
- Called by synth render loop via `fluid_rvoice_mixer_render(blockcount)`.
- Produces dry and FX buffers retrievable by `fluid_rvoice_mixer_get_bufs` / `fluid_rvoice_mixer_get_fx_bufs`.
- Receives control/event updates through `DECLARE_FLUID_RVOICE_FUNCTION(...)` entry points (add voice, set polyphony/samplerate, enable/reset/update FX params).
- Notifies completion through `fluid_rvoice_eventhandler_finished_voice_callback`, and compacts active voice list.

**Risks / edge cases**
- Real-time safety: several control paths are explicitly “not hard real-time capable” (`realloc`, parameter/samplerate/polyphony updates).
- Concurrency complexity under `ENABLE_MIXER_THREADS`: atomics + condvars + per-thread ready-state protocol; deadlock/race risk if state transitions drift.
- Buffer sizing/indexing is macro-heavy (`FLUID_MIXER_MAX_BUFFERS_DEFAULT`, block/sample indexing); off-by-one mistakes would be costly.
- FX routing currently uses fixed modulo mapping when `mix_fx_to_out`; comment notes this should be more flexible.
- `fluid_rvoice_mixer_add_voice` overflow path depends on env section state and logs “should never happen” on hard overflow.

**Study notes**
- Follow render pipeline in order: `zero -> render voices (single/multi-thread) -> process FX -> finish voices`.
- Understand `fluid_rvoice_buffers_mix`: amplitude ramp for first `FLUID_BUFSIZE` samples to avoid pan-clicks, with SIMD-friendly split loops.
- Multi-thread path is custom thread pool (not OpenMP for voice rendering), while OpenMP is used in some loops (`simd`, optional FX parallelism).
- FX “shadow params” (`*_set_*_full`, `*_get_param`) store values for query semantics separate from DSP object internals.

---

### FILE: `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice_mixer.h`

**Purpose**
- Public/private interface declaration for the rvoice mixer module used by the synth core.
- Defines construction/destruction, render entrypoint, buffer accessors, FX control API, and rvoice event-function hooks.

**Important symbols / configuration**
- Opaque type: `fluid_rvoice_mixer_t`.
- Core API:
  - `new_fluid_rvoice_mixer(...)`, `delete_fluid_rvoice_mixer(...)`
  - `fluid_rvoice_mixer_render(...)`
  - buffer getters for dry/FX output and max block buffer count.
- Control hooks via `DECLARE_FLUID_RVOICE_FUNCTION(...)`:
  - voice add, samplerate/polyphony updates, FX enable/param/reset.
- Conditional exports:
  - `WITH_PROFILING`: `fluid_rvoice_mixer_get_active_voices`.
  - `LADSPA`: `fluid_rvoice_mixer_set_ladspa`.

**Dependencies**
- Includes `fluidsynth_priv.h`, `fluid_rvoice.h`, `fluid_ladspa.h`.
- Relies on shared macro/function-contract system (`DECLARE_FLUID_RVOICE_FUNCTION`).

**Integration role**
- Contract layer consumed by synth/rvoice scheduler and control eventhandler code.
- Encapsulates mixer internals from callers while exposing all required runtime control knobs.

**Risks / study notes**
- Header exposes deprecated APIs (`*_set_chorus_enabled`, `*_set_reverb_enabled`) alongside replacements; callers may still rely on old paths.
- `const` on some setters (`set_reverb_full`, `set_chorus_full`) is logical API-level constness but underlying internals do mutate shadow params; worth noting when auditing const-correctness assumptions.
- Good starting map for tracing call graph from synth control events into mixer implementation.

