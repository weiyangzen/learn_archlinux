# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/audio-resampler-macros.h

Source group: `group-024738-4e0bfca51e4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/TODO`
- **Purpose:** Backlog for legacy audio base class behavior in `gst/audio`.
- **Important items:** `GstBaseAudioSink` caps parsing into ringbuffer spec, seek/query/convert support, `getrange` scheduling, resampling, calibration, pause/play ringbuffer behavior.
- **Integration role:** Signals gaps in sink/ringbuffer lifecycle correctness (state transitions and buffering semantics).
- **Risks:** Items imply known behavioral debt in pause/resume responsiveness, channel layout parsing (surround), and timing/calibration accuracy.
- **Study notes:** Useful as historical context when debugging sink timing/state bugs; not executable but highlights design intent.

## FILE: `.../audio-buffer.c`
- **Purpose:** Map/unmap `GstBuffer` audio payloads into `GstAudioBuffer` with planar/interleaved handling.
- **Important symbols:** `gst_audio_buffer_map()`, `gst_audio_buffer_unmap()`, internal `gst_audio_buffer_unmap_internal()`.
- **Configuration/behavior:** Enforces layout consistency with `GstAudioMeta`; uses meta info if present; supports per-plane mapping for non-interleaved data; small-stack optimization for up to 8 planes.
- **Dependencies:** `GstBuffer`, `GstAudioInfo`, `GstAudioMeta`, `gst_buffer_find_memory`, `gst_buffer_map_range`.
- **Integration role:** Core utility for safe channel-plane access used by higher-level converters/elements.
- **Risks:** Non-interleaved path assumes each channel fits resolvable memory range; mismatched `info` vs meta only logs critical then proceeds with meta, which can hide caller mistakes.
- **Study notes:** Unmap is idempotent by design (supports auto-cleanup patterns); check `meta->samples` validation when tracing size-related failures.

## FILE: `.../audio-buffer.h`
- **Purpose:** Public API/type for mapped audio buffer representation.
- **Important symbols:** `GstAudioBuffer` struct, `GST_AUDIO_BUFFER_INIT`, `gst_audio_buffer_map/unmap`, access macros (`GST_AUDIO_BUFFER_*`).
- **Configuration details:** Plane size macro derives from samples, stride, channels, planes; includes private inline storage for up to 8 planes/maps.
- **Dependencies:** `gst/audio/audio.h`, `GstAudioInfo`, `GstMapInfo`.
- **Integration role:** ABI surface used by plugins/libs needing direct sample-plane pointers.
- **Risks:** Macro-based access has minimal runtime safety; callers must respect layout/plane counts.
- **Study notes:** Auto-cleanup hook (`G_DEFINE_AUTO_CLEANUP_CLEAR_FUNC`) pairs with permissive unmap behavior.

## FILE: `.../audio-channel-mixer.c`
- **Purpose:** Builds channel conversion matrices and performs sample mixing across channel counts/layouts/formats.
- **Important symbols:** `GstAudioChannelMixer`, `gst_audio_channel_mixer_new[_with_matrix]()`, `gst_audio_channel_mixer_samples()`, matrix fill helpers, sparse mixer path.
- **Configuration/algorithms:**  
  - Auto matrix generation via identical/compatible/“others” channel heuristics + normalization.  
  - Virtual input detection for special mono/alternating L/R multi-channel input patterns.  
  - Dense vs sparse execution selected by nonzero density threshold (`0.5`).  
  - Supports S16/S32/F32/F64 and interleaved/planar combinations via macro-generated kernels.
- **Dependencies:** `GstAudioChannelPosition`, `GstAudioFormatInfo`, GLib alloc/logging, `gst_audio_format_info_fill_silence`.
- **Integration role:** Channel-mix stage inside `GstAudioConverter`; also reusable standalone.
- **Risks:** Heuristic matrix rules may not match all psychoacoustic expectations; passthrough check requires exact float equality; sparse cutoff is fixed and workload-dependent.
- **Study notes:** Key performance branch is sparse vs dense and integer fixed-point (`PRECISION_INT=10`) path.

## FILE: `.../audio-channel-mixer.h`
- **Purpose:** Public mixer API and flags.
- **Important symbols:** `GstAudioChannelMixerFlags` (non-interleaved in/out, unpositioned in/out), constructor/free, passthrough check, `samples` mixing entrypoint.
- **Dependencies:** `gst/gst.h`, `gst/audio/audio.h`.
- **Integration role:** Contract consumed by `audio-converter` and potential custom elements.
- **Risks:** Opaque type hides internals; misuse mainly through wrong channel positions/flags.
- **Study notes:** `new_with_matrix()` allows caller-supplied matrix ownership transfer.

## FILE: `.../audio-channels.c`
- **Purpose:** Channel-position validation, reordering, mask conversions, and stringification utilities.
- **Important symbols:** `gst_audio_reorder_channels*`, `gst_audio_buffer_reorder_channels`, `gst_audio_get_channel_reorder_map`, `gst_audio_channel_positions_{to,from}_mask`, `gst_audio_channel_get_fallback_mask`.
- **Configuration/behavior:**  
  - Canonical `default_channel_order[64]`.  
  - Supports interleaved data reorder by byte-copy per frame; non-interleaved buffers reorder via `GstAudioMeta` offsets.  
  - Special handling for mono/stereo and unpositioned (`NONE`) semantics.
