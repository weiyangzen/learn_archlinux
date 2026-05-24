# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstline21enc.c

Source group: `group-024442-c22f1f9ba2ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstline21enc.c`
- Purpose: Implements `line21encoder`, a `GstVideoFilter` that injects Line 21 closed captions into SD raw video frames in-place.
- Important symbols/config: fixed `CAPS` (720x525/486, interleaved, limited YUV formats), property `remove-caption-meta`, `gst_line_21_encoder_set_info()`, `gst_line_21_encoder_transform_ip()`, CDP conversion helpers.
- Dependencies: GStreamer core/video/meta APIs, `GstVideoCaptionMeta`, and libzvbi-style encoder entrypoint `vbi_raw_video_image()` from `io-sim`.
- Integration role: Bridge from GStreamer caption metadata (`CEA708_CDP` or `CEA608_S334_1A`) to synthesized analog-style CC waveform written into luma bytes at expected VBI line offsets.
- Risks: NTSC-only assumptions and hardcoded “magic numbers” (`start[]`, `offset`, scanning setup); only first matching caption meta is used; invalid-format path asserts; `compact_cc_data()` has suspicious `cc_type & 0x10` check after masking with `0x03` (likely logic defect); partial error handling (some helper return values ignored).
- Study notes: Start here to understand runtime behavior; then trace into `io-sim.c` for waveform generation and pixel write semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstline21enc.h`
- Purpose: Declares `GstLine21Encoder` type/class and instance fields.
- Important symbols/config: `GST_TYPE_LINE21ENCODER`, cast/check macros, `GST_ELEMENT_REGISTER_DECLARE(line21encoder)`, instance fields `vbi_sampling_par sp`, `GstVideoInfo info`, `gboolean remove_caption_meta`.
- Dependencies: GStreamer type system/video filter base, video ancillary metadata headers, `io-sim.h` for VBI sampling types.
- Integration role: Type contract shared by plugin registration and encoder implementation.
- Risks: Thin header; behavior-sensitive state (`sp`, `info`) is mutable and populated entirely in `set_info`.
- Study notes: Pair with `.c` for lifecycle and property semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/hamm.h`
- Purpose: Declares bit-reversal, parity, and Hamming (8/4, 24) helpers used by VBI decoding/encoding internals.
- Important symbols/config: lookup tables (`_vbi_bit_reverse`, `_vbi_hamm8_*`, `_vbi_hamm24_inv_par`), inline helpers (`vbi_rev8`, `vbi_par8`, `vbi_unham8`, etc.).
- Dependencies: `macros.h` for inline/attribute macros and C linkage wrappers.
- Integration role: Low-level ECC primitives for libzvbi-derived processing paths.
- Risks: Macro/inline-heavy API with performance assumptions; parity/error signaling via negative returns requires careful caller handling.
- Study notes: Useful when validating bit-level protocol handling and decode correctness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/io-sim.c`
- Purpose: Core VBI signal simulator/encoder; converts `vbi_sliced` payloads into raw VBI/video sample data across many pixel formats, with optional synthetic noise.
- Important symbols/config: waveform generators (`signal_teletext`, `signal_vps`, `signal_wss_625`, `signal_closed_caption`), dispatcher `signal_u8`, public wrappers `vbi_raw_vbi_image()` and `vbi_raw_video_image()`, internal `_vbi_raw_*` variants, `_VBI_RAW_*` flags.
- Dependencies: `misc.h` utility/logging macros, `sliced.h` service IDs, `sampling_par.h` validation, `raw_decoder.h` names, `hamm.h`.
- Integration role: Called directly by `gstline21enc.c` (`vbi_raw_video_image`) to physically paint CC waveform into frame memory; also generic VBI simulation utility for tests/tools.
- Risks: Many timing/level constants and legacy assumptions; computationally heavy FP loops; large switch on pixel formats is easy to regress; API is strict on sampling parameter validity and line bounds.
- Study notes: For encoder debugging, focus on `_vbi_raw_video_image()` plus `signal_closed_caption()` path and row/field mapping logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/io-sim.h`
- Purpose: Public declarations for raw VBI/video image generation and noise injection.
- Important symbols/config: `vbi_raw_video_image`, `vbi_raw_vbi_image`, `vbi_raw_add_noise`, flags `_VBI_RAW_SWAP_FIELDS`, `_VBI_RAW_SHIFT_CC_CRI`, `_VBI_RAW_LOW_AMP_CC`.
- Dependencies: `macros.h`, `sampling_par.h` (and transitively `vbi_sliced`).
- Integration role: Boundary header used by closed-caption element code and libzvbi-derived modules.
- Risks: Flag semantics are subtle; note says `_VBI_RAW_NOISE_2` currently has no effect in `_vbi_raw_*_image`.
- Study notes: Treat `_vbi_raw_*` functions as lower-level interfaces carrying explicit flags.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/macros.h`
- Purpose: Shared portability/utility macro layer for libzvbi-derived code.
- Important symbols/config: compiler attribute wrappers (`_vbi_*`), `vbi_bool`, math/memory macros (`MIN/MAX/SATURATE/CLEAR/COPY`), byte-swap/popcount helpers, logging bridge macros mapping to GStreamer debug.
- Dependencies: compiler feature macros, GStreamer debug API via `misc.h` includes.
- Integration role: Foundational header used across this subtree; affects semantics/performance everywhere.
- Risks: GCC statement-expression macros can hide side effects; dual codepaths for GCC/non-GCC differ; compile-time traps like `#define sprintf use_snprintf_or_asprintf_instead` can break naïve additions.
- Study notes: Review before refactors to avoid macro misuse and portability regressions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/meson.build`
- Purpose: Build definition for `gstclosedcaption` plugin and bundled libzvbi support sources.
- Important symbols/config: `closedcaption_sources`, `zvbi_sources` (includes `io-sim.c`, `raw_decoder.c`, `sampling_par.c`), `extra_args = ['-DGST_USE_UNSTABLE_API']`, option gate `get_option('closedcaption').disabled()`.
- Dependencies: `gstvideo_dep`, `gstbase_dep`, `gst_dep`, `gstcodecs_dep`, `libm`.
- Integration role: Produces installable `gstclosedcaption` shared library; ensures line21 encoder ships with required internal VBI stack.
- Risks: Feature silently excluded when option disabled; unstable API define implies version-sensitivity.
- Study notes: Check this file first when symbols appear “missing at link/runtime”.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/misc.h`
- Purpose: Broad utility header for types, branch hints, arithmetic/memory helpers, allocation aliases, logging glue, and libc compatibility shims.
- Important symbols/config: `likely/unlikely`, `PARENT/CONST_PARENT`, `SATURATE`, `SWAB32`, `vbi_malloc` aliases, `error/warn/info/debug*` macros routed to `libzvbi_debug`.
- Dependencies: libc headers, GLib, GStreamer, `macros.h`.
- Integration role: Shared low-level toolkit consumed by encoder/decoder/simulator codepaths.
- Risks: Heavy macro usage can obscure evaluation order and type assumptions; legacy compatibility blocks and conditional definitions increase maintenance complexity.
- Study notes: Essential for understanding helper behavior used pervasively in `io-sim.c` and `raw_decoder.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/raw_decoder.c`
- Purpose: Implements raw VBI decoder that detects/slices multiple VBI services from sampled lines using configurable bit slicers.
- Important symbols/config: `_vbi_service_table` (service timing/format metadata), pattern-learning decode loop (`decode_pattern`), service management (`add/remove_services`), sampling validation hooks, debug sampling points.
- Dependencies: `raw_decoder.h`, `misc.h`, bit slicer subsystem, service definitions from `sliced.h` and sampling rules from `sampling_par`.
- Integration role: Core decode engine for libzvbi subset; also provides service metadata helpers (`vbi_sliced_name`, `vbi_sliced_payload_bits`) used elsewhere.
- Risks: Capacity limits (`MAX_JOBS/MAX_WAYS` = 8), heuristic pattern learning can trade robustness vs. speed, multiple FIXME/disabled branches indicate known uncertainty.
- Study notes: Understand `_vbi_service_table` first, then `vbi3_raw_decoder_add_services()` and `vbi3_raw_decoder_decode()` control flow.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/raw_decoder.h`
- Purpose: Public/private interface for raw decoder object lifecycle, service configuration, and decoding.
- Important symbols/config: opaque `vbi3_raw_decoder`, API methods (`new/delete`, `add_services`, `decode`, `set_sampling_par`, `debug`), internal structs (`_vbi3_raw_decoder_job`, `_vbi_service_par`), limits constants.
- Dependencies: `decoder.h`, `sampling_par.h`, `bit_slicer.h`.
- Integration role: Contract layer used by sampling/service-selection code and any caller that decodes raw VBI into `vbi_sliced`.
- Risks: Header exposes substantial private internals despite “private” comments, increasing coupling risk.
- Study notes: Keep `_vbi_service_par` in sync mentally with `_vbi_service_table` implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/sampling_par.c`
- Purpose: Validates sampling parameters and computes/checks service compatibility against raw decoder service requirements.
- Important symbols/config: `_vbi_sampling_par_valid_log`, `_vbi_sampling_par_check_services_log`, `_vbi_sampling_par_from_services_log`, `vbi_sampling_par_from_services`, strictness-based checks.
- Dependencies: `misc.h`, `raw_decoder.h` (`_vbi_service_table`), `sampling_par.h`, `sliced.h`.
- Integration role: Gatekeeper for both encode/decode paths to ensure line ranges, rates, format, and standard compatibility are sane.
- Risks: Some offset checks are compiled out (`if (0 && ...)`), so practical validation may be looser than comments suggest; relies on legacy assumptions (27 MHz defaults, line conventions).
- Study notes: Use this when diagnosing “service not decodable” or bad sampling configuration failures.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/sampling_par.h`
- Purpose: Declares sampling-parameter API and internal validation/check helpers.
- Important symbols/config: `typedef vbi_sampling_par = vbi_raw_decoder`, `vbi_videostd_set` constants, check/from-services function declarations.
- Dependencies: `decoder.h`, `macros.h` attribute/c-linkage chain.
- Integration role: Shared type/API surface for decoder setup and io-sim validation.
- Risks: Type aliasing to `vbi_raw_decoder` can be confusing when reading code; “public/private” boundary is blurred.
- Study notes: Read with `sampling_par.c` and `decoder.h` to map field meanings.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/sliced.h`
- Purpose: Defines VBI service IDs and `vbi_sliced` payload container format used across raw decode/encode boundaries.
- Important symbols/config: `VBI_SLICED_*` bitmask taxonomy (teletext, caption 525/625, VPS, WSS, VBI capture markers), `vbi_service_set`, `vbi_sliced { id, line, data[56] }`.
- Dependencies: stdint; helper declarations implemented in `raw_decoder.c`.
- Integration role: Canonical protocol structure connecting service detection, simulation, and closed-caption injection/extraction code.
- Risks: Some symbols are legacy/misdefined/deprecated; many services are bitmask combinations, so caller logic must handle composite IDs correctly.
- Study notes: Keep this as the reference for interpreting `id` semantics and payload lengths.

