# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstdiracparse.h

Source group: `group-024506-d664b82003e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/dirac_parse.c`
- **Purpose:** Low-level Dirac/VC-2 sequence-header bit parser plus lookup tables for standard video formats (resolution, frame rate, aspect ratio, signal range, color spec).
- **Important symbols/configuration:** `dirac_sequence_header_parse()`, `Unpack`, `schro_unpack_decode_bit()`, `schro_unpack_decode_uint()`, and table setters (`schro_video_format_set_std_*`). Static tables (`schro_video_formats`, `schro_frame_rates`, `schro_aspect_ratios`, `schro_signal_ranges`, `schro_colour_specs`) encode canonical presets.
- **Dependencies:** Depends only on `dirac_parse.h` enums/structs and libc (`memset`, `memcpy`).
- **Integration role:** Called by `gstdiracparse.c` when a sequence header parse code is found, providing parsed fields for src caps and frame-rate setup.
- **Risks:** Parser always returns success (`return 1`) and uses guard-bit fallback, so truncated/corrupt bitstreams may silently produce plausible but wrong values; `schro_unpack_decode_uint()` can shift by large `count` on malformed streams (`(1 << count)` risk); no validation for zero/invalid denominators or dimensions.
- **Study notes:** Treat this as permissive parsing logic tuned for robustness over strict conformance; if hardening, add bounds checks and explicit parse-failure signaling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/dirac_parse.h`
- **Purpose:** Public schema for Dirac parsing: parse-code classification macros, video/color enums, and `DiracSequenceHeader` ABI.
- **Important symbols/configuration:** `SchroParseCode` constants + macros (`SCHRO_PARSE_CODE_IS_*`), `SCHRO_PARSE_HEADER_SIZE`, `SchroVideoFormatEnum`, chroma/signal/color enums, `DiracSequenceHeader`, `dirac_sequence_header_parse()`.
- **Dependencies:** Standalone C header with C++ guards and local TRUE/FALSE defines.
- **Integration role:** Shared contract between low-level parser (`dirac_parse.c`) and GStreamer element wrapper (`gstdiracparse.*`).
- **Risks:** Struct contains legacy/unused padding fields (`unused0..2`) and many plain `int` fields without range semantics, so downstream code must validate values before trusting them.
- **Study notes:** Useful as the canonical map from bitstream syntax to negotiated caps properties.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstav1parse.c`
- **Purpose:** Full AV1 `GstBaseParse` element implementation handling OBU parsing, caps negotiation, alignment conversion (`byte/obu/frame/tu`), and stream-format conversion (`obu-stream`/`annexb`).
- **Important symbols/configuration:** Core state in `GstAV1Parse`; entrypoints `gst_av1_parse_handle_frame()`, `gst_av1_parse_set_sink_caps()`, `gst_av1_parse_update_src_caps()`, `gst_av1_parse_handle_one_obu()`; conversion helpers (`gst_av1_parse_convert_to_annexb()`, `...from_annexb()`); TU/frame boundary logic; metadata propagation (MDCV/CLL/HDR10+).
- **Dependencies:** GStreamer base/video/pbutils; `gst/codecparsers` AV1 parser+bitwriter APIs; adapters (`GstAdapter`) for output re-chunking.
- **Integration role:** Central AV1 normalization point in pipelines; advertises `parsed=true`, negotiated alignment/format, codec_data (`av1c`) generation from sequence headers, and timestamp/flags correction for downstream decoders/muxers.
- **Risks:** Complex multi-mode state machine with many error/drop paths (easy regression surface); heuristic annex-b detection can misclassify unusual TU payloads; caps/timestamp behavior depends on subtle frame/TU boundary tracking; malformed streams may trigger frequent whole-buffer drops.
- **Study notes:** Read in layers: caps negotiation → input-format detection → per-OBU parse/state updates → cache/push path. Boundary conditions around `seen_non_padding`, `within_one_frame`, and `last_parsed_offset` are key for debugging.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstav1parse.h`
- **Purpose:** Minimal type declaration header for AV1 parser element.
- **Important symbols/configuration:** `GST_TYPE_AV1_PARSE`, `G_DECLARE_FINAL_TYPE (GstAV1Parse, ..., GstBaseParse)`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstbaseparse.h`.
- **Integration role:** Exposes element type to plugin registration and other compilation units.
- **Risks:** None significant in this header; all behavior is in `.c`.
- **Study notes:** Confirms element is final (no subclass extension expected).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstdiracparse.c`
- **Purpose:** GStreamer Dirac parser element built on `GstBaseParse`; finds BBCD sync blocks, aggregates chunks until picture units, parses sequence header, and sets output caps.
- **Important symbols/configuration:** `gst_dirac_parse_handle_frame()`, sync word `0x42424344`, parse-code checks via `SCHRO_PARSE_CODE_IS_PICTURE`, caps mapping via `get_profile_name()`/`get_level_name()`, codec tag emission in `gst_dirac_parse_pre_push_frame()`.
- **Dependencies:** GStreamer base/pbutils APIs, `dirac_parse.c` API.
- **Integration role:** Converts raw `video/x-dirac` into `parsed=true` framed output with negotiated width/height/framerate/PAR/interlace/profile/level.
- **Risks:** Uses `data` after `gst_buffer_unmap()` in sequence-header handling path (lifetime/UB risk); limited strict validation of chunk lengths and sequence payload; unknown levels forced to `"0"` for caps compatibility (may misrepresent stream).
- **Study notes:** Legacy/simple parser design; good candidate for memory-safety cleanup and stronger validation around `next_header` and parse return semantics.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstdiracparse.h`
- **Purpose:** Type and instance/class struct declarations for `GstDiracParse`.
- **Important symbols/configuration:** GObject-style macros, `GstDiracParse` fields (`sequence_header`, `frame_number`, `sent_codec_tag`), `gst_dirac_parse_get_type()`.
- **Dependencies:** GStreamer base parse headers and `dirac_parse.h`.
- **Integration role:** Shared definition used by element implementation and type system.
- **Risks:** Macro bug: `GST_IS_DIRAC_PARSE_CLASS(obj)` references `klass` instead of macro arg, which is incorrect and can break class-type checks.
- **Study notes:** Header appears partially template-generated (placeholder copyright metadata); review for other stale boilerplate.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth263parse.c`
- **Purpose:** H.263 parser element: detects picture start codes, extracts frame boundaries, parses headers/features/profile/level, and sets parsed caps.
- **Important symbols/configuration:** `find_psc()` scans 22-bit PSC pattern; `gst_h263_parse_handle_frame()` drives framing/state machine (`PARSING`, `GOT_HEADER`, `PASSTHROUGH`); `gst_h263_parse_set_src_caps()` sets framerate/PAR/options (annex flags) and profile/level; sink TAG event handling captures bitrate.
- **Dependencies:** `h263parse.h` helper parser logic, GStreamer base/pbutils.
- **Integration role:** Converts byte stream into framed `video/x-h263` with enriched caps and codec tags; can fall back to passthrough when unsupported/insufficient header info.
- **Risks:** PSC scanning is byte-based and may be costly on noisy data; parser can enter passthrough on parse uncertainty (downstream behavior then varies); delta-unit flag logic should be re-verified for semantic polarity against helper `gst_h263_parse_is_delta_unit()`.
- **Study notes:** Key debugging points are frame-boundary detection (`find_psc`) and transitions into/out of passthrough mode.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth263parse.h`
- **Purpose:** Public/internal declarations for H.263 parser element type and instance state.
- **Important symbols/configuration:** Type macros, `GstH263Parse` fields (`profile`, `level`, `bitrate`, `state`, `sent_codec_tag`), includes `h263parse.h` for `H263ParseState`.
- **Dependencies:** GStreamer core/base headers and local H.263 parser helper header.
- **Integration role:** Defines persistent parser state consumed by `gsth263parse.c`.
- **Risks:** No direct logic risk in header; correctness depends on state transitions in implementation.
- **Study notes:** This header is stable and conventional; most behavior of interest is in helper `h263parse.*` and element `.c` flow.

