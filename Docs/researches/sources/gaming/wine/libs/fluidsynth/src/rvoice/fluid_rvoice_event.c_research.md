# Research: sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice_event.c

Source group: `group-020050-2b65f0ece05d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_adsr_env.c`
- **Purpose:** Implements event-dispatched setter `fluid_adsr_env_set_data` to update one ADSR section’s runtime coefficients/count/range.
- **Important symbols/config:** `fluid_adsr_env_set_data`, `fluid_adsr_env_section_t`, `env->data[section].{count,coeff,increment,min,max}`.
- **Dependencies:** `fluid_adsr_env.h`; `DECLARE_FLUID_RVOICE_FUNCTION` event-callback ABI.
- **Integration role:** Receives envelope-parameter updates from the rvoice event queue instead of direct realtime-thread mutation.
- **Risks:** No section bounds validation; assumes caller passes valid enum index and coherent min/max/increment.
- **Study notes:** Pair with `fluid_adsr_env_calc` in header to understand how these parameters shape each stage.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_adsr_env.h`
- **Purpose:** Defines ADSR envelope data structures and fully inlined envelope stepping/accessors for performance-critical voice rendering.
- **Important symbols/config:** `fluid_env_data_t`; envelope sections (`FLUID_VOICE_ENVDELAY..FINISHED`); `fluid_adsr_env_calc`, `reset`, `get/set_val`, `get/set_section`, `get_max_val`.
- **Dependencies:** `fluidsynth_priv.h`, `fluid_sys.h`; rvoice event system via `DECLARE_FLUID_RVOICE_FUNCTION(fluid_adsr_env_set_data)`.
- **Integration role:** Core envelope engine used by `fluid_rvoice_write` for volume/mod envelopes.
- **Risks:** Stage transitions rely on preconfigured counts and min/max; malformed data can skip stages or clamp unexpectedly. Special decay→sustain correction is intentionally opinionated for tuning stability.
- **Study notes:** The decay boundary override (`env->val = min * coeff`) is a compatibility/bugfix hotspot (detune issue reference in comments).

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_chorus.c`
- **Purpose:** Full chorus DSP implementation (mono in, stereo out) with multiple modulated delay taps, selectable sine/triangle LFO, and all-pass fractional interpolation.
- **Important symbols/config:** `MAX_CHORUS=99`, `MIN/MAX_SPEED_HZ`, `MAX_SAMPLES`, fixed `WIDTH=10`; `fluid_chorus_set`, `processmix`, `processreplace`; dynamic `mod_rate` tuning based on depth.
- **Dependencies:** `fluid_chorus.h`, `fluid_sys.h`, math (`sin/cos`), FLUID alloc/log macros.
- **Integration role:** FX unit called on audio buffers after voice synthesis/mix; supports runtime parameter and sample-rate changes.
- **Risks:** Not multitask-safe during samplerate/parameter mutation while processing; heavy config clamping may hide caller mistakes; duplicated mix/replace loops increase maintenance drift risk.
- **Study notes:** Precision-critical sine oscillator intentionally uses `double` and standard `sin/cos` due to historical instability (`#1331`).

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_chorus.h`
- **Purpose:** Public/internal API and flags for chorus lifecycle, parameter updates, and processing modes.
- **Important symbols/config:** `fluid_chorus_set_t` bitflags (`FLUID_CHORUS_SET_*`, `SET_ALL`), ctor/dtor/reset, `processmix` vs `processreplace`.
- **Dependencies:** `fluidsynth_priv.h`; implementation in `fluid_chorus.c`.
- **Integration role:** Contract used by synth/mixer layer to configure and run chorus FX.
- **Risks:** Header documents ranges, but enforcement happens in `.c`; callers relying on unchecked values still incur internal clamping.
- **Study notes:** Bitflag API mirrors reverb style; useful for batching partial parameter updates.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_iir_filter.c`
- **Purpose:** Runtime control path for per-voice resonant biquad filters: init/reset, cutoff/Q updates, and smoothing setup.
- **Important symbols/config:** `fluid_iir_filter_init`, `set_fres`, `set_q`, `fluid_iir_filter_calc`, `Q_MIN`, Q conversion from centibels/dB to linear.
- **Dependencies:** `fluid_iir_filter.h`, `fluid_conv.h` (`fluid_ct2hz`), `fluid_sys.h`.
- **Integration role:** Called from `fluid_rvoice_write` before interpolation; prepares coefficients and interpolation increments for click-reduced modulation.
- **Risks:** Startup and smoothing state are subtle; wrong flag combinations (`Q_LINEAR`, `Q_ZERO_OFF`, gain flags) can effectively disable/alter response unexpectedly.
- **Study notes:** Frequency smoothing duration scales with current Q (up to 5 buffers), explicitly trading responsiveness for anti-click behavior.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_iir_filter.h`
- **Purpose:** Defines filter state struct plus inline coefficient calculation and per-sample apply loop.
- **Important symbols/config:** `fluid_iir_filter_t` fields (`a1/a2/b02/b1`, histories, smoothed `last_fres/last_q`); `fluid_iir_filter_calculate_coefficients`; `fluid_iir_filter_apply`.
- **Dependencies:** `fluidsynth_priv.h`, `fluid_sys.h`; math macros; filter enums/flags from broader FluidSynth headers.
- **Integration role:** Hot path filter math executed inside interpolation loops in `fluid_rvoice_dsp.cpp`.
- **Risks:** Recomputing coefficients inside sample loop during smoothing is CPU-expensive; denormal/near-zero behavior depends on small thresholds; disabled-filter early exit tied to `last_q`.
- **Study notes:** Uses RBJ cookbook-style biquad formulas with optional SoundFont gain compensation (`sqrt(1/Q)`).

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_lfo.c`
- **Purpose:** Event-dispatched setters for LFO increment and delay.
- **Important symbols/config:** `fluid_lfo_set_incr`, `fluid_lfo_set_delay`.
- **Dependencies:** `fluid_lfo.h`; rvoice event function macro ABI.
- **Integration role:** Allows control-thread updates of LFO parameters for active voices.
- **Risks:** No range checks here; invalid increments/delays propagate directly to runtime oscillator behavior.
- **Study notes:** Behavior semantics are in header inline `fluid_lfo_calc`.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_lfo.h`
- **Purpose:** Defines lightweight triangle/bounce LFO state and inline evaluation.
- **Important symbols/config:** `fluid_lfo_t {val, delay, increment}`; `reset`, `get_val`, `calc`.
- **Dependencies:** `fluid_sys.h`; setter callbacks implemented in `.c`.
- **Integration role:** Used for modulation/vibrato in `fluid_rvoice_write`.
- **Risks:** Waveform is simple reflected ramp, not sine; abrupt slope flips at ±1 are expected and may affect modulation character.
- **Study notes:** Delay is tick-compared externally (`cur_delay`), so caller timing granularity matters.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_phase.h`
- **Purpose:** 64-bit fixed-point phase utilities/macros for sample playback position and increment.
- **Important symbols/config:** `fluid_phase_t` (upper 32 index/lower 32 fraction), conversion/extraction macros, table-row quantization (`FLUID_INTERP_BITS=8`), increment/decrement helpers.
- **Dependencies:** standard integer types; consumed heavily by rvoice DSP interpolators.
- **Integration role:** Core pitch/time stepping primitive enabling fractional resampling.
- **Risks:** Macro-heavy API (side effects if arguments are expressions); implicit casting/rounding behavior must be preserved exactly for interpolation correctness.
- **Study notes:** Table row uses top 8 fraction bits, matching interpolation coefficient table resolution.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rev.c`
- **Purpose:** Implements FDN-based late reverb (replacement for legacy Freeverb style), with modulated delay lines, damping filters, stereo matrixing, and runtime parameter/sample-rate updates.
- **Important symbols/config:** compile-time knobs (`NBR_DELAYS`, `ROOMSIZE_RESPONSE_LINEAR`, `DENORMALISING`); fixed constants (`FIXED_GAIN`, `SCALE_WET`, `MOD_DEPTH/RATE/FREQ`); APIs `new/delete`, `set`, `reset`, `samplerate_change`, `processmix/replace`.
- **Dependencies:** `fluid_rev.h`, `fluid_sys.h`, FLUID alloc/log/math macros.
- **Integration role:** Global FX processor receiving mono send and outputting stereo wet signal.
- **Risks:** Large DSP core with many coupled constants; non-thread-safe parameter/sample-rate mutation during processing; compile-time macro changes alter CPU/quality significantly; denormal handling via DC offset can affect edge-case transients.
- **Study notes:** Uses Householder-like feedback structure (`FDN_MATRIX_FACTOR = -2/N`) and per-line modulation to reduce ringing/modal buildup.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rev.h`
- **Purpose:** Reverb API and parameter flag definitions, plus preset struct type.
- **Important symbols/config:** `fluid_revmodel_set_t` flags (`ROOMSIZE/DAMPING/WIDTH/LEVEL`), `FLUID_REVMODEL_SET_ALL`, ctor with `sample_rate_max`.
- **Dependencies:** `fluidsynth_priv.h`; implementation in `fluid_rev.c`.
- **Integration role:** Interface used by synth/mixer control plane to configure reverb and process buffers.
- **Risks:** Width parameter is not clipped in API (only propagated); behavior relies on `.c` internals for safe scaling.
- **Study notes:** `sample_rate_max` is a memory-sizing contract; later higher rates degrade/limit behavior.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice.c`
- **Purpose:** Main per-voice synthesis control loop and event-driven mutators for voice state.
- **Important symbols/config:** `fluid_rvoice_write`, `fluid_rvoice_calc_amp`, sample sanity checks, noteoff/release transitions, legato retrigger/portamento logic, many `DECLARE_FLUID_RVOICE_FUNCTION` setters.
- **Dependencies:** `fluid_rvoice.h`, `fluid_conv.h`, `fluid_sys.h`; calls ADSR/LFO/filter modules and interpolation functions from `fluid_rvoice_dsp`.
- **Integration role:** Central bridge from MIDI/control state to audio buffer generation for one voice.
- **Risks:** Complex state machine interactions (sample mode, envelope section, loop bounds, noteoff timing); silence-path still advances phase by design; many deferred “sanity” flags depend on correct event ordering.
- **Study notes:** Filter is intentionally prepared before interpolation (not after gain) to avoid clicks at high-Q voice termination.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice.h`
- **Purpose:** Defines all realtime voice structures, constants, and public rvoice function contracts.
- **Important symbols/config:** `fluid_rvoice_envlfo_t`, `fluid_rvoice_dsp_t`, `fluid_rvoice_buffers_t`, `fluid_rvoice_t`; loop modes (`FLUID_START_ON_RELEASE` etc.); `FLUID_NOISE_FLOOR`; sample combine helpers (`get_sample16/24`).
- **Dependencies:** `fluidsynth_priv.h`, `fluid_iir_filter.h`, `fluid_adsr_env.h`, `fluid_lfo.h`, `fluid_phase.h`, `fluid_sfont.h`.
- **Integration role:** Shared data model across event handling, mixer, and DSP interpolation translation units.
- **Risks:** Exposed structs mean ABI/layout sensitivity; many fields are coupled invariants updated across modules.
- **Study notes:** Buffer mapping (`FLUID_RVOICE_MAX_BUFS=4`) encodes current output topology assumptions (L/R/reverb/chorus).

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice_dsp.cpp`
- **Purpose:** High-performance interpolation/rendering kernels (none/linear/4th/7th), loop/non-loop and 16/24-bit variants, with optional custom filter application.
- **Important symbols/config:** templated local kernels; `dsp_invoker` dispatch on `is_24bit`, `looping`, custom-filter flag; exported C wrappers for runtime selection.
- **Dependencies:** `fluid_phase.h`, `fluid_rvoice.h`, interpolation tables in `fluid_rvoice_dsp_tables.inc.h`, filter inline apply.
- **Integration role:** Called by `fluid_rvoice_write` to generate `FLUID_BUFSIZE` samples and update phase/amplitude state.
- **Risks:** High branching/template complexity; subtle boundary handling at sample/loop edges; per-sample filter calls are costly; correctness tightly tied to phase macros and table resolution.
- **Study notes:** Silence renderer deliberately advances phase without touching amp state, matching delay-phase semantics.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice_event.c`
- **Purpose:** Event queue operations between control side and renderer/mixer: enqueue, dispatch, finished-voice callback, lifecycle.
- **Important symbols/config:** `fluid_rvoice_eventhandler_push*`, internal `push_LOCAL`, `dispatch_all`, `new/delete_fluid_rvoice_eventhandler`.
- **Dependencies:** `fluid_rvoice_event.h`, `fluid_rvoice.h`, `fluid_rvoice_mixer.h`, `fluid_ringbuffer`, filter/LFO/ADSR headers for method references.
- **Integration role:** Thread-bridge for atomic batches of voice/mixer parameter mutations.
- **Risks:** Queue overflow only warns and drops events; correctness depends on caller using `flush` semantics properly.
- **Study notes:** `queue_stored` tracks staged events before commit to ringbuffer in-pointer.

### `sources/gaming/wine/libs/fluidsynth/src/rvoice/fluid_rvoice_event.h`
- **Purpose:** Defines event payload and eventhandler structure plus inline helpers (`flush`, finished-voice pop, add_rvoice enqueue).
- **Important symbols/config:** `fluid_rvoice_event_t {method, object, param[]}`; handler fields `queue`, `queue_stored`, `finished_voices`, `mixer`.
- **Dependencies:** `fluidsynth_priv.h`, `fluid_rvoice_mixer.h`, `fluid_ringbuffer.h`.
- **Integration role:** Public glue API for producer threads to submit rvoice actions safely to renderer-owned objects.
- **Risks:** Flush protocol is manual; missed flush means latent/unprocessed queued writes.
- **Study notes:** `finished_voices` queue is a return path for recycling voice objects after DSP completion.

