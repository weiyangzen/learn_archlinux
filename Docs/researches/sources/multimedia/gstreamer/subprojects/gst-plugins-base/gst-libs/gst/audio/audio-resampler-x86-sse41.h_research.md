# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-x86-sse41.h

Source group: `group-024739-9c70adb6d85b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-neon.h`

**Purpose**
- ARM NEON fast paths for audio resampler inner products/interpolation, replacing generic C math for `gint16`, `gint32`, and `gfloat`.

**Important symbols/config**
- `inner_product_*_{full,linear,cubic}_1_neon`: vectorized dot-product kernels used by resample macros.
- `interpolate_*_{linear,cubic}_neon`: vectorized coefficient interpolation kernels.
- `MAKE_RESAMPLE_FUNC_STATIC(...)`: materializes callable resample functions from kernels.
- `audio_resampler_check_neon()`: runtime dispatch via `gst_cpuid_supports_arm_neon()`.

**Dependencies**
- `gst/gstcpuid.h` for CPU feature detection.
- `audio-resampler-macros.h`/global function-pointer tables from core resampler.
- ARMv7/NEON inline assembly constraints and register clobbering discipline.

**Integration role**
- Included by `audio-resampler.c` when `HAVE_ARM_NEON`; overrides function pointers so public API calls transparently use NEON implementations.

**Risks**
- Strict assumptions on loop strides/alignment/remainders; hard to validate by inspection.
- Inline asm portability/maintainability risk across compilers/ABIs.
- `interpolate_gint32_cubic_neon` appears inconsistent (uses `d22/d23` without visible load in loop), worth targeted verification.

**Study notes**
- Numeric scaling is fixed-point for integer types (`>>15` / `>>31` with rounding+saturation), plain fused-style accumulation for float.
- Dispatch is runtime, not compile-time only, so fallback behavior depends on pointer initialization order.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-private.h`

**Purpose**
- Private internal contract for `GstAudioResampler`: function pointer typedefs plus full internal state struct.

**Important symbols/config**
- Typedefs: `ConvertTapsFunc`, `InterpolateFunc`, `ResampleFunc`, `DeinterleaveFunc`.
- `_GstAudioResampler` fields cover method/format/rates, filter config (`cutoff`, `kaiser_beta`, cubic `b/c`), tap tables/cache, runtime stepping state (`samp_inc/samp_frac/samp_phase`), and history buffers.

**Dependencies**
- Public API types from `audio-resampler.h`.
- GLib/GStreamer core types (`GstStructure`, `gpointer`, `gsize`, enums).

**Integration role**
- Central ABI between `audio-resampler.c` generic logic and SIMD backends; function pointers here are hot-swapped by CPU checks.

**Risks**
- High state complexity: many fields must stay mutually consistent after `update/reset`.
- Not thread-safe for concurrent update/resample (explicitly constrained in implementation docs).

**Study notes**
- `filter_mode` + `filter_interpolation` + cache/taps pointers determine memory-vs-CPU tradeoff path.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-x86-sse.c`

**Purpose**
- SSE (`__m128`) optimized float (`gfloat`) resampler kernels and interpolation routines.

**Important symbols/config**
- `inner_product_gfloat_*_sse` for full/linear/cubic.
- `MAKE_RESAMPLE_FUNC(gfloat, ..., sse)` emits callable resample functions.
- `interpolate_gfloat_{linear,cubic}_sse` for filter table interpolation.

**Dependencies**
- `audio-resampler-x86-sse.h`, `audio-resampler-macros.h`.
- `<immintrin.h>` intrinsics.
- Assumes SSE availability at compile + runtime dispatch elsewhere.

**Integration role**
- Used from x86 dispatch layer (`audio-resampler-x86.h`), mainly for float paths.

**Risks**
- Uses `_mm_load_ps` (aligned loads) for tap tables; correctness depends on allocator/alignment guarantees.
- Loops assume lengths divisible by vector chunk sizes selected by macro-generated caller path.