- **Dependencies:** `GstAudioMeta`, `GstBuffer` mapping, `GstAudioFormatInfo`.
- **Integration role:** Shared canonical channel semantics underpinning `GstAudioInfo` and mix/reorder operations.
- **Risks:** Reorder assumes interleaved memory in data path APIs; invalid/partial masks can degrade to warnings; max 64-channel constraints.
- **Study notes:** Good reference for channel-mask edge cases and validity rules enforced across library.

## FILE: `.../audio-channels.h`
- **Purpose:** Defines `GstAudioChannelPosition` enum and channel utility API.
- **Important symbols:** Full position enum (including top-surround since 1.26), mask macro, reorder/validation/mask APIs.
- **Dependencies:** `gst/audio/audio.h`.
- **Integration role:** Foundational header for all channel-layout-aware audio code.
- **Risks:** Special semantics for `MONO`/`NONE`/`INVALID` are easy to misuse if callers treat all enum values uniformly.
- **Study notes:** Header docs encode negotiation constraints around channel masks and allowed special cases.

## FILE: `.../audio-converter.c`
- **Purpose:** Orchestrates full audio conversion pipeline: unpack, optional format convert, channel mix, resample, quantize, layout change, pack.
- **Important symbols:** `GstAudioConverter`, `gst_audio_converter_new/free/reset`, `gst_audio_converter_samples/convert`, `update_config/get_config`, pipeline chain builders (`chain_*`).
- **Configuration:** Uses `GstStructure` options (`resampler-method`, `dither`, `noise-shaping`, `mix-matrix`, etc.); supports variable-rate updates.
- **Dependencies:** `audio-channel-mixer`, `audio-resampler`, `audio-quantize`, `gstaudiopack` ORC helpers, `GstAudioInfo`.
- **Integration role:** Central conversion engine for elements needing robust format/rate/channel transformations.
- **Risks:**  
  - Unpositioned channel-count changes rejected unless explicit matrix provided.  
  - In-place behavior depends on chain/allocator decisions and writable input flag.  
  - Endian-only fast path limited to matching depth/width + no resampler/layout changes.
- **Study notes:** Read `gst_audio_converter_new()` optimization section for passthrough/endian/resample-only shortcuts.

## FILE: `.../audio-converter.h`
- **Purpose:** Public API/config contract for converter object.
- **Important symbols:** Option keys (`GST_AUDIO_CONVERTER_OPT_*`), `GstAudioConverterFlags`, lifecycle and conversion APIs.
- **Dependencies:** `gst/gst.h`, `gst/audio/audio.h`.
- **Integration role:** Stable interface used by plugins/elements to instantiate conversion behavior and tune quality/perf.
- **Risks:** Mix-matrix must match output-rows/input-cols convention; misconfiguration may fail at construction.
- **Study notes:** `supports_inplace()` and `is_passthrough()` are intended for base-transform optimization decisions.

## FILE: `.../audio-format.c`
- **Purpose:** Implements audio format registry and core format utilities (string mapping, silence fill, raw formats/caps generation).
- **Important symbols:** static `formats[]` table, pack/unpack implementations, `gst_audio_format_{from,to}_string`, `gst_audio_format_get_info`, `gst_audio_make_raw_caps`.
- **Configuration/algorithms:**  
  - Endianness-dependent macro aliasing to ORC routines.  
  - Supports many PCM variants including 20-bit-in-32 (since 1.28).  
  - Silence-fill optimized by bytes-per-sample path.
- **Dependencies:** `gstaudiopack.h`, optional ORC (`orc_memset`, audio_orc_*), `GstValue` parsing.
- **Integration role:** Base metadata/functionality all higher audio layers rely on for packing semantics and caps.
- **Risks:** Large macro-driven code is hard to audit; correctness sensitive to endian/width/depth combinations.
- **Study notes:** `GST_AUDIO_FORMATS_ALL` ordering and `generate_raw_audio_formats()` govern raw-format preference lists.

## FILE: `.../audio-format.h`
- **Purpose:** Declares `GstAudioFormat` enum, `GstAudioFormatInfo`, pack/unpack contracts, and related macros.
- **Important symbols:** `GstAudioFormat`, `GstAudioFormatInfo`, `GST_AUDIO_FORMATS_ALL`, `GST_AUDIO_CAPS_MAKE`, `gst_audio_format_info_fill_silence`.
- **Configuration details:** Native-endian aliases (`_NE/_OE`), flags (`INTEGER/FLOAT/SIGNED/UNPACK`), canonical ranges for caps macros.
- **Dependencies:** `gst/audio/audio.h`.
- **Integration role:** Type-level backbone for format negotiation and conversion internals.
- **Risks:** ABI-sensitive enum ordering (`GST_AUDIO_FORMAT_LAST` comment warns to update on additions).
- **Study notes:** Docs clarify depth vs width distinction, critical for quantization/packing logic.

