# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/_kiss_fft_guts_f64.h

Source group: `group-024744-0b9e0246d252`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/_kiss_fft_guts_f32.h`
- **Purpose:** Internal macro/config header for KISS FFT `f32` path (complex ops, state layout, allocation helpers).
- **Important symbols/configuration:** `struct kiss_fft_f32_state`, `MAXFACTORS`, `ALIGN_STRUCT`, `C_MUL/C_ADD/C_SUB/C_FIXDIV`, `KISS_FFT_F32_TMP_ALLOC`.
- **Dependencies:** `kiss_fft_f32.h`, `<limits.h>`, optional `<stdint.h>`, optional `<alloca.h>`, math/GLib logging via macros.
- **Integration role:** Included by `kiss_fft_f32.c` and `kiss_fftr_f32.c`; defines arithmetic behavior used everywhere in transform kernels.
- **Risks:** Macro-heavy code can hide type issues; `CHECK_OVERFLOW` path depends on `g_critical`; stack allocation via `alloca` can overflow for large temporary buffers.
- **Study notes:** This is the “policy” layer for numeric behavior; changes here affect correctness/perf globally for f32.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/_kiss_fft_guts_f64.h`
- **Purpose:** Same internal macro/state layer for `f64`.
- **Important symbols/configuration:** `kiss_fft_f64_state`, `C_*` arithmetic macros, `KISS_FFT_F64_TMP_ALLOC`, `KISS_FFT_F64_COS/SIN`.
- **Dependencies:** `kiss_fft_f64.h` and same conditional includes as f32 variant.
- **Integration role:** Shared internal definitions for `kiss_fft_f64.c` + `kiss_fftr_f64.c`.
- **Risks:** SIMD branch uses `_mm_set1_ps` even in f64 header (float intrinsic naming) if enabled; macro misuse risks identical to f32.
- **Study notes:** Nearly text-identical to f32/s16/s32 guts; differences are typedef/macros.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/_kiss_fft_guts_s16.h`
- **Purpose:** Internal fixed-point macro/state layer for signed 16-bit FFT.
- **Important symbols/configuration:** `FIXED_POINT`-driven `FRACBITS=15`, `SAMPPROD=int32_t`, scaling/division macros.
- **Dependencies:** `kiss_fft_s16.h`; optional `CHECK_OVERFLOW` diagnostics.
- **Integration role:** Core arithmetic model for integer FFT/reFFT kernels (`kiss_fft_s16*`, `kiss_fftr_s16*`).
- **Risks:** Quantization and saturation sensitivity; repeated `C_FIXDIV` scaling impacts amplitude and round-trip expectations.
- **Study notes:** Understand fixed-point rounding (`sround`) before reasoning about numerical error.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/_kiss_fft_guts_s32.h`
- **Purpose:** Internal fixed-point macro/state layer for signed 32-bit FFT.
- **Important symbols/configuration:** `FIXED_POINT` with `FRACBITS=31`, `SAMPPROD=int64_t`, same complex macro suite.
- **Dependencies:** `kiss_fft_s32.h` and optional debug/alloca paths.
- **Integration role:** Shared arithmetic contract for `kiss_fft_s32*` and `kiss_fftr_s32*`.
- **Risks:** Overflow edge cases during intermediate multiplies if assumptions break; macro expansion obscures step-by-step behavior.
- **Study notes:** Compare with s16 to understand precision/performance tradeoffs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/fft-prelude.h`
- **Purpose:** Export/import visibility prelude for gst-fft public API.
- **Important symbols/configuration:** `GST_FFT_API` toggled by `BUILDING_GST_FFT`.
- **Dependencies:** `<gst/gst.h>` for `GST_API_EXPORT/IMPORT`.
- **Integration role:** Included by public headers to keep ABI symbol visibility consistent.
- **Risks:** Wrong build define can break symbol export on shared library builds.
- **Study notes:** Standard GStreamer pattern; low logic risk.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/fft.h`
- **Purpose:** Umbrella include for entire gst-fft typed API set.
- **Important symbols/configuration:** Includes `gstfft.h`, `gstffts16.h`, `gstffts32.h`, `gstfftf32.h`, `gstfftf64.h`.
- **Dependencies:** The five component headers.
- **Integration role:** Convenience API entrypoint for consumers.
- **Risks:** None significant; include-order collisions still depend on subheaders.
- **Study notes:** Use this for external clients unless minimizing compile dependencies.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstfft.c`
- **Purpose:** Implements shared helper `gst_fft_next_fast_length`.
- **Important symbols/configuration:** `gst_fft_next_fast_length`, calls `kiss_fft_s16_next_fast_size`.
- **Dependencies:** GLib, `gstfft.h`, `kiss_fft_s16.h`.
- **Integration role:** Provides datatype-agnostic “fast length” recommendation for all wrappers.
- **Risks:** Uses s16 backend symbol as canonical implementation; behavior coupling is intentional but indirect.
- **Study notes:** Returns even lengths for real FFT use (`2 * next_fast_size((n+1)/2)`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstfft.h`
- **Purpose:** Public common declarations (window enum + fast-length API).
- **Important symbols/configuration:** `GstFFTWindow`, `gst_fft_next_fast_length`.
- **Dependencies:** GLib, math, GStreamer core, `fft-prelude.h`.
- **Integration role:** Shared contract across typed wrappers and user code.
- **Risks:** ABI-sensitive enum; extending requires care.
- **Study notes:** Window enum is reused by all `gst_fft_*_window` functions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstfftf32.c`
- **Purpose:** GStreamer wrapper implementation for real FFT on `gfloat`.
- **Important symbols/configuration:** `_GstFFTF32 {cfg,inverse,len}`, `gst_fft_f32_new/fft/inverse_fft/free/window`.
- **Dependencies:** GLib, math, KISS internals (`_kiss_fft_guts_f32.h`, `kiss_fftr_f32.h`), common gstfft API.
- **Integration role:** Public object-like wrapper around KISS real FFT config and execution.
- **Risks:** `window` mutates integer-free path fine, but Blackman formula uses `cos((2.0*i)/len)` and `cos((4.0*i)/len)` (no `2π`) unlike other windows; possible spectral-shape inconsistency.
- **Study notes:** `new()` co-allocates wrapper + KISS cfg in one block with alignment.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstfftf32.h`
- **Purpose:** Public API for `GstFFTF32`.
- **Important symbols/configuration:** Opaque `GstFFTF32`, `GstFFTF32Complex` layout (must mirror KISS complex).
- **Dependencies:** GLib/GStreamer + `gstfft.h`.
- **Integration role:** User-facing typed function prototypes.
- **Risks:** Comment “do NOT change” signals ABI/data-layout lock with KISS types.
- **Study notes:** Frequency buffer size contract is `len/2 + 1`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstfftf64.c`
- **Purpose:** Wrapper implementation for real FFT on `gdouble`.
- **Important symbols/configuration:** `_GstFFTF64`, `gst_fft_f64_*` lifecycle/compute/window APIs.
- **Dependencies:** GLib, math, `_kiss_fft_guts_f64.h`, `kiss_fftr_f64.h`, common headers.
- **Integration role:** Double-precision variant of same wrapper architecture.
- **Risks:** Same Blackman formula inconsistency as other wrappers; doc comment references f32 function names in one block (copy-paste doc drift).
- **Study notes:** Same contiguous allocation pattern as f32 wrapper.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstfftf64.h`
- **Purpose:** Public API for `GstFFTF64`.
- **Important symbols/configuration:** Opaque `GstFFTF64`, `GstFFTF64Complex {gdouble r,i}`, API prototypes.
- **Dependencies:** GLib/GStreamer and `gstfft.h`.
- **Integration role:** External interface for 64-bit floating FFT.
- **Risks:** Struct layout must stay in sync with underlying `kiss_fft_f64_cpx`.
- **Study notes:** Mirrors f32 header almost exactly.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstffts16.c`
- **Purpose:** Wrapper implementation for signed 16-bit real FFT.
- **Important symbols/configuration:** `_GstFFTS16`, `gst_fft_s16_*` API family.
- **Dependencies:** GLib, math, `_kiss_fft_guts_s16.h`, `kiss_fftr_s16.h`, common headers.
- **Integration role:** Exposes fixed-point FFT through GStreamer-friendly API.
- **Risks:** Integer windowing multiplies `gint16` in-place by float coefficients; truncation/overflow behavior is implicit and lossy.
- **Study notes:** Doc notes inverse relationship differs (`x / nfft`) vs float wrappers (`x * nfft`) due to fixed-point scaling strategy.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstffts16.h`
- **Purpose:** Public API for `GstFFTS16`.
- **Important symbols/configuration:** Opaque `GstFFTS16`, `GstFFTS16Complex {gint16 r,i}`, function declarations.
- **Dependencies:** GLib/GStreamer + `gstfft.h`.
- **Integration role:** Declares consumer-facing integer FFT API.
- **Risks:** ABI locked to KISS complex representation.
- **Study notes:** Same lifecycle and buffer contracts as float variants.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstffts32.c`
- **Purpose:** Wrapper implementation for signed 32-bit real FFT.
- **Important symbols/configuration:** `_GstFFTS32`, `gst_fft_s32_*` APIs.
- **Dependencies:** GLib, math, `_kiss_fft_guts_s32.h`, `kiss_fftr_s32.h`, common headers.
- **Integration role:** 32-bit fixed-point wrapper counterpart to `s16`.
- **Risks:** Same integer-windowing truncation/overflow concerns and Blackman coefficient issue.
- **Study notes:** Behavior parallels s16 closely, with wider numeric headroom.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/gstffts32.h`
- **Purpose:** Public API for `GstFFTS32`.
- **Important symbols/configuration:** `GstFFTS32`, `GstFFTS32Complex {gint32 r,i}`, typed prototypes.
- **Dependencies:** GLib/GStreamer + `gstfft.h`.
- **Integration role:** Public interface for s32 FFT operations.
- **Risks:** Struct compatibility requirement with KISS internals.
- **Study notes:** Header pattern matches other typed wrappers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fft_f32.c`
- **Purpose:** Core KISS complex FFT implementation (`float`).
- **Important symbols/configuration:** Butterfly kernels `kf_bfly2/3/4/5/generic`, recursive `kf_work`, `kf_factor`, `kiss_fft_f32_alloc`, `kiss_fft_f32_stride`, `kiss_fft_f32_next_fast_size`.
- **Dependencies:** `_kiss_fft_guts_f32.h`, libc math/string, optional OpenMP.
- **Integration role:** Computational backbone used directly and by real FFT wrapper.
- **Risks:** Recursive algorithm depth/factorization complexity; temp allocation for pseudo in-place mode; OpenMP path only top-level and conditional.
- **Study notes:** Mixed-radix decomposition with optimized radices 2/3/4/5 plus generic fallback.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fft_f32.h`
- **Purpose:** Public KISS complex FFT API for `float`.
- **Important symbols/configuration:** `kiss_fft_f32_scalar`, `kiss_fft_f32_cpx`, `kiss_fft_f32_cfg`, alloc/transform/stride/cleanup/next_fast_size APIs.
- **Dependencies:** stdlib/stdio/math/string/stdint + GLib for memory macros.
- **Integration role:** Interface consumed by `kiss_fftr_f32.c` and indirectly by gst wrappers.
- **Risks:** Macro-based allocator indirection (`g_malloc/g_free`) means allocator contract tied to GLib.
- **Study notes:** `kiss_fftr_f32_next_fast_size_real` helper enforces even real-FFT lengths.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fft_f64.c`
- **Purpose:** Core KISS complex FFT implementation (`double`).
- **Important symbols/configuration:** Same kernel/allocator/factorization symbols as f32, typed for f64.
- **Dependencies:** `_kiss_fft_guts_f64.h`, optional OpenMP.
- **Integration role:** Double-precision backend for real FFT wrapper and any complex use.
- **Risks:** Same recursion/temp-buffer concerns; code duplication across types increases maintenance drift risk.
- **Study notes:** Algorithmically identical to f32 with scalar type substitution.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fft_f64.h`
- **Purpose:** Public KISS complex FFT API for `double`.
- **Important symbols/configuration:** `kiss_fft_f64_scalar`, complex type, cfg, alloc/compute APIs.
- **Dependencies:** standard headers + GLib.
- **Integration role:** Header contract for f64 backend.
- **Risks:** Same allocator coupling and macro-based behavior as other KISS headers.
- **Study notes:** Near-literal twin of f32 header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fft_s16.c`
- **Purpose:** Core fixed-point complex FFT implementation for s16.
- **Important symbols/configuration:** Same butterfly/factor/work pipeline, using fixed-point macros from guts.
- **Dependencies:** `_kiss_fft_guts_s16.h`, optional OpenMP.
- **Integration role:** Integer DSP backend for `kiss_fftr_s16` and gst s16 wrapper.
- **Risks:** Scaling (`C_FIXDIV`) at each stage and rounding can accumulate error; overflow guard optional.
- **Study notes:** Same architecture as float versions but numerical semantics differ substantially.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fft_s16.h`
- **Purpose:** Public KISS complex FFT API for s16 fixed-point.
- **Important symbols/configuration:** `kiss_fft_s16_scalar=int16_t`, `FIXED_POINT 16`, complex/cfg types, APIs.
- **Dependencies:** standard headers + GLib.
- **Integration role:** Compile-time switch that drives fixed-point macro paths in guts.
- **Risks:** `FIXED_POINT` define scope can affect included internals if mixed improperly.
- **Study notes:** Important to keep this include isolated per translation unit/type variant.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fft_s32.c`
- **Purpose:** Core fixed-point complex FFT implementation for s32.
- **Important symbols/configuration:** Same kernel stack as other `kiss_fft_*`, typed for s32 and 32-bit fixed-point.
- **Dependencies:** `_kiss_fft_guts_s32.h`, optional OpenMP.
- **Integration role:** Backend for `kiss_fftr_s32` and gst s32 wrapper.
- **Risks:** Large intermediate math relies on 64-bit products; overflow behavior still needs careful validation on edge amplitudes.
- **Study notes:** Same flow as s16 with better precision but similar scaling model.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fft_s32.h`
- **Purpose:** Public KISS complex FFT API for s32 fixed-point.
- **Important symbols/configuration:** `kiss_fft_s32_scalar=int32_t`, `FIXED_POINT 32`, core API declarations.
- **Dependencies:** standard headers + GLib.
- **Integration role:** Defines numeric mode for s32 internals.
- **Risks:** Same macro-scope/allocator coupling considerations as other KISS headers.
- **Study notes:** Pairs with `_kiss_fft_guts_s32.h` for arithmetic behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fftr_f32.c`
- **Purpose:** Real-input optimized FFT wrapper over complex f32 KISS FFT.
- **Important symbols/configuration:** `kiss_fftr_f32_state {substate,tmpbuf,super_twiddles}`, `kiss_fftr_f32_alloc`, `kiss_fftr_f32`, `kiss_fftri_f32`.
- **Dependencies:** `kiss_fftr_f32.h`, `_kiss_fft_guts_f32.h`, underlying `kiss_fft_f32`.
- **Integration role:** Used by `gstfftf32.c` as the actual transform engine for real signals.
- **Risks:** Header-level assumptions about packed even/odd decomposition are subtle; incorrect buffer sizing/order breaks symmetry constraints.
- **Study notes:** Key trick: run half-size complex FFT on packed real data, then post-process with `super_twiddles`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fftr_f32.h`
- **Purpose:** Public API for f32 real FFT wrapper.
- **Important symbols/configuration:** `kiss_fftr_f32_cfg`, alloc/forward/inverse declarations, `kiss_fftr_f32_free`.
- **Dependencies:** `kiss_fft_f32.h`.
- **Integration role:** Interface consumed by gst f32 wrapper.
- **Risks:** Include guard is generic `KISS_FTR_H` (same as other fftr headers), so including multiple `kiss_fftr_*` headers in one TU can cause accidental header suppression.
- **Study notes:** `nfft` must be even; output size is `nfft/2 + 1`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fftr_f64.c`
- **Purpose:** Real-input optimized FFT wrapper for f64.
- **Important symbols/configuration:** Same state and API pattern as f32, typed for f64.
- **Dependencies:** `kiss_fftr_f64.h`, `_kiss_fft_guts_f64.h`, `kiss_fft_f64`.
- **Integration role:** Engine behind `gstfftf64.c`.
- **Risks:** Same symmetry/postprocessing correctness sensitivity as f32.
- **Study notes:** Algorithmic clone of f32 version with scalar substitution.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fftr_f64.h`
- **Purpose:** Public API for f64 real FFT wrapper.
- **Important symbols/configuration:** `kiss_fftr_f64_cfg`, forward/inverse declarations.
- **Dependencies:** `kiss_fft_f64.h`.
- **Integration role:** Exported contract used by gst f64 wrapper.
- **Risks:** Same shared guard macro `KISS_FTR_H` collision risk.
- **Study notes:** Struct remains opaque; allocation API supports caller-provided memory.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fftr_s16.c`
- **Purpose:** Real-input optimized FFT wrapper for s16 fixed-point backend.
- **Important symbols/configuration:** `kiss_fftr_s16_state`, alloc/forward/inverse with fixed-point macros active.
- **Dependencies:** `kiss_fftr_s16.h`, `_kiss_fft_guts_s16.h`, `kiss_fft_s16`.
- **Integration role:** Engine for `gstffts16.c`.
- **Risks:** Additional quantization/rounding from fixed-point in both complex FFT and real post-processing.
- **Study notes:** Same decomposition math as float versions, but with `C_FIXDIV`/rounding at key points.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fftr_s16.h`
- **Purpose:** Public API for s16 real FFT wrapper.
- **Important symbols/configuration:** Opaque cfg and forward/inverse prototypes.
- **Dependencies:** `kiss_fft_s16.h`.
- **Integration role:** Interface consumed by gst s16 wrapper source.
- **Risks:** Same `KISS_FTR_H` guard reuse problem.
- **Study notes:** Documents expected input/output lengths explicitly.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fftr_s32.c`
- **Purpose:** Real-input optimized FFT wrapper for s32 fixed-point backend.
- **Important symbols/configuration:** `kiss_fftr_s32_state`, `kiss_fftr_s32_alloc`, `kiss_fftr_s32`, `kiss_fftri_s32`.
- **Dependencies:** `kiss_fftr_s32.h`, `_kiss_fft_guts_s32.h`, `kiss_fft_s32`.
- **Integration role:** Engine used by `gstffts32.c`.
- **Risks:** Fixed-point numeric error/overflow concerns plus symmetry correctness constraints.
- **Study notes:** Mirrors other fftr implementations with type substitutions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_fftr_s32.h`
- **Purpose:** Public API for s32 real FFT wrapper.
- **Important symbols/configuration:** cfg typedef, alloc/transform prototypes.
- **Dependencies:** `kiss_fft_s32.h`.
- **Integration role:** Header contract for s32 real FFT clients.
- **Risks:** Same guard macro collision (`KISS_FTR_H`) as all `kiss_fftr_*` headers.
- **Study notes:** Keep include order in mixed-type code under review due to guard reuse.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/kiss_version`
- **Purpose:** Provenance note for vendored KISS FFT snapshot.
- **Important symbols/configuration:** Git commit `1efe72041e00868c3c71eaf569343ee132a4fbb9`; declared local changes.
- **Dependencies:** Informational only.
- **Integration role:** Maintainer traceability for upstream sync/diffs.
- **Risks:** Manual statement can become stale if files drift beyond listed modifications.
- **Study notes:** Useful anchor when auditing divergence from upstream KISS FFT.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/fft/meson.build`
- **Purpose:** Build/install definition for `gstfft-<api_version>` library.
- **Important symbols/configuration:** `fft_sources`, `fft_headers`, library target `gstfft`, compile defs `BUILDING_GST_FFT` and `G_LOG_DOMAIN`, pkg-config generation (`gstreamer-fft-1.0`), `meson.override_dependency`.
- **Dependencies:** `gst_dep`, `libm`, project-level include dirs/args/version vars.
- **Integration role:** Connects FFT sources into GStreamer plugins-base build and exposes dependency to subprojects.
- **Risks:** Missing a source/header in arrays can silently drop functionality/API installation; ABI versioning tied to shared project vars.
- **Study notes:** Confirms only typed wrappers + KISS cores are built into this library (no extra utilities).