**Study notes**
- Linear path computes blended result as `(sum0-sum1)*coeff + sum1` (numerically equivalent form).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-x86-sse.h`

**Purpose**
- Declarations for SSE float resample/interpolate entry points.

**Important symbols/config**
- `DECL_RESAMPLE_FUNC(gfloat, {full,linear,cubic}, 1, sse)`.
- `interpolate_gfloat_linear_sse`, `interpolate_gfloat_cubic_sse`.

**Dependencies**
- `audio-resampler-macros.h` for declaration macros.

**Integration role**
- Included by x86 dispatch header to wire function-pointer replacement.

**Risks**
- Header-only contract risk if macro signatures drift from implementation.

**Study notes**
- Scope is intentionally narrow: only float type for SSE file.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-x86-sse2.c`

**Purpose**
- SSE2 optimized kernels for `gint16` and `gdouble`, including interpolation routines.

**Important symbols/config**
- `inner_product_gint16_*_sse2`, `inner_product_gdouble_*_sse2`.
- `MAKE_RESAMPLE_FUNC(gint16|gdouble, ..., sse2)`.
- `interpolate_gint16_*_sse2`, `interpolate_gdouble_*_sse2`.
- Fixed-point rounding via `PRECISION_S16` and clamp/pack sequences.

**Dependencies**
- SSE2 intrinsics (`immintrin.h`), resampler macros/constants (`PRECISION_*`).
- Alignment assumptions for `_mm_load_si128`/`_mm_load_pd`.

**Integration role**
- Primary x86 acceleration path enabled when SSE2 is available; also enables float SSE path in dispatcher.

**Risks**
- Mix of aligned/unaligned loads requires strict pointer provenance.
- Integer fixed-point path sensitive to overflow/shift semantics if constants change.

**Study notes**
- Uses `_mm_madd_epi16` heavily to fuse multiply-add for int16 taps.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-x86-sse2.h`

**Purpose**
- Prototypes for SSE2 resample/interpolate functions for `gint16` and `gdouble`.

**Important symbols/config**
- `DECL_RESAMPLE_FUNC` declarations (full/linear/cubic for both types).
- Interpolate function prototypes.

**Dependencies**
- `audio-resampler-macros.h`.

**Integration role**
- Included by x86 dispatcher for function-pointer assignment.

**Risks**
- Declaration/definition mismatch would break dispatch silently at compile/link stages.

**Study notes**
- Complements SSE and SSE4.1 files by covering types not handled there.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-x86-sse41.c`

**Purpose**
- SSE4.1 optimized kernels for `gint32` resampling inner products.

**Important symbols/config**
- `inner_product_gint32_*_sse41`.
- `MAKE_RESAMPLE_FUNC(gint32, ..., sse41)`.
- Uses 64-bit accumulations + `CLAMP` to `G_MININT32..G_MAXINT32`.

**Dependencies**
- `<smmintrin.h>`/`<emmintrin.h>`, optional `_MSC_VER` intrinsic include.
- Precision constants (`PRECISION_S32`) and clamp macros.

**Integration role**
- Optional higher-level x86 path selected only when cpuid SSE4.1 is present and build enables it.

**Risks**
- Right-shift/rounding path must match scalar semantics exactly.
- No interpolation helpers here; only inner-product/resample kernels.

**Study notes**
- Uses unpack+`_mm_mul_epi32` pattern because SSE4.1 still lacks direct packed 32x32->64 for all lanes.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-x86-sse41.h`

**Purpose**
- Declarations for SSE4.1 `gint32` resample functions.

**Important symbols/config**
- `DECL_RESAMPLE_FUNC(gint32, {full,linear,cubic}, 1, sse41)`.

**Dependencies**
- `audio-resampler-macros.h`.

**Integration role**
- Dispatch-facing header for SSE4.1 registration.

**Risks**
- Minimal; mostly interface glue.

**Study notes**
- Only exposes resample funcs, no standalone interpolate funcs.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-x86.h`

**Purpose**
- x86 runtime feature dispatch: selects SSE/SSE2/SSE4.1 implementations and rewires function pointers.