## FILE: `.../audio-info.c`
- **Purpose:** `GstAudioInfo` lifecycle, caps conversion, format conversion among bytes/time/frames, equality checks.
- **Important symbols:** `gst_audio_info_{init,set_format,from_caps,to_caps,convert,is_equal}`, boxed type helpers.
- **Configuration/behavior:**  
  - `from_caps()` enforces fixed caps and parses layout/format/rate/channels/mask.  
  - Defaults mono/stereo positions when mask absent in those cases.  
  - Tracks unpositioned channels via `GST_AUDIO_FLAG_UNPOSITIONED`.
- **Dependencies:** `audio.h` umbrella, channel helpers, `GstCaps/GstStructure`.
- **Integration role:** Canonical parse/serialize bridge between caps negotiation and internal audio processing structs.
- **Risks:** Missing channel-mask for >2 raw channels is treated as error; inconsistencies between flags and positions generate warnings on `to_caps()`.
- **Study notes:** `convert()` is the utility for `GST_QUERY_CONVERT`-style transformations using `bpf` and `rate`.

## FILE: `.../audio-info.h`
- **Purpose:** Public declaration of `GstAudioInfo` and helper macros/APIs.
- **Important symbols:** `GstAudioFlags`, `GstAudioInfo` fields/macros (`FORMAT`, `RATE`, `BPF`, `IS_UNPOSITIONED`, etc.), creation/parse/convert APIs.
- **Dependencies:** `gst/audio/audio.h`, `GstAudioFormatInfo`.
- **Integration role:** Common metadata carrier between pipeline negotiation and processing functions.
- **Risks:** Validity macro requires nonzero `rate/channels/bpf`; direct struct access still possible so callers can violate invariants.
- **Study notes:** Position array fixed at 64, matching constraints in channel utilities.

## FILE: `.../audio-prelude.h`
- **Purpose:** Export/import visibility prelude for gst-audio library symbols.
- **Important symbols:** `GST_AUDIO_API` maps to `GST_API_EXPORT` when `BUILDING_GST_AUDIO`, otherwise import.
- **Dependencies:** `gst/gst.h`, `config.h`-driven build define.
- **Integration role:** Ensures correct symbol visibility across shared library build/consumption.
- **Risks:** Mis-set `BUILDING_GST_AUDIO` can break symbol export behavior.
- **Study notes:** Minimal but essential for ABI/link correctness.

## FILE: `.../audio-quantize.c`
- **Purpose:** Quantization stage for S32 intermediate samples with optional dithering and noise shaping.
- **Important symbols:** `GstAudioQuantize`, `gst_audio_quantize_new/free/reset/samples`, quantize kernels (`*_none_none`, `*_dither_*`), PRNG helpers.
- **Configuration/algorithms:**  
  - Dither modes: none/RPDF/TPDF/TPDF_HF.  
  - Noise shaping modes: error feedback/simple/medium/high with fixed coefficient sets.  
  - Quantizer treated efficiently when power-of-two (`shift/mask/bias` path).
- **Dependencies:** ORC helper funcs (`audio_orc_int_*`), `gstaudiopack.h`, math/glib.
- **Integration role:** Used by converter when reducing depth from S32 to smaller integer depth.
- **Risks:** Stateful buffers (`error_buf`, random history) require reset between streams to avoid cross-stream artifacts; coefficient tuning is static.
- **Study notes:** Non-interleaved mode changes stride/blocks; saturation macro `ADDSS` protects overflow during error accumulation.

## FILE: `.../audio-quantize.h`
- **Purpose:** Public API and enums for dithering/noise-shaping quantizer.
- **Important symbols:** `GstAudioDitherMethod`, `GstAudioNoiseShapingMethod`, `GstAudioQuantizeFlags`, constructor and processing APIs.
- **Dependencies:** `gst/gst.h`, `gst/audio/audio.h`.
- **Integration role:** Exposes quantization controls consumed by converter configuration.
- **Risks:** API permits many method combinations; behavior quality/perf tradeoff must be chosen by caller.
- **Study notes:** Constructor requires format/channels/quantizer alignment with intended intermediate representation.

## FILE: `.../audio-resampler-macros.h`
- **Purpose:** Macro framework declaring/defining typed resampler kernels and tap-fetch function signatures.
- **Important symbols:** `MAKE_RESAMPLE_FUNC*`, `DECL_GET_TAPS_*`, SSE feature fallback defines for MSVC.
- **Configuration/behavior:** Generates per-type/per-interpolation/per-channel/arch functions; maintains sample index/phase and compacts unconsumed input with `memmove`.
- **Dependencies:** `audio-resampler-private.h`, inner-product and tap functions supplied elsewhere.
- **Integration role:** Compile-time codegen layer used by resampler implementation for performance-specialized kernels.
- **Risks:** Macro complexity increases maintenance/debug cost; correctness tightly coupled to external macro/function contracts.
- **Study notes:** Helpful entry point for understanding how per-arch resampler variants are assembled.

