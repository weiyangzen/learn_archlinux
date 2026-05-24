# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstjpeg2000sampling.c

Source group: `group-024376-06b37846b2f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/.../gsth266parser.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth266parser.h)
- **Purpose:** Main public (explicitly unstable) H.266/VVC parser API and data model for NAL units, VPS/SPS/PPS/APS, PH/SH, SEI, decoder config records, and parser state.
- **Important symbols/config:** Large spec-bound limit macros (`GST_H266_MAX_*`), NAL/slice/profile/level/SEI enums, classification macros (`GST_H266_IS_NAL_TYPE_*`), and many `Since: 1.26`/`1.30` API additions.
- **Dependencies:** GStreamer core (`gst/gst.h`), H.274 types (`gst/video/gsth274.h`), codecparsers prelude; uses `GArray`, `GstMemory`, `GstBuffer`.
- **Integration role:** Contract layer used by codec parsers/elements for VVC bitstream identification, parse, SEI split/create/insert, and config-record parse/free.
- **Risks:** Very large fixed-size structs/arrays (memory footprint + strict bounds reliance), heavy pointer-link state (`vps/sps/pps/aps` cross-references), unstable ABI/API warning, and many optional feature flags that can drift from spec if parser validation is incomplete.
- **Study notes:** Follow lifecycle `identify_nalu* -> parse_* -> active_* state`; inspect how `valid` flags and `last_*`/`active_*` pointers are maintained; pay attention to SEI ownership/copy/clear semantics.

## FILE: [sources/.../gsth274parser.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth274parser.c)
- **Purpose:** Implements H.274 SEI payload parsing/writing helpers (registered/unregistered user data and digitally signed content init/selection/verification).
- **Important symbols/config:** `uuid_iso_iec_11578_size`, `gst_h274_parser_parse_*`, `gst_h274_write_sei_*`; uses `READ_*`/`WRITE_*` macro flow with `error:` labels.
- **Dependencies:** `gsth274parser.h`, `NalReader`/`NalWriter` from `nalutils`, `gst/base/gstbytereader.h`, GLib alloc/free.
- **Integration role:** Backend used by H.266 SEI parsing/serialization for H.274-defined payload types.
- **Risks:** Payload-size-driven allocations from untrusted bitstreams; parse-DSCI requires null-terminated `key_source_uri` inside payload (hard fail otherwise); correctness depends on caller invoking matching free helpers for dynamic fields.
- **Study notes:** Verify error-path cleanup (`gst_h274_dsc_*_free`) and alignment handling before URI extraction; writer-side checks for `ref_substream_flag_len` are key integrity guards.

## FILE: [sources/.../gsth274parser.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth274parser.h)
- **Purpose:** Public unstable API declarations for H.274 parser/writer utilities.
- **Important symbols/config:** `GstH274ParserResult`, parse/write prototypes for registered/unregistered user data and DSCI/DSCS/DSCV; `Since: 1.30`.
- **Dependencies:** GStreamer core, `gst/video/gsth274.h` data structs, `nalutils.h`, codecparsers export prelude.
- **Integration role:** Header bridge so other codec parsers (notably H.266 parser) can parse/emit H.274 SEI payloads consistently.
- **Risks:** Unstable API contract; ownership/lifetime is implicit in types and must be read with implementation/free helpers.
- **Study notes:** Pair each parse API with its write API and corresponding struct-free function from H.274 type utilities.

## FILE: [sources/.../gstjpeg2000sampling.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstjpeg2000sampling.c)
- **Purpose:** String↔enum conversion and color-family classification helpers for JPEG 2000 sampling/colorspace.
- **Important symbols/config:** `gst_jpeg2000_sampling_*`, `gst_jpeg2000_colorspace_*`, static string tables.
- **Dependencies:** `gstjpeg2000sampling.h`, GLib string helpers (`g_strcmp0`, `G_N_ELEMENTS`).
- **Integration role:** Used in caps negotiation/serialization and pipeline-facing property parsing.
- **Risks:** Exact string matching only (case/format sensitive); unknown values collapse to `*_NONE`; behavior differs between NULL handling in sampling vs colorspace parser.
- **Study notes:** Confirm enum ordering remains aligned with static string arrays whenever adding new sampling modes.

## FILE: [sources/.../gstjpeg2000sampling.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstjpeg2000sampling.h)
- **Purpose:** Declares JPEG2000 sampling/colorspace enums, conversion APIs, and caps-list macros.
- **Important symbols/config:** `GstJPEG2000Sampling`, `GstJPEG2000Colorspace`, `GST_JPEG2000_SAMPLING_LIST`, `GST_JPEG2000_COLORSPACE_LIST`.
- **Dependencies:** GStreamer core + codecparsers prelude.
- **Integration role:** Canonical type surface shared by parser/depayloader/payloader caps logic.
- **Risks:** Macro lists are string constants and can go stale if enum set evolves; comments/spec references must stay synced with implementation.
- **Study notes:** Validate caps strings against expected SDP/RTP/J2K interop values.

## FILE: [sources/.../gstjpegbitwriter.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstjpegbitwriter.c)
- **Purpose:** Serializes JPEG headers/segments into bytes (SOF, SOS, DHT, DQT, DRI, generic marker+payload).
- **Important symbols/config:** `GstJpegBitWriterResult`, `WRITE_BYTE` macro/error path, `gst_jpeg_bit_writer_*` functions.
- **Dependencies:** `gstjpegbitwriter.h`, `gst/base/gstbytewriter.h`, JPEG structs/markers from `gstjpegparser.h`.
- **Integration role:** Complement to JPEG parser for muxers/encoders/transcoders needing compliant header emission.
- **Risks:** Caller must pre-size output buffer; no auto-grow; limited feature scope (TODO notes: no progressive/arithmetic/lossless differential mode support); malformed input selectors/precisions map to INVALID_DATA.
- **Study notes:** Length fields include their own 2-byte length per JPEG spec; each function zeroes `*size` on failure, which is important for caller error handling.

## FILE: [sources/.../gstjpegbitwriter.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstjpegbitwriter.h)
- **Purpose:** Public API declarations for JPEG bitstream writing helpers.
- **Important symbols/config:** `GstJpegBitWriterResult` enum and write function prototypes.
- **Dependencies:** `gstjpegparser.h` type definitions and codecparsers export macros.
- **Integration role:** Stable call surface for components that emit JPEG segment headers.
- **Risks:** Error semantics rely on caller checking both return enum and updated `size`.
- **Study notes:** Keep marker/type constraints aligned with parser-side accepted structures.

## FILE: [sources/.../gstjpegparser.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstjpegparser.c)
- **Purpose:** Core JPEG segment scanner/parser plus default Huffman/quantization table builders.
- **Important symbols/config:** marker scan logic (`gst_jpeg_scan_for_marker_code`), segment parsers (`*_parse_*`), defaults (`gst_jpeg_get_default_*`), zig-zag and default table constants.
- **Dependencies:** `gstjpegparser.h`, `gst/base/gstbytereader.h`, GLib (`qsort`, `memcpy`), optional GST debug category.
- **Integration role:** Foundation utility for JPEG demux/decoder components to locate markers and parse headers/tables.
- **Risks:** Marker-scanning fallback is heuristic on malformed streams; parsers assume full segment bytes are available; some field validation is minimal (focus is practical parsing, not full conformance checking).
- **Study notes:** Distinguish `segment->offset`/`segment->size` semantics carefully; defaults are generated in zig-zag order and reused by writer paths.

## FILE: [sources/.../gstjpegparser.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstjpegparser.h)
- **Purpose:** Public unstable JPEG parser data model and APIs.
- **Important symbols/config:** marker/profile/entropy enums, max constants (`GST_JPEG_MAX_*`), segment/frame/scan/huffman/quant structs, parse/default-table prototypes.
- **Dependencies:** GStreamer core + codecparsers prelude.
- **Integration role:** Shared schema used by both parser and bitwriter modules.
- **Risks:** API marked unstable; large frame component capacity (`256`) vs scan component limit (`4`) can be easy to misuse.
- **Study notes:** Segment size convention is non-obvious (`size` excludes marker bytes but includes length bytes for variable-size segments).

## FILE: [sources/.../gstlcevcmeta.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstlcevcmeta.c)
- **Purpose:** Implements `GstMeta` type for carrying LCEVC enhancement data on `GstBuffer`.
- **Important symbols/config:** meta init/free/transform, API/type registration, `gst_buffer_get_lcevc_meta*`, `gst_buffer_add_lcevc_meta`.
- **Dependencies:** `gstlcevcmeta.h`, GstMeta/GstBuffer primitives, one-time init macros.
- **Integration role:** Transport channel for enhancement payloads across pipeline elements (including multiview via `id`).
- **Risks:** Transform copies only on full-buffer copy (`!copy->region`); partial copies drop this meta; `gst_buffer_add_lcevc_meta` assumes non-NULL `enhancement_data` for `gst_buffer_ref`.
- **Study notes:** `gst_buffer_get_lcevc_meta` returns lowest-id entry (fast path for id 0), which affects multi-meta selection behavior.

## FILE: [sources/.../gstlcevcmeta.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstlcevcmeta.h)
- **Purpose:** Declares LCEVC metadata struct/API and caps feature identifier.
- **Important symbols/config:** `GstLcevcMeta`, `GST_LCEVC_META_API_TYPE`, `GST_LCEVC_META_INFO`, `GST_CAPS_FEATURE_META_GST_LCEVC_META`.
- **Dependencies:** GStreamer core metadata API + codecparsers export macros.
- **Integration role:** Public contract for elements that attach/read LCEVC enhancement side data.
- **Risks:** Header guard end comment references `__GST_VIDEO_META_H__` (comment typo only, but confusing during review).
- **Study notes:** `enhancement_data` is a `GstBuffer*`; ownership is via refcount, not deep struct copy unless transform path performs copy.