**Important symbols/config**
- `audio_resampler_check_x86()`.
- CPUID checks: `gst_cpuid_supports_x86_sse2()`, `gst_cpuid_supports_x86_sse4_1()`.
- Build guards `HAVE_SSE2`, `HAVE_SSE41`.

**Dependencies**
- CPUID + logging headers, and all x86 backend headers.

**Integration role**
- Called during one-time resampler init; determines active backend per process.

**Risks**
- Compile-time guards and runtime cpuid must both align, else optimizations silently disabled.
- Partial override pattern (e.g., float uses SSE functions under SSE2 gate) requires understanding feature implications.

**Study notes**
- Logging differentiates “CPU supports” vs “built with backend enabled”.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler.c`

**Purpose**
- Core resampler engine: option parsing, tap generation, filter-table/cache strategy, function selection, stateful streaming API, and CPU backend hookup.

**Important symbols/config**
- Quality maps: `kaiser_qualities`, `blackman_qualities`, `oversample_qualities`.
- Tap math: `get_linear_tap`, `get_cubic_tap`, `get_blackman_nuttall_tap`, `get_kaiser_tap`, `dbesi0`.
- Conversion/interpolation/resample macro families generate C fallback kernels.
- Runtime tables: `convert_taps_funcs`, `interpolate_funcs`, `resample_funcs`, `deinterleave_funcs`.
- Lifecycle/public API: `gst_audio_resampler_new/update/reset/free/resample/get_*_frames`.
- Dispatch init: `audio_resampler_init()` with `audio_resampler_check_x86/neon`.

**Dependencies**
- GLib/GStreamer core (`GstStructure`, logging, utilities, audio format info).
- `audio-resampler-private.h`, `audio-resampler-macros.h`, optional SIMD headers.
- `dbesi0.c` for Kaiser window Bessel function.

**Integration role**
- Implements `gst/audio/audio-resampler.h` public contract; backend-agnostic control plane plus scalar/SIMD data plane dispatch.

**Risks**
- Complex state transitions in `gst_audio_resampler_update()` (phase reduction, tap-count changes, history memmove).
- Alignment/overread assumptions (`ALIGN`, `TAPS_OVERREAD`) are critical for SIMD safety.
- Explicit non-concurrency guarantee for `update()` vs streaming must be respected by callers.

**Study notes**
- `filter_mode=AUTO` chooses memory-vs-CPU path using threshold and variable-rate flag.
- Ratio reduction via GCD and optional `max-phase-error` is key to performance/state size.
- Full-table mode caches per-phase taps lazily (`cached_phases`).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler.h`

**Purpose**
- Public API and configuration surface for audio resampling utility.

**Important symbols/config**
- Option keys: cutoff/attenuation/transition bandwidth, cubic B/C, n-taps, filter mode/interpolation/oversample/max-phase-error.
- Enums: `GstAudioResamplerMethod`, `GstAudioResamplerFilterMode`, `GstAudioResamplerFilterInterpolation`, `GstAudioResamplerFlags`.
- API: constructor, update/reset/free, frame estimators, latency query, resample call.
- Quality bounds: `GST_AUDIO_RESAMPLER_QUALITY_MIN/MAX/DEFAULT`.

**Dependencies**
- `gst/gst.h`, `gst/audio/audio.h`.

**Integration role**
- External contract consumed by plugins/elements requiring resampling.

**Risks**
- Misconfigured options can trade quality/perf unexpectedly.
- Flags for interleaving and variable rate materially alter internal path selection.

