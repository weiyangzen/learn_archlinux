# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiofxbasefirfilter.c

Source group: `group-024967-857d1af7129c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audioamplify.c`
- Purpose: Implements `audioamplify`, an in-place gain stage with selectable clipping behavior for raw audio.
- Important symbols/configuration: `PROP_AMPLIFICATION`, `PROP_CLIPPING_METHOD`; clipping enum (`clip`, `wrap-negative`, `wrap-positive`, `none`); `ALLOWED_CAPS` supports `S8/S16/S32/F32/F64` interleaved and non-interleaved.
- Dependencies: `GstAudioFilter` + `GstBaseTransform`; relies on `GST_AUDIO_FILTER_BPS()` for sample count and `gst_object_sync_values()` for controllable property automation.
- Integration role: Chooses a typed processing function at setup/property change (`gst_audio_amplify_set_process_function`), then applies it in `transform_ip`.
- Risks: `noclip` on integer paths can overflow/wrap by C integer conversion rules; floating `noclip` can exceed normalized [-1,1] convention; process function selection must match negotiated format.
- Study notes: Macro-generated per-type functions are the core; inspect wrap math carefully (`wrap-positive` repeatedly reflects, `wrap-negative` modular-wraps).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audioamplify.h`
- Purpose: Declares `GstAudioAmplify` type/state.
- Important symbols/configuration: Struct stores runtime gain (`amplification`), selected `process` callback, `clipping_method`, and `format`.
- Dependencies: Inherits `GstAudioFilter`.
- Integration role: Header is the ABI contract used by plugin registration and implementation.
- Risks: Internal fields are mutable across property/setup paths; wrong assumptions in external code about field stability would be unsafe.
- Study notes: Simple wrapper; behavior lives almost entirely in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiochebband.c`
- Purpose: Implements Chebyshev band-pass / band-reject IIR filter design and coefficient generation.
- Important symbols/configuration: Properties `mode`, `type` (1/2), `lower-frequency`, `upper-frequency`, `ripple`, `poles`; poles rounded up to multiple of 4.
- Dependencies: Built on `GstAudioFXBaseIIRFilter`; heavy use of math (`sin/cos/tan/asinh/sinh/cosh`) and gain normalization via `gst_audio_fx_base_iir_filter_calculate_gain`.
- Integration role: On setup and property changes, regenerates coefficients and pushes them into base IIR engine.
- Risks: Numerical instability/noise at high pole counts or extreme bands; mutates frequencies by clipping to [0, Nyquist]; coefficient regen under lock may still produce audible discontinuities.
- Study notes: `generate_biquad_coefficients` handles analog prototype + bilinear transform + lowpass→band transform; then cascades sections into full polynomial.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiochebband.h`
- Purpose: Declares `GstAudioChebBand` state.
- Important symbols/configuration: Stores mode/type/poles/band/ripple and a mutex.
- Dependencies: Inherits `GstAudioFXBaseIIRFilter`.
- Integration role: Exposes controllable parameters backing runtime coefficient regeneration.
- Risks: Shared mutable state requires lock discipline (implemented in `.c`).
- Study notes: Minimal; key is inheritance from reusable IIR base.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiocheblimit.c`
- Purpose: Implements Chebyshev low-pass / high-pass filter.
- Important symbols/configuration: Properties `mode`, `type`, `cutoff`, `ripple`, `poles`; poles rounded to even (`GST_ROUND_UP_2`).
- Dependencies: Uses `GstAudioFXBaseIIRFilter` for runtime filtering and coefficient storage.
- Integration role: Recomputes coefficients on property/setup changes; pushes unity/zero transfer fallback when cutoff invalid/extreme.
- Risks: Same high-order numeric sensitivity as band variant; abrupt parameter changes regenerate filter immediately and may click; edge handling maps to all-pass/all-stop behaviors.
- Study notes: Similar math pipeline as band filter but lower-order section form and lowpass/highpass frequency transform.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiocheblimit.h`
- Purpose: Declares `GstAudioChebLimit`.
- Important symbols/configuration: Holds mode/type/poles/cutoff/ripple plus lock.
- Dependencies: Extends `GstAudioFXBaseIIRFilter`.
- Integration role: Data container for the low/high-pass implementation.
- Risks: Runtime property writes must stay synchronized with processing thread.
- Study notes: Parallel structure to `audiochebband.h`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiodynamic.c`
- Purpose: Implements compressor/expander with hard-knee or soft-knee transfer curves.
- Important symbols/configuration: Properties `characteristics`, `mode`, `threshold`, `ratio`; supports only `S16` and `F32`.
- Dependencies: `GstAudioFilter` in-place transform; uses function-table dispatch (`process_functions`) by mode/knee/format.
- Integration role: Lightweight dynamics processor in audiofx plugin; property automation synced per buffer timestamp.
- Risks: No attack/release (TODO), so behavior is purely sample-instant and can sound harsh; threshold/ratio corner cases rely on checks/asserts; float path intentionally allows >1.0 intermediate values.
- Study notes: Soft-knee paths derive quadratic polynomials to ensure slope continuity at threshold/zero points.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiodynamic.h`
- Purpose: Declares `GstAudioDynamic`.
- Important symbols/configuration: Runtime fields: selected `process`, `characteristics`, `mode`, `threshold`, `ratio`.
- Dependencies: Inherits `GstAudioFilter`.
- Integration role: Defines per-instance DSP control state consumed by transform functions.
- Risks: No explicit lock around fields; relies on normal GStreamer object/property concurrency model.
- Study notes: Process callback signature uses raw bytes (`guint8*`) cast in implementation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audioecho.c`
- Purpose: Implements echo/reverb with configurable delay/intensity/feedback and optional surround-channel pure-delay mode.
- Important symbols/configuration: Properties `delay`, `max-delay`, `intensity`, `feedback`, `surround-delay`, `surround-mask`; formats `F32/F64`, interleaved only.
- Dependencies: `GstAudioFilter` + mutex-protected ring buffer; uses time scaling helpers (`gst_util_uint64_scale`).
- Integration role: Allocates delay buffer lazily in `transform_ip`, processes in-place per sample/frame, supports channel-selective delay behavior.
- Risks: Buffer size grows with `max-delay * rate * bpf`; changing `max-delay` forbidden in PAUSED/PLAYING; no explicit saturation in output writeback (float/double expected).
- Study notes: `TRANSFORM_FUNC` macro contains two modes: normal echo path and surround-mask path where marked channels are delayed-only.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audioecho.h`
- Purpose: Declares `GstAudioEcho` runtime and buffer state.
- Important symbols/configuration: Delay params, mode flags, process callback, ring-buffer pointers/sizes, mutex.
- Dependencies: Inherits `GstAudioFilter`.
- Integration role: Holds all mutable DSP state needed by streaming thread.
- Risks: Large `guint` size fields can limit extreme delay on some platforms.
- Study notes: Struct shows clear separation between public properties and private buffering internals.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiofirfilter.c`
- Purpose: Implements generic user-configurable FIR filter front-end over base FIR engine.
- Important symbols/configuration: Properties `kernel` (`GValueArray` doubles) and `latency`; signal `rate-changed`.
- Dependencies: Extends `GstAudioFXBaseFIRFilter`; uses deprecated GLib `GValueArray` API (deprecation warnings suppressed).
- Integration role: Converts boxed kernel property into `gdouble*` and forwards to `gst_audio_fx_base_fir_filter_set_kernel`.
- Risks: `GValueArray` deprecation/maintenance burden; property updates from streaming-sensitive contexts can stall while reconfiguring.
- Study notes: `setup` emits `rate-changed` when negotiated sample rate changes so apps can recalc kernels.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiofirfilter.h`
- Purpose: Declares `GstAudioFIRFilter`.
- Important symbols/configuration: Stores property-level `kernel` (`GValueArray*`) and `latency`; class exposes `rate_changed` callback.
- Dependencies: Inherits `GstAudioFXBaseFIRFilter`.
- Integration role: Public API for applications setting custom FIR coefficients.
- Risks: External users must supply valid kernel/latency semantics.
- Study notes: Thin wrapper over the base FIR class.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiofx.c`
- Purpose: Plugin entrypoint registering all audiofx elements.
- Important symbols/configuration: `plugin_init` calls `GST_ELEMENT_REGISTER(...)` for panorama/invert/karaoke/amplify/dynamic/cheb/iir/wsinc/fir/echo/scaletempo/stereo.
- Dependencies: GStreamer plugin API (`GST_PLUGIN_DEFINE`).
- Integration role: Central factory registration; determines which elements become available under `audiofx` plugin.
- Risks: Uses `ret |= ...`; this pattern can mask per-element failure detail and depends on macro return semantics.
- Study notes: Good map of module composition and load-time wiring.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiofxbasefirfilter.c`
- Purpose: Core FIR engine with two execution modes: direct time-domain convolution and FFT overlap-save.
- Important symbols/configuration: `FFT_THRESHOLD`=32; properties `low-latency` and `drain-on-changes`; selectable process funcs by format/channels/mode.
- Dependencies: `GstAudioFilter`, `GstBaseTransform`, `gstfft` (`GstFFTF64`), extensive buffer/timestamp bookkeeping.
- Integration role: Shared backend used by `audiofirfilter` (and potentially other FIR-based elements) for kernel application, latency handling, EOS residue draining.
- Risks: Complex state machine around residue and discontinuities; memory and CPU cost can spike with large kernels; `drain-on-changes` note indicates incomplete support for drainless kernel-length changes.
- Study notes: Key functions are `gst_audio_fx_base_fir_filter_set_kernel`, `..._transform`, and `..._push_residue`; understand latency math (`nsamples_in/out`, pre-latency drop) first.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiofxbasefirfilter.h`
- Purpose: Declares FIR base class API/state.
- Important symbols/configuration: Kernel/time-domain and frequency-domain buffers, process callback, latency flags, counters, mutex.
- Dependencies: Requires `gst/fft/gstfftf64.h`.
- Integration role: ABI for FIR subclasses to set kernels and push residue.
- Risks: Large mutable internal surface; incorrect subclass usage can desync timestamp/sample accounting.
- Study notes: Header documents intent of many internal fields; useful for tracing transform logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiofxbaseiirfilter.c`
- Purpose: Generic IIR filtering engine for float/double interleaved audio with per-channel history.
- Important symbols/configuration: Coefficient setters (`a`,`b` arrays), gain evaluator, per-channel circular histories (`x`,`y`), in-place `transform_ip`.
- Dependencies: `GstAudioFilter`/`GstBaseTransform`; math for gain calculation.
- Integration role: Backend for designed filters (`audiocheblimit`, `audiochebband`) and generic `audioiirfilter`.
- Risks: If coefficients absent, transform errors; stability entirely depends on caller-provided coefficients; lock covers processing and updates, so long updates can block stream thread.
- Study notes: `process()` implements standard direct-form difference equation using circular buffers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiofxbaseiirfilter.h`
- Purpose: Declares IIR base class and API.
- Important symbols/configuration: `gst_audio_fx_base_iir_filter_set_coefficients`, `..._calculate_gain`, channel context struct.
- Dependencies: GStreamer audio/base types.
- Integration role: Shared contract for IIR subclasses and coefficient designers.
- Risks: Public setter takes ownership of raw allocated arrays; callers must pass heap allocations compatible with `g_free`.
- Study notes: Minimal but critical for ownership and processing model understanding.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audioiirfilter.c`
- Purpose: Generic custom-IIR element exposing direct coefficient properties.
- Important symbols/configuration: Properties `a` and `b` (`GValueArray`), signal `rate-changed`.
- Dependencies: Extends `GstAudioFXBaseIIRFilter`; uses deprecated `GValueArray`.
- Integration role: User/application-defined IIR front-end for the base IIR runtime.
- Risks: No coefficient validation for stability/normalization; invalid arrays can produce unstable output or silence.
- Study notes: On setup, emits `rate-changed` if sample rate changed, enabling dynamic coefficient recomputation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audioiirfilter.h`
- Purpose: Declares `GstAudioIIRFilter` wrapper.
- Important symbols/configuration: Stores boxed coefficient arrays and class callback for rate change.
- Dependencies: Inherits `GstAudioFXBaseIIRFilter`.
- Integration role: API surface for custom IIR pipelines.
- Risks: Same deprecation caveat (`GValueArray`) and coefficient correctness burden on caller.
- Study notes: Very similar pattern to `audiofirfilter.h`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audioinvert.c`
- Purpose: Implements sample inversion with blend amount (`degree`).
- Important symbols/configuration: Property `degree` [0..1], caps `S16/F32`.
- Dependencies: In-place `GstAudioFilter`; per-format process function selected in setup.
- Integration role: Simple polarity/inversion effect in audiofx chain; passthrough enabled at degree 0.
- Risks: Integer path uses `-1 - sample` mapping (not pure negate due to asymmetric two’s complement range), which may surprise; no clipping issues on float path but amplitude may change as expected by blend.
- Study notes: Fast, stateless DSP; easy baseline for testing buffer/timestamp sync patterns used by other effects.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audioinvert.h`
- Purpose: Declares `GstAudioInvert`.
- Important symbols/configuration: Stores `degree` and `process` function pointer.
- Dependencies: Inherits `GstAudioFilter`.
- Integration role: Type metadata + instance state for invert effect.
- Risks: None beyond generic process pointer validity after setup.
- Study notes: Straightforward header.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiokaraoke.c`
- Purpose: Implements center-channel attenuation (“vocal removal”) for stereo streams.
- Important symbols/configuration: Properties `level`, `mono-level`, `filter-band`, `filter-width`; fixed stereo caps (`channels=2`, mask `0x3`).
- Dependencies: `GstAudioFilter`; maintains simple IIR-like band filter coefficients (`A/B/C`, `y1/y2`) for mono center extraction.
- Integration role: Processes L/R pairs to suppress center and optionally re-inject filtered mono content.
- Risks: Stateful filter (`y1/y2`) is shared per stream, so abrupt parameter changes reset characteristics; only works for stereo-centered vocals and may degrade non-centered mixes.
- Study notes: `update_filter` computes coefficients from sample rate; transform does center extraction + subtraction + mono overlay.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiokaraoke.h`
- Purpose: Declares karaoke element state.
- Important symbols/configuration: User properties, derived filter coeffs/history, process callback.
- Dependencies: Inherits `GstAudioFilter`.
- Integration role: Holds DSP state required by karaoke transform.
- Risks: Coefficient/history fields are mutable without explicit lock (standard single-stream usage assumed).
- Study notes: Header clarifies internal mini-filter variables used by vocal-removal math.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiopanorama.c`
- Purpose: Stereo panning element that converts mono→stereo or rebalances stereo, with psychoacoustic or simple mode.
- Important symbols/configuration: Properties `panorama` (-1..1), `method`; asymmetric caps transform (sink allows 1/2ch, src fixed 2ch).
- Dependencies: Inherits `GstBaseTransform` directly (not `GstAudioFilter`); depends on ORC-generated kernels (`audiopanoramaorc.h`) with memcpy/memset fallback.
- Integration role: Negotiates caps, chooses process function by input channels/format/method, writes stereo output buffer.
- Risks: Psychoacoustic center uses 0.5/0.5 split (comment notes -3 dB ideal not used); format/channel assumptions enforced by setup.
- Study notes: Function table `panorama_process_functions[channels][format][method]` is the dispatch core.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audiofx/audiopanorama.h`
- Purpose: Declares panorama element.
- Important symbols/configuration: `GstAudioPanoramaMethod` enum, `panorama` value, selected process callback, cached `GstAudioInfo`.
- Dependencies: Extends `GstBaseTransform`.
- Integration role: Defines per-instance negotiation + processing state for stereo positioning.
- Risks: Process pointer must be set via successful caps negotiation before transform.
- Study notes: Distinct from many peers by using base transform with custom caps transformation.

