# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/huffman_consts.h

Source group: `group-024495-fe0bbf4b5137`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/common.c`
- **Purpose:** Shared codec initialization and rate-control logic used by both encoder and decoder.
- **Important symbols/config:** Global tables (`expected_bits_table`, `vector_dimension`, `dead_zone`, `max_bin`, `step_size`), runtime-derived arrays (`standard_deviation`, `region_power_table_boundary`, `step_size_inverse`), `siren_init()`, `categorize_regions()`, `GetSirenCodecInfo()`.
- **Dependencies/integration:** Calls `siren_dct4_init()` and `siren_rmlt_init()`; `GetSirenCodecInfo()` defines frame geometry/bit budget consumed by `encoder.c` and `decoder.c`.
- **Risks:** Global mutable state + one-time init flag are not thread-safe; many hardcoded magic constants; strict sample-rate mapping can reject unexpected inputs.
- **Study notes:** `categorize_regions()` is the key bit-allocation heuristic (offset search + category balance list).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/common.h`
- **Purpose:** Core shared declarations: WAV header structs, codec globals, helper APIs, endian conversion macros.
- **Important symbols/config:** `SirenWavHeader`, `PCMWavHeader`, chunk IDs (`RIFF_ID`, `WAVE_ID`, etc.), endian macros `ME_TO_LE*`/`ME_FROM_LE*`.
- **Dependencies/integration:** Included by encoder/decoder/huffman for shared constants and state.
- **Risks:** Struct layout assumes expected packing/ABI; endian macros rely on `__BIG_ENDIAN__` compile-time correctness.
- **Study notes:** This file is the contract between pure codec logic and container/header bookkeeping.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/dct4.c`
- **Purpose:** DCT-IV implementation specialized for Siren block sizes (320/640).
- **Important symbols/config:** Precomputed `dct_core_320/640`, trigonometric stage tables (`dct_table_*`), `siren_dct4_init()`, `siren_dct4()`.
- **Dependencies/integration:** Used by `rmlt.c` for forward/inverse transform stages.
- **Risks:** Initialization is global and unsynchronized; no explicit guard for unsupported `dct_length` (falls into 320-path behavior).
- **Study notes:** Algorithm is staged butterfly + small 10-point core transforms, then twiddle recombination.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/dct4.h`
- **Purpose:** Public interface for DCT module.
- **Important symbols/config:** `siren_dct4_init()`, `siren_dct4(float *Source, float *Destination, int dct_length)`.
- **Dependencies/integration:** Included by `encoder.h`/`decoder.h` via `siren7.h`.
- **Risks:** API does not expose valid-length constraints (implicitly 320/640).
- **Study notes:** Thin header; all behavior/limits live in `dct4.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/decoder.c`
- **Purpose:** Stateful Siren7 frame decoder (40-byte compressed frame -> 320 PCM samples / 640 bytes).
- **Important symbols/config:** `Siren7_NewDecoder`, `Siren7_DecodeFrame`, backup concealment buffer, checksum validation logic, WAV header counters.
- **Dependencies/integration:** Uses `GetSirenCodecInfo`, bitstream functions (`set_bitstream`, `next_bit`), envelope/vector decode, and `siren_rmlt_decode_samples`.
- **Risks:** No malloc null-check; global bitstream state in huffman path is non-reentrant; clipping path uses `(short)32768` cast trick; hard assumption of 20 input words.
- **Study notes:** Error concealment strategy is “reuse previous good coefficients, then clear backup”.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/decoder.h`
- **Purpose:** Decoder type and API declaration.
- **Important symbols/config:** `struct stSirenDecoder` with `context[320]`, `backup_frame[320]`, four `dw*` pseudo-random state integers.
- **Dependencies/integration:** Includes transform/huffman/common headers; consumed by plugin decoder wrapper.
- **Risks:** Comment implies 16k-only compatibility while constructor accepts sample rate parameter.
- **Study notes:** `dw*` fields feed noise fill in low-bitrate categories.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/encoder.c`
- **Purpose:** Stateful Siren7 encoder (320 PCM samples / 640 bytes -> 40-byte compressed frame).
- **Important symbols/config:** `Siren7_NewEncoder`, `Siren7_EncodeFrame`, region power coding, rate control, checksum insertion, bit-packing loops.
- **Dependencies/integration:** Calls `siren_rmlt_encode_samples`, `compute_region_powers`, `categorize_regions`, `quantize_mlt`.
- **Risks:** No malloc null-check; heavy manual bit-packing is error-prone; fixed WAV header fields (16k, mono, block 40) despite runtime sample_rate field.
- **Study notes:** `rate_control` is derived after iterative quantization to fit target `number_of_available_bits`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/encoder.h`
- **Purpose:** Encoder type and API declaration.
- **Important symbols/config:** `struct stSirenEncoder` with `context[320]`; APIs `Siren7_NewEncoder`, `Siren7_EncodeFrame`.
- **Dependencies/integration:** Included by `siren7.h`; used by GStreamer encoder element.
- **Risks:** Header comment suggests strict 16k use, but function signature permits arbitrary rate.
- **Study notes:** Minimal state vs decoder (no concealment state).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/gstsiren.c`
- **Purpose:** GStreamer plugin entrypoint registering Siren encoder/decoder elements.
- **Important symbols/config:** `plugin_init()`, `GST_PLUGIN_DEFINE`, `GST_ELEMENT_REGISTER(sirendec/sirenenc)`.
- **Dependencies/integration:** Bridges this codec library into gst-plugin discovery/loading.
- **Risks:** Description string mentions payloader/depayloader, but only encoder/decoder are registered here.
- **Study notes:** `ret |= ...` relies on boolean-or accumulation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/gstsiren.h`
- **Purpose:** Base type macro/header for a `GstBaseTransform`-derived Siren class.
- **Important symbols/config:** `GST_TYPE_SIREN`, cast/check macros, `GstSiren`/`GstSirenClass`.
- **Dependencies/integration:** Shared GObject-style typing support.
- **Risks:** `GST_IS_SIREN_CLASS(obj)` macro references `klass` instead of `obj` (macro bug if used).
- **Study notes:** Appears mostly legacy/common type scaffolding; actual elements are in separate enc/dec classes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/gstsirendec.c`
- **Purpose:** `GstAudioDecoder` element wrapping `Siren7_DecodeFrame`.
- **Important symbols/config:** Caps: sink `audio/x-siren,dct-length=320`, src `audio/x-raw,S16LE,16000,1`; frame size contract 40->640.
- **Dependencies/integration:** Owns `SirenDecoder` instance lifecycle in `start/stop`; uses base-class parse/finish APIs.
- **Risks:** `parse()` returns `GST_FLOW_EOS` when `<40` bytes available (can be problematic for buffering semantics); treats multi-frame output as one finished frame count.
- **Study notes:** Frame loop itself is straightforward and checks decode return code per subframe.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/gstsirendec.h`
- **Purpose:** Decoder element type declaration.
- **Important symbols/config:** `GstSirenDec` contains `SirenDecoder decoder` protected by stream lock.
- **Dependencies/integration:** GStreamer audio decoder base + local codec API.
- **Risks:** None obvious in header itself.
- **Study notes:** Locking note indicates expected single-stream serialized access.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/gstsirenenc.c`
- **Purpose:** `GstAudioEncoder` element wrapping `Siren7_EncodeFrame`.
- **Important symbols/config:** Caps: sink `audio/x-raw,S16LE,16000,1`, src `audio/x-siren,dct-length=320`; frame size contract 640->40.
- **Dependencies/integration:** Owns `SirenEncoder`, configures fixed 320-sample frame requirements via base-class setters.
- **Risks:** `gst_buffer_map(out_buf, ..., GST_MAP_READ)` but output is written through `out_data` (likely mapping flag bug); strict `size % 640 == 0` assumption.
- **Study notes:** Uses `finish_frame(..., -1)` to indicate all consumed samples are encoded.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/gstsirenenc.h`
- **Purpose:** Encoder element type declaration.
- **Important symbols/config:** `GstSirenEnc` holds `SirenEncoder encoder`.
- **Dependencies/integration:** GStreamer audio encoder base + codec API.
- **Risks:** None obvious in header itself.
- **Study notes:** Symmetric counterpart to decoder header.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/huffman.c`
- **Purpose:** Envelope coding/decoding, MLT quantization/dequantization, and bitstream traversal.
- **Important symbols/config:** `set_bitstream/next_bit`, `compute_region_powers`, `decode_envelope`, `quantize_mlt`, `decode_vector`, helper `huffman_vector`, noise generator `get_dw`.
- **Dependencies/integration:** Pulls large static codebooks from `huffman_consts.h`; called by both encoder and decoder.
- **Risks:** Bitstream cursor is file-static global (not thread-safe/reentrant across concurrent decodes); many tightly-coupled table index assumptions.
- **Study notes:** Category 5/6/7 decoding includes synthetic noise fill for sparse/highly quantized regions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/huffman.h`
- **Purpose:** Huffman/envelope API surface.
- **Important symbols/config:** Encode/decode function declarations plus bitstream helpers.
- **Dependencies/integration:** Includes `decoder.h` to expose `SirenDecoder` in `decode_vector` signature.
- **Risks:** Header-level dependence on decoder type couples modules more than necessary.
- **Study notes:** Single header used by both encode/decode paths despite asymmetric needs.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/huffman_consts.h`
- **Purpose:** All static Huffman tables, decoder trees, quantization levels, and noise lookup constants.
- **Important symbols/config:** `differential_region_power_*`, `bitcount_tables`, `code_tables`, `decoder_tables`, `mlt_quant`, `noise_category*`, `index_table`.
- **Dependencies/integration:** Included only by `huffman.c`; central data backbone for entropy coding.
- **Risks:** Extremely large hand-maintained tables; declared `static int` instead of `static const int` (writable data footprint and accidental mutation risk).
- **Study notes:** Repetition across many rows suggests generated/original spec-derived tables rather than hand-authored logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/meson.build`
- **Purpose:** Build definition for `gstsiren` plugin/library.
- **Important symbols/config:** `siren_sources`, `siren_headers`, option gate `get_option('siren').disabled()`, output library `gstsiren`.
- **Dependencies/integration:** Links against `gstbase`, `gstaudio`, and `libm`; exports source list into `plugin_sources` for docs/introspection tooling.
- **Risks:** None major; feature can be silently skipped when option disabled.
- **Study notes:** Includes both codec core and GStreamer wrappers in one shared plugin library.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/rmlt.c`
- **Purpose:** RMLT windowing/overlap-add transform layer around DCT4 for encode/decode.
- **Important symbols/config:** Window tables `rmlt_window_320/640`, `siren_rmlt_init`, `siren_rmlt_encode_samples`, `siren_rmlt_decode_samples`.
- **Dependencies/integration:** Directly calls `siren_dct4`; used as the front/back end transform in encoder/decoder.
- **Risks:** Global one-time init not synchronized; pointer-heavy in-place math is hard to verify and fragile for invalid lengths.
- **Study notes:** Returns error `4` for unsupported `dct_length`; callers currently use 320.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/rmlt.h`
- **Purpose:** RMLT API declarations.
- **Important symbols/config:** Init + encode/decode transform function prototypes.
- **Dependencies/integration:** Included transitively by codec headers.
- **Risks:** API accepts arbitrary `dct_length` but valid values are effectively constrained by implementation.
- **Study notes:** Simple public contract; behavior defined in `rmlt.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/siren/siren7.h`
- **Purpose:** Top-level umbrella include for Siren codec API.
- **Important symbols/config:** Includes `encoder.h` and `decoder.h`.
- **Dependencies/integration:** Common include used across module `.c` files and GStreamer wrappers.
- **Risks:** Thin wrapper only; no direct compile-time safeguards.
- **Study notes:** Central import point simplifies external usage but hides deeper module coupling.