**Study notes**
- Methods span simple (`NEAREST`) to windowed-sinc (`KAISER`/`BLACKMAN_NUTTALL`), enabling broad quality/performance tuning.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio.c`

**Purpose**
- General audio helper implementations, mainly buffer clipping/truncation against segments.

**Important symbols/config**
- `gst_audio_buffer_clip()`: trims/drops buffer by `GstSegment` in TIME or DEFAULT domains while updating metadata.
- `gst_audio_buffer_truncate()`: removes leading/trailing samples and updates offsets/meta layout-aware.
- Debug category bootstrap (`ensure_debug_category`).

**Dependencies**
- `audio.h`, `audio-enumtypes.h`, GStreamer buffer/meta/segment helpers.

**Integration role**
- Shared utility layer used by audio elements/base classes for timeline-consistent buffer handling.

**Risks**
- Caller must provide correct `rate` and `bpf`; wrong values corrupt timing math.
- Non-interleaved truncate path updates meta offsets in-place; relies on valid `GstAudioMeta`.

**Study notes**
- If PTS missing, clip treats buffer as in-segment.
- `gst_audio_buffer_truncate` intentionally invalidates DTS and often duration; caller may need to restore timing context.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio.h`

**Purpose**
- Umbrella public header for GstAudio library; re-exports audio subsystems and utility macros/APIs.

**Important symbols/config**
- Time/frame conversion macros: `GST_FRAMES_TO_CLOCK_TIME`, `GST_CLOCK_TIME_TO_FRAMES`.
- Metadata tag strings: `GST_META_TAG_AUDIO_STR`, `...CHANNELS...`, `...RATE...`.
- Public declarations for `gst_audio_buffer_clip/truncate`.

**Dependencies**
- Broad set of audio headers (format/info/converter/resampler/aggregator/etc).

**Integration role**
- Primary include entry for users of audio library components.

**Risks**
- Broad include surface can increase compile coupling.

**Study notes**
- Useful as API map of audio module capabilities.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/dbesi0.c`

**Purpose**
- Standalone double-precision modified Bessel `I0(x)` approximation used in Kaiser window tap generation.

**Important symbols/config**
- `dbesi0(double x)` with piecewise polynomial/rational approximations using precomputed coefficient tables `a[]`, `b[]`, `c[]`.

**Dependencies**
- `<math.h>` only.

**Integration role**
- Included directly into resampler core (`#include "dbesi0.c"`), aliased as `bessel` for Kaiser tap computation.

**Risks**
- Embedded source include pattern can surprise tooling.
- Numeric approximation quality is fixed by static coefficients; hard to tune without upstream math validation.

**Study notes**
- Original permissive copyright notice from Takuya OOURA.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioaggregator.c`

**Purpose**
- Base implementation for multi-pad raw-audio aggregation/mixing with optional per-pad conversion, QoS tracking, segment/timestamp alignment, and caps negotiation.

**Important symbols/config**
- Types: `GstAudioAggregatorPad`, `GstAudioAggregatorConvertPad`, `GstAudioAggregator`.
- Key pad/private fields: queued buffer, sample positions/sizes, output offsets, discontinuity tracking, QoS counters.
- Properties: `output-buffer-duration`, `...fraction`, `alignment-threshold`, `discont-wait`, `ignore-inactive-pads`, `force-live`, pad `qos-messages`, convert-pad `converter-config`.
- Core flow: `gst_audio_aggregator_aggregate()` (collect, align, mix, emit), `gst_audio_aggregator_fill_buffer()`, `gst_audio_aggregator_mix_buffer()`.
- Conversion path: `gst_audio_converter` creation/update and per-buffer conversion for convert pads.
- Negotiation hooks: custom sink/src caps query/fixate/update/negotiated handlers.

**Dependencies**
- `GstAggregator` framework, `GstAudioInfo`, `GstAudioConverter`, segment/time utilities, message/event/query APIs.

**Integration role**
- Foundation class for mixers/aggregators (e.g., subclasses like audio mixer); centralizes synchronization and buffering policy.

**Risks**
- Locking complexity (`OBJECT_LOCK` + private mutex) and pad list mutation handling are subtle.
- Live/timeout/discontinuity behavior can cause drops/resyncs if thresholds are mis-set.
- Caps changes mid-stream may require buffer conversion/drop; subclass conversion support matters.

**Study notes**
- Negotiation strategy fixes output from downstream constraints plus first configured sink pad.
- QoS message enqueue/post is decoupled from lock-held sections.
- Provides helper `gst_audio_aggregator_has_current_output_buffer()` for safe renegotiation timing.

